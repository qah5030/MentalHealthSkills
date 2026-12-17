import test from 'node:test'
import assert from 'node:assert/strict'
import {Pacer,cueAt,recoveryPayload,ringScaleAt} from '../src/pacing.js'
test('six rounds preserve 4 second inhale and 6 second exhale',()=>{
 for(let round=0;round<6;round++){
  assert.deepEqual(cueAt(round*10000),{phase:'in',seconds:4,round:round+1})
  assert.deepEqual(cueAt(round*10000+4000),{phase:'out',seconds:6,round:round+1})
 }
 assert.equal(cueAt(60000).phase,'finished')
})
test('60 second sequence completes; paused time is separate',()=>{
 const p=new Pacer();p.tick(0);for(let t=100;t<=20000;t+=100)p.tick(t)
 p.pause(20000);p.tick(30000);p.resume(30000)
 for(let t=30100;t<=70000;t+=100)p.tick(t)
 assert.equal(p.active,60000);assert.equal(p.pausedMs,10000);assert.equal(p.done,true)
})
test('a delayed renderer pauses rather than skipping breathing phases',()=>{
 const p=new Pacer();p.tick(0);p.tick(500);p.tick(8000)
 assert.equal(p.active,500);assert.equal(p.paused,true);assert.equal(p.delayMs,7500);assert.equal(p.pausedMs,0)
})

test('reload preserves a terminal unsaved outcome instead of changing it to interrupted',()=>{
 const running={id:'one',status:'running',active_ms:0}
 const terminal={id:'one',status:'stopped',active_ms:12000,ended_at:'original'}
 assert.deepEqual(recoveryPayload(running,terminal,'new'),terminal)
 assert.equal(recoveryPayload(running,null,'new').status,'interrupted')
})

test('optional ring expands for four seconds then contracts for six without phase lag',()=>{
 assert.equal(ringScaleAt(0),0.72)
 assert.equal(ringScaleAt(4000),1)
 assert.ok(ringScaleAt(2000)>ringScaleAt(1000))
 assert.ok(ringScaleAt(5000)>ringScaleAt(6000))
 assert.ok(Math.abs(ringScaleAt(9999)-0.72)<0.0001)
})

// Regression: monotonic time can undercount a system suspension.
test('wall-clock suspension is interruption rather than unseen exercise time',()=>{
 const p=new Pacer();p.tick(100,10000);p.tick(200,10010);p.tick(300,20000)
 assert.equal(p.paused,true);assert.equal(p.active,100);assert.equal(p.delayMs,9990)
})
