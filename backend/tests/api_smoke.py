"""Real HTTP smoke checks against a running local server; uses fictional records."""
import json, urllib.request, uuid
BASE='http://127.0.0.1:8001/api'
def call(path,data=None):
    req=urllib.request.Request(BASE+path,data=None if data is None else json.dumps(data).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=5) as response:return json.load(response)
def run():
    assert call('/health')['coursework_only']
    cid=call('/conversations',{})['id']
    data={'request_id':str(uuid.uuid4()),'text':'Fictional test: describe the breathing exercise','mode':'mock'}
    a=call('/conversations/'+cid+'/messages',data)
    b=call('/conversations/'+cid+'/messages',data)
    assert a['status']=='succeeded' and a['request_id']==b['request_id']
    assert len(call('/conversations/'+cid)['messages'])==2
    data={'request_id':str(uuid.uuid4()),'text':'Fictional test: request fails','mode':'failure'}
    failed=call('/conversations/'+cid+'/messages',data)
    assert failed['status']=='failed' and failed['answer'] is None
    history=call('/conversations/'+cid)
    assert len(history['messages'])==3 and history['messages'][-1]['status']=='failed'
    print(json.dumps({'conversation_id':cid,'idempotent_request':a['request_id'],'failed_request':failed['request_id'],'message_count':3,'result':'passed'},indent=2))
if __name__=='__main__':run()
