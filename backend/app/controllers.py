import json, sqlite3, uuid
from fastapi import HTTPException
from . import models as m, provider

def fail(code,status=503):raise HTTPException(status_code=status, detail={'code':code,'message':code.replace('_',' ').capitalize()})
def conversation():
    cid=str(uuid.uuid4())
    with m.connect() as db:db.execute('INSERT INTO conversations VALUES(?,?)',(cid,m.now()))
    return {'id':cid}
def history(cid):
    if not m.rows('SELECT id FROM conversations WHERE id=?',(cid,)):fail('conversation_not_found',404)
    requests=m.rows('SELECT id,status,error_code,mode,citations,trace FROM requests WHERE conversation_id=?',(cid,))
    for r in requests:
        r['citations']=json.loads(r['citations']);r['trace']=json.loads(r['trace'])
    return {'id':cid,'messages':m.rows('SELECT * FROM messages WHERE conversation_id=? ORDER BY seq',(cid,)),'requests':requests}

def submit(cid,body):
    rid=str(body.request_id); mode=body.mode; text=body.text
    if not m.rows('SELECT id FROM conversations WHERE id=?',(cid,)):fail('conversation_not_found',404)
    with m.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        old=db.execute('SELECT * FROM requests WHERE id=?',(rid,)).fetchone()
        if old:
            if old['conversation_id']!=cid or old['content']!=text or old['mode']!=mode:fail('request_id_conflict',409)
            return {'request_id':rid,'status':old['status'],'answer':old['answer'],'mode':old['mode'],'citations':json.loads(old['citations']),'error_code':old['error_code'],'trace':json.loads(old['trace'])}
        db.execute('INSERT INTO requests(id,conversation_id,content,status,mode) VALUES(?,?,?,?,?)',(rid,cid,text,'pending',mode))
        db.execute('INSERT INTO messages(id,conversation_id,request_id,role,content,created_at,status,mode) VALUES(?,?,?,?,?,?,?,?)',(str(uuid.uuid4()),cid,rid,'user',text,m.now(),'pending',mode))
    code=None; reply=None; citations=[]; trace={}; support=provider.crisis_match(text)
    try:
        if support:
            code='support_route'; status='support'
        else:
            reply,citations=provider.answer(text,mode,trace=trace);status='succeeded'
    except provider.ProviderError as e:code=e.code;status='failed'
    with m.connect() as db:
        db.execute('UPDATE requests SET status=?,answer=?,citations=?,error_code=?,trace=? WHERE id=?',(status,reply,json.dumps(citations),code,json.dumps(trace),rid))
        db.execute('UPDATE messages SET status=? WHERE request_id=?',(status,rid))
        if reply is not None:
            db.execute('INSERT INTO messages(id,conversation_id,request_id,role,content,created_at,status,mode) VALUES(?,?,?,?,?,?,?,?)',(str(uuid.uuid4()),cid,rid,'assistant',reply,m.now(),'succeeded',mode))
    return {'request_id':rid,'status':status,'answer':reply,'mode':mode,'citations':citations,'error_code':code,'trace':trace}

def save_session(body):
    values=body.model_dump();values['id']=str(body.id)
    with m.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        old=db.execute('SELECT * FROM sessions WHERE id=?',(values['id'],)).fetchone()
        if old:
            # Running state can transition once to a terminal state; terminal retries must match.
            if old['status']!='running' and any(old[k]!=v for k,v in values.items()):fail('session_id_conflict',409)
            if old['started_at']!=values['started_at']:fail('session_id_conflict',409)
            db.execute('UPDATE sessions SET ended_at=?,active_ms=?,paused_ms=?,status=?,entry_ms=?,delay_ms=? WHERE id=?',(values['ended_at'],values['active_ms'],values['paused_ms'],values['status'],values['entry_ms'],values['delay_ms'],values['id']))
        else:
            db.execute('INSERT INTO sessions(id,started_at,ended_at,active_ms,paused_ms,status,entry_ms,delay_ms) VALUES(:id,:started_at,:ended_at,:active_ms,:paused_ms,:status,:entry_ms,:delay_ms)',values)
    return {'saved':True,**values}
