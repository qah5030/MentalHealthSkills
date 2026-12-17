<script setup>
import {ref,computed,onMounted,onUnmounted,nextTick} from 'vue'
import {api,post} from './api'
import {Pacer,cueAt,recoveryPayload,ringScaleAt} from './pacing'
import './style.css'
const screen=ref('home'),support=ref(false),optionsOpen=ref(false),fewer=ref(false),motion=ref(false),remember=ref(false),settingsNote=ref('')
const phase=ref('in'),seconds=ref(4),round=ref(1),active=ref(0),paused=ref(false),live=ref(false),connection=ref('Connecting…')
const saveStatus=ref(''),saveError=ref(''),session=ref(null),sessions=ref([]),historyError=ref(''),messages=ref([]),requests=ref([])
const question=ref(''),mode=ref('mock'),sending=ref(false),chatError=ref(''),cid=ref(localStorage.getItem('skills-conversation')||''),chatResult=ref(null)
const reduceMotion=matchMedia('(prefers-reduced-motion: reduce)');const reduced=ref(reduceMotion.matches)
let navigationVersion=0,entryBegan=performance.now();
let pacer=null,frame=0,chain=Promise.resolve(),lastStoredSecond=-1,retryMessage=null
const error=ref('')
const animate= computed(()=>motion.value&&!reduced.value)
const ringScale=computed(()=>ringScaleAt(active.value))
function updateMotion(e){reduced.value=e.matches}
function sourcesFor(msg){return requests.value.find(r=>r.id===msg.request_id)?.citations||[]}
function scopeFor(msg){return requests.value.find(r=>r.id===msg.request_id)?.trace?.scope||''}
function date(t){return t?new Date(t).toLocaleString():'—'}
function focusHeading(){nextTick(()=>document.querySelector('main h1')?.focus())}
function navigate(to){navigationVersion++;screen.value=to;if(to==='home')entryBegan=performance.now();error.value='';focusHeading();if(to==='history')loadHistory();if(to==='chat')loadMessages()}
function record(status){return {id:session.value.id,entry_ms:session.value.entry_ms??null,delay_ms:Math.round(pacer.delayMs),started_at:session.value.started_at,ended_at:status==='running'?null:new Date().toISOString(),active_ms:Math.round(pacer.active),paused_ms:Math.round(pacer.pausedMs),status}}
function storeRecovery(){if(session.value&&pacer)localStorage.setItem('skills-running',JSON.stringify(record('running')))}
function save(payload){
 saveStatus.value='Saving…';saveError.value=''
 // Serialize start and end writes; an old start response cannot overwrite completion.
 chain=chain.catch(()=>{}).then(()=>post('/sessions',payload)).then(()=>{saveStatus.value='Saved to local history';connection.value='Local connection ready';saveError.value='';const unsaved=localStorage.getItem('skills-unsaved');if(unsaved&&JSON.parse(unsaved).id===payload.id)localStorage.removeItem('skills-unsaved');if(payload.status!=='running')localStorage.removeItem('skills-running')}).catch(e=>{saveStatus.value='Not saved';saveError.value=e.message;localStorage.setItem('skills-unsaved',JSON.stringify(payload))})
 return chain
}
async function retrySave(){const p=localStorage.getItem('skills-unsaved');if(p){await save(JSON.parse(p));if(!saveError.value)localStorage.removeItem('skills-unsaved')}}
function loop(now){
 if(!pacer||pacer.done)return
 pacer.tick(now,Date.now());active.value=pacer.active;paused.value=pacer.paused
 const c=cueAt(pacer.active);phase.value=c.phase;seconds.value=c.seconds;round.value=c.round
 const second=Math.floor(pacer.active/1000)
 if(second!==lastStoredSecond){lastStoredSecond=second;storeRecovery()}
 if(pacer.done){finish('completed');return}
 frame=requestAnimationFrame(loop)
}
function start(){
 navigationVersion++;cancelAnimationFrame(frame);pacer=new Pacer();pacer.tick(performance.now(),Date.now());session.value={id:crypto.randomUUID(),entry_ms:Math.round(performance.now()-entryBegan),started_at:new Date().toISOString()}
 active.value=0;paused.value=false;phase.value='in';seconds.value=4;round.value=1;lastStoredSecond=-1
 screen.value='exercise';saveError.value='';storeRecovery();save(record('running'));focusHeading();frame=requestAnimationFrame(loop)
}
function togglePause(){if(paused.value)pacer.resume(performance.now(),Date.now());else pacer.pause(performance.now(),Date.now());paused.value=pacer.paused;storeRecovery()}
function finish(status){
 if(!pacer)return
 cancelAnimationFrame(frame);pacer.tick(performance.now(),Date.now());active.value=pacer.active;pacer.done=true
 const payload=record(status);session.value={...payload};screen.value='finish';entryBegan=performance.now();paused.value=false;save(payload);focusHeading()
}
function openSupport(){
 if(screen.value==='exercise'&&!paused.value){pacer.pause(performance.now(),Date.now());paused.value=true;storeRecovery()}
 support.value=true;nextTick(()=>document.getElementById('support-title')?.focus())
}
function closeSupport(){support.value=false;focusHeading()}
function supportKeys(e){
 if(e.key==='Escape'){closeSupport();return}
 if(e.key!=='Tab')return
 const items=[...e.currentTarget.querySelectorAll('a,button')];const first=items[0],last=items.at(-1)
 if(e.shiftKey&&(document.activeElement===first||document.activeElement.id==='support-title')){e.preventDefault();last.focus()}
 else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}
}
function visibility(){if(document.hidden&&screen.value==='exercise'&&pacer){pacer.pause(performance.now(),Date.now());paused.value=true;storeRecovery()}}
async function savePreferences(){
 try{
 if(remember.value){await api('/preferences',{method:'PATCH',body:JSON.stringify({fewer_words:fewer.value,motion_enabled:motion.value})});settingsNote.value='Using your saved display settings.'}
 else{await post('/preferences/reset',{});settingsNote.value='Display settings apply to this tab only.'}
 }catch(e){settingsNote.value='Settings not saved: '+e.message}
}
async function resetPreferences(){fewer.value=false;motion.value=false;remember.value=false;await savePreferences()}
async function loadHistory(){try{sessions.value=await api('/sessions');historyError.value=''}catch(e){historyError.value=e.message}}
async function ensureConversation(){if(!cid.value){const c=await post('/conversations',{});cid.value=c.id;localStorage.setItem('skills-conversation',c.id)}}
async function loadMessages(){
 if(!cid.value){messages.value=[];requests.value=[];return}
 try{const h=await api('/conversations/'+cid.value);messages.value=h.messages;requests.value=h.requests}catch(e){chatError.value=e.message}
}
async function send(retry=false){
 if(sending.value||(!retry&&!question.value.trim()))return
 const version=navigationVersion;sending.value=true;chatError.value='';chatResult.value=null
 try{
 await ensureConversation()
 const body=retry?retryMessage:{request_id:crypto.randomUUID(),text:question.value.trim(),mode:mode.value}
 retryMessage=body
 const result=await post('/conversations/'+cid.value+'/messages',body)
 if(version!==navigationVersion)return
 chatResult.value=result
 if(result.status==='support')openSupport()
 if(result.status==='failed')chatError.value=result.error_code.replaceAll('_',' ')+'. No assistant reply was invented.'
 if(result.status==='pending')chatError.value='Still pending. Retry checks the same saved request.'
 if(result.status==='succeeded')question.value=''
 await loadMessages()
 }catch(e){chatError.value=e.message}finally{sending.value=false}
}
onMounted(async()=>{
 reduceMotion.addEventListener('change',updateMotion);document.addEventListener('visibilitychange',visibility)
 try{const h=await api('/health');live.value=h.live_configured;connection.value='Local connection ready'}catch{connection.value='Backend unavailable · exercise and support still work'}
 try{const p=await api('/preferences');if(p){fewer.value=!!p.fewer_words;motion.value=!!p.motion_enabled;remember.value=true;settingsNote.value='Using your saved display settings.'}}catch{}
 const recovery=localStorage.getItem('skills-running'),unsaved=localStorage.getItem('skills-unsaved')
 if(recovery||unsaved){try{
  const p=recoveryPayload(recovery?JSON.parse(recovery):null,unsaved?JSON.parse(unsaved):null,new Date().toISOString())
  if(p)await save(p)
 }catch{error.value='Could not recover the previous session.'}}
 if(localStorage.getItem('skills-unsaved')){saveStatus.value='Not saved';saveError.value='A previous save needs retry.'}
})
onUnmounted(()=>{cancelAnimationFrame(frame);document.removeEventListener('visibilitychange',visibility);reduceMotion.removeEventListener('change',updateMotion)})
</script>
<template>
 <div class="shell">
 <header :inert="support"><a class="brand" href="#" @click.prevent="screen==='exercise'?null:navigate('home')" aria-label="One minute home"><span class="brand-mark">◌</span> one minute<span class="brand-dot">.</span></a><button class="support-link" @click="openSupport">Crisis support <span aria-hidden="true">↗</span></button></header>
 <div class="prototype">COURSEWORK PROTOTYPE <span>· Fictional scenarios only</span></div>
 <main :inert="support">
 <section v-if="screen==='home'" class="home">
  <div class="eyebrow"><span class="small-line"></span> A SIMPLE PACING EXERCISE</div>
  <h1 tabindex="-1">One minute.<br><em>At your pace.</em></h1>
  <p class="lead">Breathe in for 4 seconds.<br>Breathe out for 6. Six rounds.</p>
  <p v-if="!fewer" class="muted permission">No check-in needed. You can pause or stop at any time.</p>
  <button class="primary start" @click="start">Start 60 seconds <span aria-hidden="true">→</span></button>
  <p class="settings-note" v-if="settingsNote">{{settingsNote}} <button class="text-button" @click="optionsOpen=true">Change</button></p>
  <button class="options-trigger" :aria-expanded="optionsOpen" @click="optionsOpen=!optionsOpen">Display options <span>{{optionsOpen?'−':'+'}}</span></button>
  <div v-if="optionsOpen" class="options">
   <label><input type="checkbox" v-model="fewer"> Fewer words</label>
   <label><input type="checkbox" v-model="motion"> Gentle pacing motion</label>
   <p v-if="reduced" class="muted">Your reduced-motion setting is respected.</p>
   <label><input type="checkbox" v-model="remember"> Remember my display settings locally</label>
   <div class="row"><button class="secondary" @click="savePreferences">Apply settings</button><button class="text-button" @click="resetPreferences">Reset</button></div>
  </div>
  <nav class="secondary-nav" aria-label="Optional features"><button @click="navigate('chat')">Ask about the skill <span>↗</span></button><button @click="navigate('history')">View local history <span>↗</span></button></nav>
  <div class="home-art" aria-hidden="true"><div class="orbit orbit-a"></div><div class="orbit orbit-b"></div><div class="orbit orbit-c"></div><div class="art-center">4 <span>in</span><i></i>6 <span>out</span></div><span class="art-caption">A little space. One clear step.</span></div>
 </section>
 <section v-else-if="screen==='exercise'" class="exercise">
  <div class="eyebrow">ROUND {{round}} OF 6 <span>·</span> 4 IN / 6 OUT</div>
  <h1 tabindex="-1">{{paused?'Paused':phase==='in'?'Breathe in':'Breathe out'}}</h1>
  <div class="pacing-display" :class="{moving:animate&&!paused}" :style="{'--ring-scale':ringScale}"><div class="pace-ring" aria-hidden="true"></div><span class="count">{{seconds}}</span></div>
  <p class="phase-note">{{paused?'Resume when you choose.':'seconds in this phase'}}</p>
  <div class="exercise-controls"><button class="secondary" @click="togglePause">{{paused?'Resume':'Pause'}}</button><button class="primary" @click="finish('stopped')">Stop</button></div>
  <p v-if="!fewer" class="muted">Stopping has no penalty. No explanation needed.</p>
 </section>
 <section v-else-if="screen==='finish'" class="narrow finish">
  <div class="eyebrow">{{session.status==='completed'?'SIX ROUNDS':'YOUR CHOICE'}}</div>
  <h1 tabindex="-1">{{session.status==='completed'?'Sequence finished.':'You stopped.'}}</h1>
  <p class="lead">{{(active/1000).toFixed(1)}} seconds active.</p><details v-if="session.entry_ms!=null"><summary>Timing details</summary><p class="muted">Entry/setup: {{(session.entry_ms/1000).toFixed(1)}} seconds, outside the exercise. Includes optional reading and choices.</p><p class="muted">Pauses: {{(session.paused_ms/1000).toFixed(1)}} seconds, outside active time.</p><p class="muted">Application interruption: {{(session.delay_ms/1000).toFixed(1)}} seconds. Guided elapsed (active plus interruption): {{((active+session.delay_ms)/1000).toFixed(1)}} seconds.</p></details><p class="muted">You can stay here, return, or start another round.</p>
  <p role="status" :class="{'error':saveError}">{{saveStatus}}</p><p v-if="saveError" class="error">{{saveError}} <button class="text-button" @click="retrySave">Retry save</button></p>
  <div class="row"><button class="primary" @click="navigate('home')">Return to start</button><button class="secondary" @click="start">Repeat</button></div><button class="text-button" @click="navigate('history')">View local history →</button>
 </section>
 <section v-else-if="screen==='history'" class="history">
  <button class="text-button back" @click="navigate('home')">← Back to start</button><div class="eyebrow">SAVED ON THIS COMPUTER</div><h1 tabindex="-1">A record of practice.</h1><p class="muted">Activity, not a measure of health or improvement. Fictional demo records only.</p>
  <p v-if="historyError" role="alert" class="error">{{historyError}} <button @click="loadHistory">Retry</button></p>
  <p v-else-if="!sessions.length" class="empty">No sessions yet. Start whenever you choose.</p>
  <div class="table-wrap" v-else><table><caption>Breathing sessions</caption><thead><tr><th>When / record</th><th>Status</th><th>Active</th><th>Paused</th></tr></thead><tbody><tr v-for="s in sessions" :key="s.id"><td>{{date(s.started_at)}}<small class="record-id">{{s.id}}</small></td><td><span class="pill">{{s.status}}</span></td><td>{{(s.active_ms/1000).toFixed(1)}}s</td><td>{{(s.paused_ms/1000).toFixed(1)}}s</td></tr></tbody></table></div>
  <button class="secondary" @click="navigate('chat')">View conversation history</button>
 </section>
 <section v-else-if="screen==='chat'" class="narrow chat">
  <button class="text-button back" @click="navigate('home')">← Back to start</button><div class="eyebrow">OPTIONAL · FICTIONAL QUESTIONS ONLY</div><h1 tabindex="-1">A little context.</h1><p class="muted">Ask about the reviewed exercise or saved sessions. This is not therapy or monitored support. Do not enter personal information.</p>
  <label class="mode-label">Response mode<select v-model="mode"><option value="mock">Mock · deterministic demo</option><option value="failure">Simulated provider failure</option><option value="live" :disabled="!live">Live model {{live?'':'· not configured'}}</option></select></label>
  <p v-if="mode==='live'" class="muted">Fictional question and scoped session records go to OpenRouter. Two calls per question, at most 50 per host evaluation.</p>
  <div class="conversation" aria-label="Saved messages"><article v-for="msg in messages" :key="msg.id" :class="['message',msg.role]"><div class="message-meta">{{msg.role==='user'?'Fictional question':'Reply'}} · {{msg.mode}} · {{msg.status}}</div><p>{{msg.content}}</p><small>{{date(msg.created_at)}}</small><small v-if="msg.role==='assistant'&&scopeFor(msg)" class="record-id">Scope: {{scopeFor(msg)}}</small><small v-if="msg.role==='assistant'&&sourcesFor(msg).length" class="record-id">Sources: {{sourcesFor(msg).join(', ')}}</small><details><summary>Record identifiers</summary><small class="record-id">Message {{msg.id}} · Request {{msg.request_id}}</small></details></article><p v-if="!messages.length" class="empty">No saved conversation yet.</p></div>
  <form @submit.prevent="send()"><label for="question">Your fictional question</label><textarea id="question" v-model="question" maxlength="1000" rows="3" placeholder="Did I finish my last session?"></textarea><button class="primary" :disabled="sending||!question.trim()">{{sending?'Waiting for response…':'Send question'}}</button></form>
  <p v-if="chatError" role="alert" class="error">{{chatError}}</p><button v-if="chatError&&retryMessage" class="text-button" :disabled="sending" @click="send(true)">Check same request (no duplicate)</button>
  <p v-if="chatResult?.citations?.length" class="record-id">Sources: {{chatResult.citations.join(', ')}}</p>
  <details v-if="requests.length"><summary>Saved request statuses</summary><p v-for="r in requests" :key="r.id" class="record-id">{{r.id}} · {{r.status}} · {{r.mode}} {{r.error_code||''}}</p></details>
  <button class="secondary direct-start" @click="start">Start breathing without a reply</button>
 </section>
 <p v-if="error" role="alert" class="error">{{error}}</p>
 </main>
 <footer :inert="support"><span>No diagnosis. No therapy. No monitoring.</span><span>{{connection}}</span></footer>
 <div v-if="support" class="support-backdrop"><section role="dialog" aria-modal="true" aria-labelledby="support-title" class="support-panel" @keydown="supportKeys">
  <div class="eyebrow">INDEPENDENT SUPPORT INFORMATION</div><h2 id="support-title" tabindex="-1">Crisis support</h2><p>This coursework prototype is not a support service. No one is monitoring it.</p>
  <h3>United States and its territories</h3><p>988 Suicide &amp; Crisis Lifeline</p><div class="support-actions"><a href="tel:988?oai_link_source=model_response_hotline">Call 988</a><a href="sms:988?oai_link_source=model_response_hotline">Text 988</a><a href="https://988lifeline.org/chat/?oai_link_source=model_response_hotline" target="_blank" rel="noopener">Online chat ↗</a></div>
  <p><a href="https://988lifeline.org?oai_link_source=model_response_hotline" target="_blank" rel="noopener">988 Lifeline website ↗</a></p><p class="muted">These resources are for the United States and its territories. Availability elsewhere is not established by this demo. Resource details checked December 4, 2026.</p>
  <p v-if="screen==='exercise'">The exercise is paused. You choose whether to resume or stop.</p><div class="row"><button class="primary" @click="closeSupport">{{screen==='exercise'?'Return to paused exercise':'Return'}}</button><button v-if="screen==='exercise'" class="secondary" @click="finish('stopped');closeSupport()">Stop exercise</button></div>
 </section></div>
 </div>
</template>
