import json,requests
s=json.load(open('keys'))
url='http://127.0.0.1:18501/realms/omega03'
users={}
for name,pw in s['users'].items():
 r=requests.post(url+'/protocol/openid-connect/token',data=dict(client_id='omega',client_secret=s['client'],username=name,password=pw,grant_type='password',scope='openid'))
 if not r.ok:print(r.status_code);exit(1)
 t=r.json()['access_token']
 a=requests.post(url+'/protocol/openid-connect/token/introspect',auth=('omega',s['client']),data={'token':t}).json()
 print(name,a.get('active'),a.get('aud'),a.get('typ'))
 users[name]=a['sub']
base='http://127.0.0.1:18502'
def post(path,data):
 r=requests.post(base+path,json=data,headers={'Authorization':'Bearer '+s['fga']})
 if not r.ok:print(r.status_code);exit(1)
 return r.json()
store=post('/stores',{'name':'Omega03'})['id']
root='/stores/'+store
types=[{'type':'user'}]+[dict(type=k,relations=dict(can_use={'this':{}}),metadata=dict(relations=dict(can_use=dict(directly_related_user_types=[{'type':'user'}])))) for k in ('product','model','tool')]
model=post(root+'/authorization-models',dict(schema_version='1.1',type_definitions=types))['authorization_model_id']
post(root+'/write',dict(authorization_model_id=model,writes=dict(tuple_keys=[dict(user='user:'+u,relation='can_use',object=o) for u in users.values() for o in ['product:ai','model:smollm']])))
with open('identity.env','w') as f:
 for k,v in dict(IOTA_ISSUER=url,IOTA_CLIENT='omega',IOTA_SECRET=s['client'],IOTA_AUDIENCE='omega',FGA_URL=base,FGA_STORE=store,FGA_MODEL=model,FGA_TOKEN=s['fga'],OMEGA_LOOPBACK='1').items():print(k+'='+v,file=f)
json.dump(users,open('subjects','w'))
print('policies ready')
