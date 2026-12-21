# OmegaIota resource server for Omega AI

Python 3.11+, standard library only. Run `python3 -B -m unittest -v test_iota`.
Demo credentials and model policy are local tests. The HTTP boundaries of Keycloak
and OpenFGA are mocked. No live realm, store, wallet or provider has been modified.

## Local loopback only

Leave IOTA_ISSUER absent. Supply IOTA_USERS as a JSON object mapping distinct
local usernames to temporary passwords. Set IOTA_ADMINS to a comma-separated
list of authorized usernames. Optional IOTA_MODELS maps usernames to arrays of
allowed provider/model names. When omitted the backend's entire model catalog
is eligible. Demo denies all tools. Never expose Basic demo outside localhost.
Use a separate data volume for each realm and demo to avoid subject collisions.
Do not forward secrets or the inbound Authorization header into engine processes.

## Staging deployment

Remove demo variables. Set IOTA_ISSUER to the HTTPS Keycloak realm URL,
IOTA_CLIENT and IOTA_SECRET to the confidential introspection client's credentials
and IOTA_AUDIENCE to the API audience. Configure Keycloak audience mapper and
ensure introspection returns active, iss, aud, exp, typ Bearer and a stable sub.
Only the realm's opaque subject ID is used for ownership. An empty issuer
disables demo and fails closed. Use a secret manager and rotate secrets there.

Use a trusted OIDC proxy with Authorization Code + PKCE, protected cookies and
CSRF checks in front of both dashboard and chat. Strip inbound Authorization
and inject the user's access token as Bearer on API calls. Block direct backend
access. Configure Google as a realm identity provider and create managed users
via Keycloak Admin Console. Use Keycloak Account Console for profile and
session management. These login flows and proxy are deployment prerequisites,
not implemented here. Wallet proof/linking remains pending.

Set FGA_URL (HTTPS base), FGA_STORE (dedicated test store ID), FGA_MODEL
(authorization model ID) and FGA_TOKEN (server credential). In an isolated
store import omega-ai.fga via OpenFGA tooling. Grant can_use tuples to
user:<sub> for product:ai and individual model:<provider>/<model> objects.
Grant product:admin separately. No wildcard grants. Tool grants must also be
enforced by an isolated engine before enabling any tool. Manage memberships
via the administrative API only. After testing, revoke test tuples, invalidate
test sessions and remove test clients. Do not overwrite an existing model.
