from contextlib import asynccontextmanager
from typing import Literal
from uuid import UUID
from datetime import datetime
import sqlite3
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, ConfigDict, model_validator
from . import models as m, controllers as c, provider

@asynccontextmanager
async def lifespan(app):
    m.initialize()
    # A process crash must never turn an unanswered request into a successful reply.
    with m.connect() as db:
        db.execute("UPDATE requests SET status='failed',error_code='service_interrupted' WHERE status='pending'")
        db.execute("UPDATE messages SET status='failed' WHERE status='pending'")
    yield
app=FastAPI(title='Mental Health Skills coursework prototype',lifespan=lifespan)
@app.exception_handler(sqlite3.Error)
async def database_error(request:Request,exc):
    return JSONResponse(status_code=503,content={'detail':{'code':'database_failed','message':'Could not save or read records. Please retry.'}})
class Strict(BaseModel):model_config=ConfigDict(extra='forbid')
class Message(Strict):
    request_id:UUID
    text:str=Field(min_length=1,max_length=1000)
    mode:Literal['mock','failure','live']='mock'
class Session(Strict):
    id:UUID
    started_at:str
    ended_at:str|None=None
    entry_ms:int|None=Field(default=None,ge=0)
    delay_ms:int=Field(default=0,ge=0)
    active_ms:int=Field(ge=0,le=120000)
    paused_ms:int=Field(ge=0)
    status:Literal['running','completed','stopped','interrupted']
    @model_validator(mode='after')
    def consistent(self):
        start=datetime.fromisoformat(self.started_at)
        if start.tzinfo is None:raise ValueError('timezone required')
        if self.status!='running':
            if not self.ended_at:raise ValueError('end time required')
            end=datetime.fromisoformat(self.ended_at)
            if end.tzinfo is None or end<start:raise ValueError('invalid end time')
        if self.status=='completed' and self.active_ms<60000:raise ValueError('incomplete duration')
        return self
class Preferences(Strict):
    fewer_words:bool
    motion_enabled:bool
@app.get('/api/health')
def health():return {'status':'ok','mode':'mock','live_configured':provider.configured() and bool(provider.os.getenv('MODEL_ID')),'coursework_only':True}
@app.post('/api/conversations')
def conversation():return c.conversation()
@app.get('/api/conversations/{cid}')
def history(cid:UUID):return c.history(str(cid))
@app.post('/api/conversations/{cid}/messages')
def message(cid:UUID,body:Message):return c.submit(str(cid),body)
@app.get('/api/sessions')
def sessions():return m.rows('SELECT * FROM sessions ORDER BY started_at DESC LIMIT 100')
@app.post('/api/sessions')
def save_session(body:Session):return c.save_session(body)
@app.get('/api/preferences')
def preferences():
    rows=m.rows("SELECT * FROM preferences WHERE id='fictional-demo'")
    return rows[0] if rows else None
@app.patch('/api/preferences')
def update_preferences(body:Preferences):
    with m.connect() as db:db.execute("INSERT INTO preferences VALUES('fictional-demo',?,?,?) ON CONFLICT(id) DO UPDATE SET fewer_words=excluded.fewer_words,motion_enabled=excluded.motion_enabled,updated_at=excluded.updated_at",(body.fewer_words,body.motion_enabled,m.now()))
    return preferences()
@app.post('/api/preferences/reset')
def reset_preferences():
    # Reset is limited to the fictional demo's presentation settings.
    with m.connect() as db:db.execute("DELETE FROM preferences WHERE id='fictional-demo'")
    return {'saved':True}
