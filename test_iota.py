import base64
import json
import unittest
from unittest.mock import patch

import iota


def basic(text):
    return "Basic " + base64.b64encode(text.encode()).decode()


class Identity(unittest.TestCase):
    @patch.dict(iota.env, {"IOTA_USERS": '{"alice":"one","bob":"two"}', "IOTA_ADMINS": "alice",
                           "IOTA_MODELS": '{"bob":["p/small"]}'}, clear=True)
    def test_demo(self):
        for credential in ["alice:one", "bob:two"]:
            self.assertEqual(iota.authenticate(basic(credential)), credential.split(":")[0])
        for credential in ["alice:two", "../:x", "bob", "bad:"]:
            self.assertIsNone(iota.authenticate(basic(credential)))
        self.assertTrue(iota.allowed("alice", "product", "admin"))
        self.assertFalse(iota.allowed("bob", "product", "admin"))
        self.assertTrue(iota.allowed("bob", "model", "p/small"))
        self.assertFalse(iota.allowed("bob", "model", "p/large"))
        self.assertFalse(iota.allowed("bob", "tool", "shell"))

    @patch.dict(iota.env, dict(IOTA_ISSUER="https://kc/realms/test", IOTA_CLIENT="rs",
                               IOTA_SECRET="fake", IOTA_AUDIENCE="ai", FGA_STORE="store",
                               FGA_URL="https://fga", FGA_MODEL="model", FGA_TOKEN="test"), clear=True)
    @patch("iota._post")
    def test_protocol(self, post):
        claims = dict(active=True, exp=iota.time()+60, aud=["ai"], typ="Bearer",
                      iss=iota.env["IOTA_ISSUER"], sub="subject-1")
        post.return_value = claims
        self.assertEqual(iota.authenticate("Bearer test"), "subject-1")
        self.assertIsNone(iota.authenticate(basic("alice:one")))
        for change in [dict(active=False), dict(exp=1), dict(aud="other"), dict(iss="wrong"),
                       dict(typ="Refresh"), dict(sub="../")]:
            post.return_value = claims | change
            self.assertIsNone(iota.authenticate("Bearer test"))
        post.return_value = {"allowed": True}
        self.assertTrue(iota.allowed("subject-1", "product", "ai"))
        self.assertEqual(json.loads(post.call_args.args[1])["tuple_key"],
                         dict(user="user:subject-1", relation="can_use", object="product:ai"))
        post.side_effect = TimeoutError()
        self.assertFalse(iota.allowed("subject-1", "product", "ai"))
        self.assertIsNone(iota.authenticate("Bearer test"))
