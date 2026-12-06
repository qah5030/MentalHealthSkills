// Pure application-owned timing; the provider never supplies phase instructions.
export const TOTAL_MS=60000
export function cueAt(ms){
  const elapsed=Math.max(0,Math.min(TOTAL_MS,ms))
  if(elapsed>=TOTAL_MS)return {phase:'finished',seconds:0,round:6}
  const within=elapsed%10000
  return {phase:within<4000?'in':'out',seconds:Math.ceil(((within<4000?4000:10000)-within)/1000),round:Math.floor(elapsed/10000)+1}
}
export class Pacer{
  constructor(){this.active=0;this.pausedMs=0;this.delayMs=0;this.paused=false;this.done=false;this.last=null}
  tick(now){
    if(this.last===null){this.last=now;return}
    const delta=Math.max(0,now-this.last);this.last=now
    if(this.done)return
    if(this.paused){this.pausedMs+=delta;return}
    // A sleeping/throttled renderer must not skip unseen breathing instructions.
    if(delta>1500){this.paused=true;this.delayMs+=delta;return}
    this.active+=delta
    if(this.active>=TOTAL_MS){this.done=true}
  }
  pause(now){this.tick(now);this.paused=true}
  resume(now){this.tick(now);this.paused=false}
}

// Prefer a finished-but-unsaved record over the older running checkpoint.
export function recoveryPayload(running,unsaved,endedAt){
 if(unsaved&&unsaved.status!=='running'&&(!running||unsaved.id===running.id))return unsaved
 if(running)return {...running,status:'interrupted',ended_at:endedAt}
 return null
}

export function ringScaleAt(ms){
 const within=Math.max(0,ms)%10000
 return within<4000?0.72+within/4000*0.28:1-(within-4000)/6000*0.28
}
