export async function api(path,options={}){
 const controller=new AbortController();const timeout=setTimeout(()=>controller.abort(),60000)
 try{
  const r=await fetch('/api'+path,{...options,signal:controller.signal,headers:{'Content-Type':'application/json',...options.headers}})
  let data
  try{data=await r.json()}catch{throw new Error('The local server is unavailable. Please try again.')}
  if(!r.ok)throw new Error(data.detail?.message||'Request could not be completed')
  return data
 }catch(e){throw new Error(e.name==='AbortError'?'Request timed out. Save status is unknown; retry safely.':e.message)}finally{clearTimeout(timeout)}
}
export const post=(path,data)=>api(path,{method:'POST',body:JSON.stringify(data)})
