"""Omega AI resource-server adapter. No local identity store."""
import base64
import hmac
from http.client import HTTPException
import json
import re
from os import environ as env
from time import time
from urllib.parse import urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def _post(url, data, auth, content_type):
    if urlsplit(url).scheme != "https" and not (env.get("OMEGA_LOOPBACK") == "1" and url.startswith(("http://127.0.0.1:18501/", "http://127.0.0.1:18502/"))):
        raise ValueError("HTTPS required")
    req = Request(url, data=data, headers={
        "Content-Type": content_type, "Authorization": auth,
    })
    with build_opener(NoRedirect).open(req, timeout=4) as response:
        result = json.loads(response.read(65537))
        if not isinstance(result, dict):
            raise ValueError("invalid response")
        return result


def _safe(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9_-][A-Za-z0-9_.-]{0,127}", value)


def authenticate(authorization_header):
    try:
        scheme, credential = (authorization_header or "").split()
        if "IOTA_ISSUER" not in env:
            if scheme.lower() != "basic":
                return None
            user, password = base64.b64decode(credential, validate=True).split(b":", 1)
            user = user.decode()
            expected = json.loads(env["IOTA_USERS"]).get(user)
            if _safe(user) and isinstance(expected, str) and expected and hmac.compare_digest(password, expected.encode()):
                return user
            return None
        if scheme.lower() != "bearer":
            return None
        issuer = env["IOTA_ISSUER"].rstrip("/")
        client = env["IOTA_CLIENT"]
        secret = env["IOTA_SECRET"]
        audience = env["IOTA_AUDIENCE"]
        if not all([client, secret, audience]):
            return None
        auth = base64.b64encode(f"{client}:{secret}".encode()).decode()
        claims = _post(issuer + "/protocol/openid-connect/token/introspect",
                       urlencode({"token": credential}).encode(),
                       "Basic " + auth, "application/x-www-form-urlencoded")
        audiences = claims.get("aud")
        if isinstance(audiences, str):
            audiences = [audiences]
        subject = claims.get("sub")
        if (claims.get("active") is True and claims.get("iss") == issuer
                and isinstance(audiences, list) and audience in audiences
                and claims.get("typ") == "Bearer" and claims.get("exp", 0) > time()
                and claims.get("nbf", 0) <= time() and _safe(subject)):
            return subject
    except (KeyError, ValueError, TypeError, HTTPException, OSError, AttributeError, ArithmeticError):
        pass
    return None


def allowed(user, kind, name):
    if not _safe(user) or kind not in ("model", "product", "tool"):
        return False
    if not isinstance(name, str) or not re.fullmatch(r"[a-zA-Z0-9_./+-]{1,256}", name):
        return False
    try:
        if "IOTA_ISSUER" not in env:
            if user not in json.loads(env["IOTA_USERS"]):
                return False
            if kind == "product":
                return name == "ai" or (name == "admin" and user in env.get("IOTA_ADMINS", "").split(","))
            if kind == "model":
                if "IOTA_MODELS" not in env:
                    return True
                models = json.loads(env["IOTA_MODELS"]).get(user)
                return isinstance(models, list) and name in models
            return False
        body = {"authorization_model_id": env["FGA_MODEL"], "tuple_key": {
            "user": "user:" + user, "relation": "can_use", "object": f"{kind}:{name}"},
            "consistency": "HIGHER_CONSISTENCY"}
        url = env["FGA_URL"].rstrip("/") + "/stores/" + env["FGA_STORE"] + "/check"
        return _post(url, json.dumps(body).encode(), "Bearer " + env["FGA_TOKEN"],
                     "application/json").get("allowed") is True
    except (KeyError, ValueError, TypeError, HTTPException, OSError, AttributeError):
        return False


def password_login(username, password):
    """Lab only. Never forward credentials to the chat process."""
    if env.get('OMEGA_LOOPBACK') != '1':
        raise PermissionError()
    endpoint = env['IOTA_ISSUER'] + '/protocol/openid-connect/token'
    auth = base64.b64encode((env['IOTA_CLIENT']+':'+env['IOTA_SECRET']).encode()).decode()
    form = urlencode(dict(grant_type='password', username=username,
                          password=password, scope='openid')).encode()
    return _post(endpoint, form, 'Basic '+auth, 'application/x-www-form-urlencoded')


def end_session(refresh):
    endpoint = env['IOTA_ISSUER'] + '/protocol/openid-connect/logout'
    form = urlencode(dict(client_id=env['IOTA_CLIENT'], client_secret=env['IOTA_SECRET'],
                          refresh_token=refresh)).encode()
    with build_opener(NoRedirect).open(Request(endpoint, data=form), timeout=5):
        pass
