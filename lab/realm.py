import json,secrets,os
key=lambda:secrets.token_urlsafe(24)
users=json.loads(os.environ['OMEGA_TEST_USERS'])
credentials=dict(users=users,client=key(),fga=key())
json.dump(credentials,open('keys','x'))
realm=dict(realm='omega03',enabled=True,sslRequired='none',bruteForceProtected=True,accessTokenLifespan=900,ssoSessionIdleTimeout=3600,clients=[dict(clientId='omega',enabled=True,secret=credentials['client'],directAccessGrantsEnabled=True,standardFlowEnabled=False,protocol='openid-connect',protocolMappers=[dict(name='aud',protocol='openid-connect',protocolMapper='oidc-audience-mapper',config={'included.client.audience':'omega','access.token.claim':'true'})])],users=[dict(username=u,enabled=True,emailVerified=True,email=u+'@example.invalid',firstName=u,lastName='Lab',credentials=[dict(type='password',value=p,temporary=False)]) for u,p in users.items()])
json.dump(realm,open('omega03-realm.json','w'))
