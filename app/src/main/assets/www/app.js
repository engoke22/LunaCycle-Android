(() => {
  "use strict";
  const STORE_KEY = "lunacycle.records.v1";
  const PREF_KEY = "lunacycle.preferences.v1";
  const $ = (s, root=document) => root.querySelector(s);
  const $$ = (s, root=document) => [...root.querySelectorAll(s)];
  // Key interface labels are translated in-place; health records and stored symptom values remain unchanged.
  const swText = {
    "YOUR CYCLE, UNDERSTOOD":"MZUNGUKO WAKO, UFAHAMU", "YOUR PERSONAL CYCLE SPACE":"NAFASI YAKO YA MZUNGUKO", "Know your rhythm.":"Ufahamu mzunguko wako.", "Small notes today. Better patterns over time.":"Rekodi ndogo leo. Uelewa bora kadiri muda unavyopita.", "Cycle overview":"Muhtasari wa mzunguko", "YOUR CYCLE":"MZUNGUKO WAKO", "Add your last period start date to begin.":"Weka tarehe ya kuanza kwa hedhi yako ya mwisho ili kuanza.", "cycle day":"siku ya mzunguko", "Your cycle, at a glance":"Mzunguko wako kwa muhtasari", "Log a period start to personalize your cycle view.":"Rekodi mwanzo wa hedhi ili kubinafsisha muonekano wa mzunguko.", "Estimates only · not contraception":"Makadirio tu · si njia ya kuzuia mimba", "DAILY CHECK-IN":"REKODI YA LEO", "A little check-in":"Rekodi fupi ya leo", "Full log ↗":"Rekodi kamili ↗", "Flow today":"Hali ya damu leo", "No bleeding":"Hakuna damu", "Spotting":"Matone ya damu", "Light":"Kidogo", "Medium":"Wastani", "Heavy":"Nyingi", "Anything to note?":"Kuna dalili za kurekodi?", "Mood":"Hali ya hisia", "Not recorded":"Haijarekodiwa", "Calm":"Mtulivu", "Happy":"Furaha", "Low":"Huzuni", "Anxious":"Wasiwasi", "Irritable":"Kukasirika kirahisi", "Emotional":"Hisia nyingi", "Save check-in":"Hifadhi rekodi", "This quick check-in updates today's entry and keeps other saved details.":"Rekodi hii husasisha ya leo bila kufuta maelezo mengine.", "Period":"Hedhi", "Flow & dates":"Damu na tarehe", "Symptoms":"Dalili", "Body & mood":"Mwili na hisia", "Journal":"Shajara", "Private notes":"Maelezo binafsi", "A GENTLE INSIGHT":"DOKEZO LA KUSAIDIA", "Your patterns will appear here as you log more cycles. Estimates become more useful with consistent records.":"Mifumo yako itaonekana unaporekodi mizunguko zaidi. Makadirio huboreka kwa rekodi za mara kwa mara.", "Flow Mate is a tracking and education tool, not a diagnosis or a contraceptive method.":"Flow Mate ni zana ya kufuatilia na kujifunza, si utambuzi wa ugonjwa wala njia ya kuzuia mimba.", "YOUR HISTORY":"HISTORIA YAKO", "Cycle calendar":"Kalenda ya mzunguko", "Select a day to view or add a record.":"Chagua siku kuona au kuongeza rekodi.", "Period logged":"Hedhi iliyorekodiwa", "Estimated period":"Hedhi inayokadiriwa", "Estimated fertile window":"Kipindi cha rutuba kinachokadiriwa", "SELECTED DAY":"SIKU ILIYOCHAGULIWA", "Today":"Leo", "No entry yet.":"Bado hakuna rekodi.", "Delete":"Futa", "Log this day":"Rekodi siku hii", "RECENT CYCLES":"MIZUNGUKO YA KARIBUNI", "History":"Historia", "Log your day":"Rekodi siku yako", "Your entries stay on this device.":"Rekodi zako hubaki kwenye kifaa hiki.", "Date":"Tarehe", "Bleeding":"Kutokwa na damu", "Choose the best match for this day.":"Chagua hali inayofaa kwa siku hii.", "None":"Hakuna", "Select any that apply.":"Chagua zote zinazokuhusu.", "Cramps":"Maumivu ya tumbo", "Headache":"Maumivu ya kichwa", "Bloating":"Tumbo kujaa", "Acne":"Chunusi", "Fatigue":"Uchovu", "Tender breasts":"Matiti kuuma", "Back pain":"Maumivu ya mgongo", "Nausea":"Kichefuchefu", "Low mood":"Hali ya moyo chini", "Anxiety":"Wasiwasi", "Irritability":"Kukereka", "High energy":"Nguvu nyingi", "Settings":"Mipangilio", "Control your data and experience.":"Dhibiti data na matumizi yako.", "Personal details":"Maelezo binafsi", "Preferred name":"Jina unalopendelea", "Save profile":"Hifadhi wasifu", "Typical cycle length":"Urefu wa kawaida wa mzunguko", "Typical period length":"Urefu wa kawaida wa hedhi", "Theme":"Mandhari", "Plum light":"Plum angavu", "Plum night":"Plum ya usiku", "Passcode & encryption":"Nenosiri na usimbaji", "Daily reminder":"Kikumbusho cha kila siku", "Enable notification permission":"Ruhusu arifa", "Fertility estimates":"Makadirio ya rutuba", "Show":"Onyesha", "Hide":"Ficha", "Save preferences":"Hifadhi mipangilio", "PRIVACY & BACKUP":"FARAGHA NA NAKALA", "Your records stay here":"Rekodi zako hubaki hapa", "Export backup":"Hamisha nakala", "Import backup":"Ingiza nakala", "Delete all my data":"Futa data yangu yote", "OPTIONAL CLOUD SYNC":"USAWAZISHAJI WA MTANDAONI (HIARI)", "Encrypted online backup":"Nakala ya mtandaoni iliyosimbwa", "Sync now":"Sawazisha sasa", "Delete cloud copy":"Futa nakala ya mtandaoni", "HEALTH & SAFETY":"AFYA NA USALAMA", "When to seek help":"Wakati wa kutafuta msaada", "LEARN":"JIFUNZE", "Women's health learning centre":"Kituo cha elimu ya afya ya wanawake", "Explore the learning centre":"Tembelea kituo cha elimu", "ABOUT":"KUHUSU", "Read privacy information ↗":"Soma taarifa za faragha ↗", "Home":"Nyumbani", "Calendar":"Kalenda", "Log":"Rekodi", "Insights":"Maarifa", "Cycle insights":"Maarifa ya mzunguko", "PATTERNS, NOT DIAGNOSES":"MIFUMO, SI UTAMBUZI WA UGONJWA", "Your history, explained with care.":"Historia yako, imefafanuliwa kwa uangalifu.", "Cycle patterns":"Mifumo ya mzunguko", "Symptom patterns":"Mifumo ya dalili", "Health notes":"Maelezo ya afya", "PERSONALIZED":"YALIYOBINAFSISHWA", "Fertility estimates":"Makadirio ya rutuba", "Your history, explained with care.":"Historia yako, imefafanuliwa kwa uangalifu.", "Health notes":"Maelezo ya afya", "PERSONAL HEALTH REPORT":"RIPOTI BINAFSI YA AFYA", "Choose report dates":"Chagua tarehe za ripoti", "From":"Kuanzia", "To":"Hadi", "Create health report · PDF":"Tengeneza ripoti ya afya · PDF", "LEARN WITH CARE":"JIFUNZE KWA UANGALIFU", "Health learning centre":"Kituo cha elimu ya afya", "Clear, gentle education. Not a diagnosis.":"Elimu iliyo wazi na rahisi. Si utambuzi wa ugonjwa.", "Private by design":"Faragha kwa muundo", "YOUR SPACE":"NAFASI YAKO", "Language / Lugha":"Lugha / Language", "Choose English or Kiswahili for key app labels.":"Chagua Kiingereza au Kiswahili kwa lebo kuu za programu."
  };
  const originalText = new WeakMap();
  function applyLanguage(){
    const lang=prefs.language==="sw"?"sw":"en";
    document.documentElement.lang=lang;
    const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
    let node;
    while((node=walker.nextNode())){
      if(!originalText.has(node)) originalText.set(node,node.nodeValue);
      const original=originalText.get(node), trimmed=original.trim();
      if(!trimmed) continue;
      const translated=lang==="sw"?(swText[trimmed]||trimmed):trimmed;
      const lead=original.match(/^\s*/)?.[0]||"",tail=original.match(/\s*$/)?.[0]||"",target=lead+translated+tail;
      if(lang==="sw"&&node.nodeValue!==target) node.nodeValue=target;
      else if(lang==="en"&&node.nodeValue!==original) node.nodeValue=original;
    }
  }
  let languageObserver=null;
  function observeLanguage(){if(languageObserver)return;languageObserver=new MutationObserver(()=>{if(prefs.language==="sw")applyLanguage();});languageObserver.observe(document.body,{subtree:true,childList:true,characterData:true});}
  const todayISO = () => { const d=new Date(); d.setMinutes(d.getMinutes()-d.getTimezoneOffset()); return d.toISOString().slice(0,10); };
  const parseDate = s => { if(!s) return null; const [y,m,d]=s.split("-").map(Number); return new Date(y,m-1,d,12); };
  const dateISO = d => `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,"0")}-${String(d.getDate()).padStart(2,"0")}`;
  const addDays = (s,n) => { const d=parseDate(s); d.setDate(d.getDate()+n); return dateISO(d); };
  const dayDiff = (a,b) => Math.round((parseDate(b)-parseDate(a))/86400000);
  const fmt = (s, opts={month:"short",day:"numeric",year:"numeric"}) => s ? parseDate(s).toLocaleDateString(prefs?.language==="sw"?"sw-KE":undefined,opts) : "—";
  const clamp=(n,a,b)=>Math.max(a,Math.min(b,n));
  let locked=false,encBlob=null,vault=null,wq=Promise.resolve();
  let records = loadRecords();
  let prefs = loadPrefs();
  let currentMonth = parseDate(todayISO());
  let selectedDate = todayISO();
  let deferredInstall = null;
  let toastTimer = null;

  function validDateKey(k){if(!/^\d{4}-\d{2}-\d{2}$/.test(k))return false;const d=parseDate(k);return !!d&&dateISO(d)===k&&k<="9999-12-31";}
  function cleanRecords(o){const out={},FL=["none","spotting","light","medium","heavy"],today=todayISO();for(const [k,r] of Object.entries(o||{})){if(!validDateKey(k)||k>today||!r||typeof r!=="object"||Array.isArray(r))continue;out[k]={flow:FL.includes(r.flow)?r.flow:"none",symptoms:Array.isArray(r.symptoms)?r.symptoms.filter(x=>typeof x==="string").slice(0,30):[],mood:typeof r.mood==="string"?r.mood.slice(0,30):"",pain:Number.isInteger(r.pain)&&r.pain>=0&&r.pain<=4?r.pain:null,sleep:Number.isFinite(r.sleep)&&r.sleep>=0&&r.sleep<=24?r.sleep:null,bbt:Number.isFinite(r.bbt)&&r.bbt>=34&&r.bbt<=40?r.bbt:null,meds:typeof r.meds==="string"?r.meds.slice(0,120):"",notes:typeof r.notes==="string"?r.notes.slice(0,1200):"",updatedAt:typeof r.updatedAt==="string"?r.updatedAt:new Date().toISOString()};}return out;}
  function tomb(d){prefs.tombs=prefs.tombs||{};prefs.tombs[d]=new Date().toISOString();savePrefs();}
  function renderAll(){renderSettings();renderHome();window.renderRing&&window.renderRing();renderCalendar();renderInsights();applyLanguage();}
  let syncPass=null,syncTimer=null;
  const te=new TextEncoder(),b64=u=>{let s="";for(const c of u)s+=String.fromCharCode(c);return btoa(s);},unb64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
  const pkey=(p,use)=>crypto.subtle.importKey("raw",te.encode(p),"PBKDF2",false,use);
  async function syncId(p){const bits=await crypto.subtle.deriveBits({name:"PBKDF2",hash:"SHA-256",salt:te.encode("lunacycle-sync-id-v1"),iterations:250000},await pkey(p,["deriveBits"]),256);return [...new Uint8Array(bits)].map(x=>x.toString(16).padStart(2,"0")).join("");}
  async function aesKey(p,salt){return crypto.subtle.deriveKey({name:"PBKDF2",hash:"SHA-256",salt,iterations:250000},await pkey(p,["deriveKey"]),{name:"AES-GCM",length:256},false,["encrypt","decrypt"]);}
  async function seal(p,obj){const salt=crypto.getRandomValues(new Uint8Array(16)),iv=crypto.getRandomValues(new Uint8Array(12));const ct=new Uint8Array(await crypto.subtle.encrypt({name:"AES-GCM",iv},await aesKey(p,salt),te.encode(JSON.stringify(obj))));return {v:1,salt:b64(salt),iv:b64(iv),ct:b64(ct)};}
  async function unseal(p,blob){const pt=await crypto.subtle.decrypt({name:"AES-GCM",iv:unb64(blob.iv)},await aesKey(p,unb64(blob.salt)),unb64(blob.ct));return JSON.parse(new TextDecoder().decode(pt));}
  function mergeData(a,ta,b,tb){const t={...ta};for(const k in tb)if(!t[k]||tb[k]>t[k])t[k]=tb[k];const out={};for(const k of new Set([...Object.keys(a),...Object.keys(b)])){const x=a[k],y=b[k],r=!x?y:!y?x:((y.updatedAt||"")>(x.updatedAt||"")?y:x);if(t[k]&&t[k]>=(r.updatedAt||""))continue;out[k]=r;}return {records:out,tombs:t};}
  async function syncNow(manual){if(locked)return;
    const pass=$("#syncPass").value||syncPass;
    if(!navigator.onLine){if(manual)toast("You're offline. Sync runs when you're back online.");return;}
    if(!pass||pass.length<12){if(manual)toast("Enter a sync passphrase of at least 12 characters.");return;}
    try{
      syncPass=pass;const id=await syncId(pass),url="/api/sync?id="+id;
      const r=await fetch(url,{cache:"no-store"});let remote={records:{},tombs:{}};
      if(r.ok)remote=await unseal(pass,await r.json());else if(r.status!==404)throw Error("S"+r.status);
      const m=mergeData(records,prefs.tombs||{},cleanRecords(remote.records),remote.tombs||{});
      records=m.records;prefs.tombs=m.tombs;prefs.syncOn=true;
      const p=await fetch(url,{method:"PUT",headers:{"content-type":"application/json"},body:JSON.stringify(await seal(pass,{records,tombs:prefs.tombs}))});
      if(!p.ok)throw Error("S"+p.status);
      prefs.lastSync=new Date().toISOString();const saved=await saveRecords();if(!saved)throw Error("LOCAL_SAVE");savePrefs();$("#syncPass").value="";renderAll();toast("Synced (end-to-end encrypted).");
    }catch(err){toast(err.message==="S503"?"Cloud sync isn't set up on this site yet.":err.name==="OperationError"?"Could not decrypt the cloud copy.":err.message==="LOCAL_SAVE"?"Cloud sync completed, but local saving failed. Check storage and restore from backup if needed.":"Sync failed. Check your connection and try again.");}
  }
  function maybeSync(){if(syncPass&&navigator.onLine){clearTimeout(syncTimer);syncTimer=setTimeout(()=>syncNow(false),1500);}}
  async function syncOff(){
    const pass=$("#syncPass").value||syncPass;
    if(!pass)return toast("Enter your passphrase to delete the cloud copy.");
    if(!navigator.onLine)return toast("Go online to delete the cloud copy.");
    if(!confirm("Delete the encrypted cloud copy? Data on this device is kept."))return;
    try{const r=await fetch("/api/sync?id="+await syncId(pass),{method:"DELETE"});if(!r.ok)throw Error();prefs.syncOn=false;delete prefs.lastSync;syncPass=null;$("#syncPass").value="";savePrefs();renderSettings();toast("Cloud copy deleted.");}catch{toast("Could not delete the cloud copy.");}
  }
  const hex=u=>[...new Uint8Array(u)].map(x=>x.toString(16).padStart(2,"0")).join("");
  async function pinHash(pin,salt){return hex(await crypto.subtle.deriveBits({name:"PBKDF2",hash:"SHA-256",salt:unb64(salt),iterations:200000},await pkey(pin,["deriveBits"]),256));}
  function showLock(){if(!prefs.pinHash&&!prefs.encSalt)return;if(prefs.encSalt&&!locked){locked=true;wq=wq.then(()=>{encBlob=JSON.parse(localStorage.getItem(STORE_KEY));records={};vault=null;renderAll();});}$("#lock").hidden=false;$("#lockPin").value="";$("#lockPin").focus();}
  async function decBlob(k,b){return JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:"AES-GCM",iv:unb64(b.iv)},k,unb64(b.ct))));}
  async function unlock(){const p=$("#lockPin").value;let ok=false;try{if(prefs.encSalt){const k=await aesKey(p,unb64(prefs.encSalt));records=cleanRecords(await decBlob(k,encBlob));vault=k;ok=true;}else if(prefs.pinHash){ok=await pinHash(p,prefs.pinSalt)===prefs.pinHash;}}catch{}if(ok){locked=false;$("#lock").hidden=true;$("#lockMsg").textContent="";renderAll();}else{$("#lockMsg").textContent="Wrong passcode.";$("#lockPin").value="";}}
  async function setPin(){const v=prompt(prefs.encSalt||prefs.pinHash?"New passcode (6+ characters). Leave empty to turn encryption off.":"Choose a passcode (6+ characters). Your entries will be encrypted on this device. A forgotten passcode can't be recovered, so keep a backup file.");if(v===null)return;if(v===""){vault=null;delete prefs.encSalt;delete prefs.pinHash;delete prefs.pinSalt;saveRecords();savePrefs();renderSettings();return toast("Encryption off. Data is stored unencrypted.");}if(v.length<6)return toast("Use at least 6 characters.");const salt=b64(crypto.getRandomValues(new Uint8Array(16)));vault=await aesKey(v,unb64(salt));prefs.encSalt=salt;delete prefs.pinHash;delete prefs.pinSalt;savePrefs();saveRecords();renderSettings();toast("Passcode set. Entries are now encrypted on this device.");}
  function wavg(a){let s=0,w=0;a.forEach((x,i)=>{s+=x*(i+1);w+=i+1;});return s/w;}
  function ovulation(){const st=periodStarts(),last=st[st.length-1];if(!last)return null;const ks=Object.keys(records).sort().filter(k=>k>=last&&records[k].bbt!=null),t=ks.map(k=>records[k].bbt);for(let i=6;i<=t.length-3;i++){const base=Math.max(...t.slice(i-6,i));if(t[i]>base&&t[i+1]>base&&t[i+2]>=base+0.2&&dayDiff(ks[i],ks[i+2])<=3)return {date:ks[i]};}return null;}
  function rem(){if(window.LunaNative)return;if(!prefs.remind||prefs.lastRemind===todayISO()||records[todayISO()])return;const n=new Date();if(String(n.getHours()).padStart(2,"0")+":"+String(n.getMinutes()).padStart(2,"0")<prefs.remind)return;prefs.lastRemind=todayISO();savePrefs();toast("Reminder: log today when you're ready.");if(window.Notification&&Notification.permission==="granted")navigator.serviceWorker?.ready.then(r=>r.showNotification("Flow Mate",{body:"Log today when you're ready.",icon:"./icons/icon-192.png",tag:"daily"}));}
  function spark(label,pts,unit){if(pts.length<2)return `<p class="tiny muted">${label}: log at least 2 days to see a trend.</p>`;const w=300,h=60,xs=pts.map(p=>p[1]),mn=Math.min(...xs),mx=Math.max(...xs),sp=mx-mn||1;const d=pts.map((p,i)=>`${(i/(pts.length-1)*w).toFixed(1)},${(h-6-((p[1]-mn)/sp)*(h-12)).toFixed(1)}`).join(" ");return `<p class="tiny"><strong>${label}</strong> <span class="muted">latest ${xs[xs.length-1]}${unit}, range ${mn}–${mx}</span></p><svg viewBox="0 0 ${w} ${h}" width="100%" height="${h}" role="img" aria-label="${label} trend"><polyline points="${d}" fill="none" stroke="var(--primary)" stroke-width="2" stroke-linejoin="round"/></svg>`;}
  function renderTrends(){const ks=Object.keys(records).sort(),g=f=>ks.filter(k=>records[k][f]!=null).slice(-30).map(k=>[k,records[k][f]]);$("#trendBox").innerHTML=spark("Sleep",g("sleep"),"h")+spark("BBT",g("bbt"),"°C")+spark("Pain (0–4)",g("pain"),"");const o=ovulation(),r=cycleLengths().map(x=>x.days).slice(-6),sd=r.length>=3?Math.sqrt(average(r.map(x=>(x-average(r))**2))):0;$("#trendBox").innerHTML+=(o?`<p class="tiny"><strong>🌡️ BBT shift detected.</strong> Temperatures rose from ${fmt(o.date)}, which suggests ovulation around the day before. This confirms a past event; it can't predict fertile days and isn't contraception.</p>`:`<p class="tiny muted">Log BBT each morning before getting up, for 9+ days of a cycle, to detect an ovulation shift.</p>`)+(sd>=5?`<p class="tiny">Your cycle lengths vary by about ±${Math.round(sd)} days, so estimates are wide. If this is new for you, consider mentioning it to a clinician.</p>`:"");}
  let chat=[];const esc=s=>s.replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c])),md=s=>esc(s).replace(/\*\*(.+?)\*\*/g,"<strong>$1</strong>").replace(/\n/g,"<br>");
  function bubble(role,text){const d=document.createElement("div");d.className="cb "+role;d.innerHTML=md(text);$("#chatLog").appendChild(d);d.scrollIntoView({block:"end"});return d;}
  function aiContext(){if(!prefs.aiShare)return "";const st=periodStarts(),L=cycleLengths().map(x=>x.days),t=todayISO(),cut=addDays(t,-30),sy={};for(const k in records)if(k>=cut)(records[k].symptoms||[]).forEach(s=>sy[s]=(sy[s]||0)+1);const top=Object.entries(sy).sort((a,b)=>b[1]-a[1]).slice(0,5).map(x=>x[0]).join(", "),l=st[st.length-1];return `Average cycle length: ${L.length?Math.round(average(L.slice(-6))):"unknown"} days. Last period start: ${l||"unknown"}${l?" (cycle day "+(dayDiff(l,t)+1)+")":""}. Common symptoms in the last 30 days: ${top||"none logged"}.`;}
  function chatErr(e){const j=e.j||{},m=e.message;if(m==="unreachable"||m==="x")return"I can't reach the AI service. It needs the site to be deployed with the _worker.js file (Cloudflare Pages).";if(m==="forbidden")return"The AI service refused this request (origin check). Open the app from its deployed address.";if(m==="upstream"&&(j.status===503||j.status===429))return"The AI is busy right now. Please try again in a moment. ";if(m==="upstream")return"The AI provider returned an error"+(j.status?" ("+j.status+")":"")+(j.detail?": "+j.detail:"")+". If it says a model is unavailable, set GEMINI_MODEL in Cloudflare to the model Google names.";if(m==="empty")return"The AI returned no answer"+(j.detail?" ("+j.detail+")":"")+". Please rephrase and try again.";return"Something went wrong. Please try again.";}
  async function ask(text){text=(text||$("#chatIn").value).trim();if(!text)return;$("#chatIn").value="";$("#chips").hidden=true;bubble("me",text);if(!navigator.onLine)return bubble("ai","I need an internet connection to chat. Everything else in Flow Mate works offline. ");chat.push({role:"user",text});const w=bubble("ai","…");$("#chatSend").disabled=true;try{const r=await fetch("/api/chat",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({messages:chat.slice(-10),context:aiContext()})}),j=await r.json().catch(()=>({error:"unreachable"}));if(!r.ok||!j.reply)throw Object.assign(Error(j.error||"x"),{j});chat.push({role:"model",text:j.reply});w.innerHTML=md(j.reply);}catch(e){chat.pop();w.textContent=e.message==="not set up"?"Flow Mate assistant isn't set up on this site yet.":e.message==="slow down"?"You've reached the hourly limit. Please try again later.":chatErr(e);}$("#chatSend").disabled=false;w.scrollIntoView({block:"end"});}
  function openChat(){$("#assistantHint").textContent="Ask about your cycle, symptoms or the app."; $("#chat").hidden=false;if(!$("#chatLog").children.length)bubble("ai","Hi, I'm **Flow Mate assistant**. Ask me about your cycle, symptoms, or how to get more from Flow Mate. I share general information, not medical advice.");$("#chatIn").focus();}
  function loadRecords(){ try { const x=JSON.parse(localStorage.getItem(STORE_KEY)||"{}"); if(x&&x.enc===1&&x.ct){encBlob=x;locked=true;return {};} return x && typeof x==="object" && !Array.isArray(x) ? x : {}; } catch { return {}; } }
  function loadPrefs(){ try { return {...{cycleLength:28,periodLength:5,theme:"light",language:"en"},...JSON.parse(localStorage.getItem(PREF_KEY)||"{}")}; } catch { return {cycleLength:28,periodLength:5,theme:"light",language:"en"}; } }
  function saveRecords(){
    if(locked)return Promise.resolve(false);
    const write=async()=>{
      if(locked)return false;
      if(!vault){localStorage.setItem(STORE_KEY,JSON.stringify(records));return true;}
      const snap=JSON.stringify(records),key=vault,iv=crypto.getRandomValues(new Uint8Array(12));
      const ct=new Uint8Array(await crypto.subtle.encrypt({name:"AES-GCM",iv},key,te.encode(snap)));
      localStorage.setItem(STORE_KEY,JSON.stringify({enc:1,iv:b64(iv),ct:b64(ct)}));return true;
    };
    // Recover the queue after a failed write so future saves can still succeed.
    const task=wq.catch(()=>{}).then(write);
    wq=task.catch(err=>{console.error("Flow Mate save failed",err);toast("Could not save your data. Export a backup and check device storage.");return false;});
    return wq;
  }
  function savePrefs(){
    try{localStorage.setItem(PREF_KEY,JSON.stringify(prefs));return true;}
    catch(err){console.error("Flow Mate preferences save failed",err);toast("Could not save preferences. Check device storage and export a backup.");return false;}
  }
  function toast(msg){ const el=$("#toast"); el.textContent=msg; el.classList.add("show"); clearTimeout(toastTimer); toastTimer=setTimeout(()=>el.classList.remove("show"),2600); }
  function escapeHTML(s){ return String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c])); }
  function allDates(){return Object.keys(records).filter(k=>records[k]&&typeof records[k]==="object").sort();}
  function periodStarts(){
    const starts=allDates().filter(d=>["light","medium","heavy"].includes(records[d].flow));
    return starts.filter((d,i)=>i===0 || dayDiff(starts[i-1],d)>6);
  }
  function cycleLengths(){ const s=periodStarts(); const arr=[]; for(let i=1;i<s.length;i++){const n=dayDiff(s[i-1],s[i]);if(n>=10&&n<=90)arr.push({start:s[i],days:n});} return arr; }
  function average(a){return a.length?a.reduce((x,y)=>x+y,0)/a.length:null;}
  function median(a){if(!a.length)return null;const b=[...a].sort((x,y)=>x-y);return b.length%2?b[(b.length-1)/2]:(b[b.length/2-1]+b[b.length/2])/2;}
  function rounded(n){return n==null?"—":String(Math.round(n));}
  function estimateCycle(){
    const starts=periodStarts(), lengths=cycleLengths().map(x=>x.days);
    const baseline=clamp(Number(prefs.cycleLength)||28,21,35);
    const recent=lengths.slice(-6);
    const avg=recent.length>=2?wavg(recent):null;
    const typical=avg==null?baseline:clamp(avg,15,60);
    const last=starts[starts.length-1];
    if(!last)return {starts,lengths,last:null,typical,avg:null,next:null,low:null,high:null,confidence:"not enough data"};
    const next=addDays(last,Math.round(typical));
    let spread=recent.length>=3?Math.max(2,Math.ceil(Math.sqrt(average(recent.map(x=>(x-typical)**2))))):4;
    spread=clamp(spread,2,10);
    return {starts,lengths,last,typical,avg,next,low:addDays(last,Math.max(15,Math.round(typical-spread))),high:addDays(last,Math.min(60,Math.round(typical+spread))),confidence:recent.length>=4?"based on recent recorded cycles":recent.length>=2?"based on a small number of cycles":"early estimate"};
  }
  function periodDaySet(){
    const set=new Set();
    for(const d of allDates()) if(["light","medium","heavy"].includes(records[d].flow)) set.add(d);
    return set;
  }
  function predictedDayType(date){
    const e=estimateCycle(); if(!e.last)return "";
    const len=clamp(Math.round(e.typical),15,60), diff=dayDiff(e.last,date);
    if(diff<0||diff>len*2)return "";
    const offset=((diff%len)+len)%len;
    const periodLen=clamp(Number(prefs.periodLength)||5,2,10);
    if(offset>=0&&offset<periodLen&&date>e.last)return "predicted";
    // Broad, explicitly uncertain estimate around roughly two weeks before next expected period.
    const daysToNext=len-offset;
    if(prefs.fertility!=="off"&&daysToNext>=10&&daysToNext<=18&&date>e.last)return "fertile";
    return "";
  }
  function getPhase(){
    const e=estimateCycle(); if(!e.last)return "Cycle overview";
    const day=dayDiff(e.last,todayISO())+1;
    const len=Math.round(e.typical);
    if(day<=Math.max(1,Number(prefs.periodLength)||5))return "Menstrual phase (estimated)";
    if(day<len-16)return "Follicular phase (estimated)";
    if(day<=len-10)return "Around possible ovulation";
    return "Luteal phase (estimated)";
  }
  function showView(id){
    if(!$("#"+id))id="home";
    $$(".view").forEach(v=>v.classList.toggle("active",v.id===id));
    $$(".nav-item").forEach(b=>b.classList.toggle("active",b.dataset.view===id));
    if(id==="calendar")renderCalendar();
    if(id==="insights")renderInsights();
    if(id==="home")renderHome();
    if(id==="settings")renderSettings();
    if(id==="home")syncQuickCheckin();
    if(id==="log" && !$("#logDate").value)$("#logDate").value=selectedDate||todayISO();
    window.scrollTo({top:0,behavior:"smooth"});
    location.hash=id;
  }

  // Delegated navigation is registered before init(), independently of optional
  // dashboard widgets. This keeps every primary screen reachable.
  document.addEventListener("click", function(event) {
    const target = event.target && event.target.closest
      ? event.target.closest(".nav-item[data-view], [data-go]")
      : null;
    if (!target) return;
    const id = target.dataset.view || target.dataset.go;
    if (!id) return;
    event.preventDefault();
    if (id === "log") loadLogForm(selectedDate || todayISO());
    showView(id);
  });
  function renderHome(){
    const now=new Date(),hour=now.getHours();
    const hello=hour<12?"Good morning":hour<18?"Good afternoon":"Good evening";
    const firstName=String(prefs.profileName||"").trim().split(/\\s+/)[0];
    $("#todayLabel").textContent=now.toLocaleDateString(undefined,{weekday:"long",month:"long",day:"numeric"});
    $("#welcomeGreeting").textContent=firstName?hello+", "+firstName:hello;
    $("#welcomeMessage").textContent="A clear view of your cycle.";
    renderRing();
  }
  function renderCalendar(){
    const year=currentMonth.getFullYear(), month=currentMonth.getMonth();
    $("#monthTitle").textContent=currentMonth.toLocaleDateString(undefined,{month:"long",year:"numeric"});
    const first=new Date(year,month,1,12), offset=(first.getDay()+6)%7, days=new Date(year,month+1,0,12).getDate();
    const grid=$("#calendarGrid");grid.innerHTML="";
    for(let i=0;i<offset;i++){const blank=document.createElement("span");blank.className="day muted-day";grid.append(blank);}
    const logged=periodDaySet();
    for(let day=1;day<=days;day++){
      const d=dateISO(new Date(year,month,day,12)), b=document.createElement("button");
      b.type="button";b.className="day";b.textContent=day;b.setAttribute("aria-label",fmt(d,{weekday:"long",month:"long",day:"numeric"}));
      if(d===todayISO())b.classList.add("today");
      if(d===selectedDate)b.classList.add("selected");
      if(logged.has(d))b.classList.add("period");
      else {const type=predictedDayType(d);if(type)b.classList.add(type);}
      if(records[d]&&(records[d].symptoms?.length||records[d].notes||records[d].flow!=="none")){const dot=document.createElement("i");dot.className="dot";b.append(dot);}
      b.addEventListener("click",()=>{selectedDate=d;renderCalendar();renderSelectedDate();});
      grid.append(b);
    }
    renderSelectedDate();renderHistory();
  }
  function renderSelectedDate(){
    $("#selectedDateTitle").textContent=fmt(selectedDate,{weekday:"short",month:"short",day:"numeric"});
    const r=records[selectedDate];
    $("#logSelectedDay").textContent=r?"Edit entry":"Log this day";$("#deleteDay").hidden=!r;
    if(!r){$("#selectedDaySummary").textContent="No entry yet.";return;}
    const parts=[];if(r.flow&&r.flow!=="none")parts.push(`Bleeding: ${r.flow}`);if(r.symptoms?.length)parts.push(r.symptoms.join(", "));if(r.mood)parts.push(`Mood: ${r.mood}`);
    $("#selectedDaySummary").textContent=parts.join(" · ")||"Entry saved";
  }
  function renderHistory(){
    const box=$("#cycleHistory"), starts=periodStarts().slice().reverse().slice(0,6);
    if(!starts.length){box.innerHTML='<p class="muted">No period starts recorded yet. Log a day with light, medium or heavy flow to begin.</p>';return;}
    box.innerHTML=starts.map((d,i)=>{const next=periodStarts().filter(x=>x>d).sort()[0];const length=next?dayDiff(d,next):null;return `<div class="history-item"><div><strong>${escapeHTML(fmt(d,{month:"short",day:"numeric",year:"numeric"}))}</strong><small>Period start recorded</small></div><span class="history-chip">${length?`${length}-day cycle`:"Most recent"}</span></div>`;}).join("");
  }
  function loadLogForm(date){
    selectedDate=date||todayISO();$("#logDate").value=selectedDate;
    const r=records[selectedDate]||{flow:"none",symptoms:[],mood:"",pain:"",notes:""};
    $$('input[name="flow"]').forEach(x=>x.checked=x.value===(r.flow||"none"));
    $$("#symptomChoices input").forEach(x=>x.checked=(r.symptoms||[]).includes(x.value));
    $("#mood").value=r.mood||"";$("#sleep").value=r.sleep==null?"":r.sleep;$("#bbt").value=r.bbt==null?"":r.bbt;$("#meds").value=r.meds||"";$("#pain").value=r.pain==null?"":String(r.pain);$("#notes").value=r.notes||"";
  }
  function clearLogForm(){loadLogForm($("#logDate").value||todayISO());$$('input[name="flow"]').forEach(x=>x.checked=x.value==="none");$$("#symptomChoices input").forEach(x=>x.checked=false);$("#mood").value="";$("#pain").value="";$("#notes").value="";$("#sleep").value="";$("#bbt").value="";$("#meds").value="";}
  async function saveLog(e){
    e.preventDefault();const date=$("#logDate").value;if(!date||!validDateKey(date)||date>todayISO()){toast("Choose a valid date that is not in the future.");return;}
    const flow=$('input[name="flow"]:checked')?.value||"none";
    const symptoms=$$("#symptomChoices input:checked").map(x=>x.value);
    const mood=$("#mood").value,pain=$("#pain").value,notes=$("#notes").value.trim(),sleep=$("#sleep").value,bbt=$("#bbt").value,meds=$("#meds").value.trim();
    if(flow==="none"&&!symptoms.length&&!mood&&pain===""&&!notes&&!sleep&&!bbt&&!meds){delete records[date];tomb(date);}
    else records[date]={flow,symptoms,mood,pain:pain===""?null:Number(pain),sleep:sleep===""?null:Number(sleep),bbt:bbt===""?null:Number(bbt),meds,notes,updatedAt:new Date().toISOString()};
    try{const saved=await saveRecords();if(!saved)return;maybeSync();selectedDate=date;toast("Entry saved on this device.");renderHome();renderCalendar();renderInsights();syncQuickCheckin();showView("home");}
    catch(err){toast("Could not save. Your browser storage may be full.");}
  }
  function renderInsights(){
    const lengths=cycleLengths().map(x=>x.days),recent=lengths.slice(-6),avg=average(recent),starts=periodStarts();
    const hasRecords=Object.keys(records).length>0;
    $("#insightEmpty").hidden=hasRecords;
    $("#insightData").hidden=!hasRecords;
    if(!hasRecords)return;
    const durations=[];
    for(const s of starts){let n=0;for(let i=0;i<12;i++){const d=addDays(s,i);if(records[d]&&["light","medium","heavy"].includes(records[d].flow))n++;else if(i>0)break;}if(n)durations.push(n);}
    $("#avgCycle").textContent=avg==null?"—":Math.round(avg)+" d";
    $("#avgCycleNote").textContent=lengths.length>=2?lengths.length+" intervals recorded":"More period starts will improve this estimate";
    $("#avgPeriod").textContent=durations.length?Math.round(average(durations))+" d":"—";
    $("#avgPeriodNote").textContent=durations.length?durations.length+" recorded start(s)":"Keep logging bleeding days";
    $("#cycleRange").textContent=lengths.length?Math.min(...lengths)+"–"+Math.max(...lengths):"—";
    const sd=recent.length>=2?Math.sqrt(average(recent.map(x=>(x-average(recent))**2))):null;
    $("#variability").textContent=sd==null?"—":"±"+sd.toFixed(1)+" d";
    $("#variabilityNote").textContent=sd==null?"Need two intervals":sd<=3?"Lower variation in this sample":sd<=7?"Some variation in this sample":"Higher variation in this sample";
    const chart=$("#cycleChart");
    if(!lengths.length){chart.innerHTML='<p class="muted">Add another period start to compare cycle lengths.</p>';}
    else{const vals=lengths.slice(-6),max=Math.max(35,...vals);chart.innerHTML=vals.map((n,i)=>'<div class="bar-col"><span class="bar-value">'+n+'</span><div class="bar" role="img" aria-label="'+n+' days"></div><span class="bar-label">'+(i===vals.length-1?"Latest":"Cycle "+(i+1))+'</span></div>').join("");chart.querySelectorAll(".bar").forEach((bar,i)=>bar.setAttribute("data-height",String(Math.max(5,vals[i]/max*100))));}
    const symptomCounts={};for(const r of Object.values(records))for(const s of (r.symptoms||[]))symptomCounts[s]=(symptomCounts[s]||0)+1;
    const symptomSorted=Object.entries(symptomCounts).sort((a,b)=>b[1]-a[1]).slice(0,6);
    $("#symptomAnalysis").innerHTML=symptomSorted.length?symptomSorted.map(([s,n])=>'<div class="analysis-row"><strong>'+escapeHTML(s)+'</strong><span>'+n+' days</span></div>').join(""):'<p class="muted">No symptom patterns to show yet.</p>';
    const notes=[];
    if(lengths.length<3)notes.push(["Build your baseline","Keep recording period starts. Three or more cycles make comparisons more useful."]);
    if(lengths.length>=3&&sd>7)notes.push(["Your cycle lengths vary","Recent intervals differ. If this is a persistent change, consider discussing it with a clinician."]);
    if(lengths.length>=2&&lengths.some(n=>n<21||n>35))notes.push(["Some intervals are outside a common range","If this pattern is new or continues, consider speaking with a healthcare professional."]);
    if(!notes.length)notes.push(["Keep observing","Your records can help you notice personal patterns over time."]);
    $("#healthInsights").innerHTML=notes.map(([t,b])=>'<div class="health-note"><strong>'+escapeHTML(t)+'</strong><small>'+escapeHTML(b)+'</small></div>').join("");
    renderTrends();
    const e=estimateCycle();
    $("#fertilityPanel").hidden=prefs.fertility==="off";
    $("#fertilityText").textContent=e.last?("A broad calendar estimate places a possible fertile window around "+fmt(addDays(e.next,-18))+"–"+fmt(addDays(e.next,-10))+". Timing can vary and this estimate cannot prevent pregnancy or confirm ovulation."):"Add period start dates to see a broad calendar estimate.";
  }
  function renderSettings(){
    $("#profileName").value=typeof prefs.profileName==="string"?prefs.profileName:"";
    $("#settingCycle").value=String(prefs.cycleLength||28);
    $("#settingPeriod").value=String(prefs.periodLength||5);
    $("#remindTime").value=prefs.remind||"";
    document.body.classList.toggle("dark",prefs.theme==="dark");
    document.documentElement.dataset.palette="plum";
    document.documentElement.lang=prefs.language==="sw"?"sw":"en";
    document.documentElement.style.colorScheme=prefs.theme==="dark"?"dark":"light";
    $("#themeToggle").setAttribute("aria-label",prefs.theme==="dark"?"Switch to light theme":"Switch to dark theme");
    $("#pinSet").textContent=prefs.pinHash||prefs.encSalt?"Change passcode":"Set passcode";
    $("#notificationNote").textContent=window.LunaNative?"Reminders can arrive when the app is closed.":!("Notification" in window)?"Notifications are not supported in this browser.":Notification.permission==="granted"?"Notifications are allowed.":"Notifications are checked while the app is open.";
    $("#backupNote").textContent=prefs.lastBackup?"Last backup: "+fmt(prefs.lastBackup.slice(0,10))+".":"No backup created yet.";
    $$("[data-setting]").forEach(button=>{const key=button.dataset.setting;const active=(prefs[key]|| (key==="theme"?"light":"en"))===button.dataset.value;button.classList.toggle("selected",active);button.setAttribute("aria-pressed",String(active));});
  }
  function exportBackup(){
    try{
      const safePrefs={...prefs};
      // Security credentials are device-specific and must never be copied into an ordinary backup.
      delete safePrefs.encSalt;delete safePrefs.pinHash;delete safePrefs.pinSalt;delete safePrefs.lastSync;
      const data={app:"Flow Mate",formatVersion:2,exportedAt:new Date().toISOString(),preferences:safePrefs,records};
      let output;
      if(vault){
        const pass=prompt("Create a backup passphrase (12+ characters). You will need it to restore this encrypted backup.");
        if(pass===null)return;
        if(pass.length<12)return toast("Use a backup passphrase of at least 12 characters.");
        output=JSON.stringify({app:"Flow Mate",formatVersion:2,encryptedBackup:true,blob:await seal(pass,data)},null,2);
      }else{
        if(!confirm("This backup will contain readable health records. Anyone with the file may read them. Continue?"))return;
        output=JSON.stringify(data,null,2);
      }
      downloadBlob(output,"lunacycle-backup-"+todayISO()+".json","application/json");
      prefs.lastBackup=new Date().toISOString();savePrefs();renderSettings();toast(vault?"Encrypted backup prepared.":"Backup prepared. Keep the file private.");
    }catch(err){console.error("Backup export failed",err);toast("Could not create the backup. Please try again.");}
  }
  function downloadBlob(content,name,type){
    const blob=new Blob([content],{type}), url=URL.createObjectURL(blob), a=document.createElement("a");
    a.href=url;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
  }
  function exportPdf(){
    const from=$("#reportFrom").value||"0001-01-01",to=$("#reportTo").value||todayISO();
    if(!validDateKey(from)||!validDateKey(to)||from>to){toast("Choose a valid report date range.");return;}
    const days=Object.keys(records).filter(d=>d>=from&&d<=to).sort(), subset=days.map(d=>({date:d,...records[d]}));
    const starts=periodStarts().filter(d=>d>=from&&d<=to), cycles=cycleLengths().filter(x=>x.start>=from&&x.start<=to).map(x=>x.days), symptoms={};
    subset.forEach(r=>(r.symptoms||[]).forEach(s=>symptoms[s]=(symptoms[s]||0)+1));
    const rows=subset.map(r=>`<tr><td>${escapeHTML(fmt(r.date,{month:"short",day:"numeric",year:"numeric"}))}</td><td>${escapeHTML(r.flow||"none")}</td><td>${escapeHTML((r.symptoms||[]).join(", ")||"—")}</td><td>${escapeHTML(r.mood||"—")}</td><td>${r.pain==null?"—":r.pain}</td><td>${escapeHTML(r.notes||"")}</td></tr>`).join("");
    const sym=Object.entries(symptoms).sort((a,b)=>b[1]-a[1]).map(([s,n])=>`<li>${escapeHTML(s)} — ${n} day(s)</li>`).join("")||"<li>No symptoms recorded in this period.</li>";
    const painValues=subset.map(r=>Number(r.pain)).filter(n=>Number.isFinite(n)&&n>=0&&n<=4),avgPain=painValues.length? (painValues.reduce((a,b)=>a+b,0)/painValues.length).toFixed(1):null;
    const moodCounts={};subset.forEach(r=>{if(r.mood)moodCounts[r.mood]=(moodCounts[r.mood]||0)+1;});
    const topMood=Object.entries(moodCounts).sort((a,b)=>b[1]-a[1])[0];
    const target=$("#printReport");target.innerHTML=`<header class="report-brand"><img src="./icons/icon.svg" width="42" height="42" alt=""><div><h1>Flow Mate health report</h1><p>Private personal tracking summary</p></div></header><p><strong>Date range:</strong> ${escapeHTML(fmt(from))} – ${escapeHTML(fmt(to))}</p><p><strong>Entries:</strong> ${subset.length} · <strong>Recorded period starts:</strong> ${starts.length} · <strong>Days with pain ratings:</strong> ${painValues.length}</p><h2>Cycle observations</h2><p>${cycles.length?`Recorded cycle intervals beginning in this range: ${cycles.join(", ")} days. Average: ${Math.round(average(cycles))} days.`:"Not enough cycle intervals in this date range to summarize."}</p><p>${avgPain!==null?`Average recorded pain rating: ${avgPain}/4. `:"No pain ratings were recorded. "}${topMood?`Most frequently logged mood: ${escapeHTML(topMood[0])} (${topMood[1]} day(s)).`:"No mood entries were recorded."}</p><h2>Most logged symptoms</h2><ul>${sym}</ul><h2>Daily records</h2><table class="report-table"><thead><tr><th>Date</th><th>Flow</th><th>Symptoms</th><th>Mood</th><th>Pain</th><th>Notes</th></tr></thead><tbody>${rows||'<tr><td colspan="6">No entries in the selected date range.</td></tr>'}</tbody></table><p class="report-disclaimer">This report summarizes user-entered records. Estimates and summaries are not diagnoses, do not confirm ovulation, and must not be used as contraception. Keep this report private.</p>`;
    target.hidden=false;document.body.classList.add("printing-report");setTimeout(()=>{window.print();setTimeout(()=>{target.hidden=true;document.body.classList.remove("printing-report");},500);},100);
  }
  function importBackup(file){
    if(!file||file.size>5*1024*1024)return toast("Choose a backup file smaller than 5 MB.");
    const reader=new FileReader();
    reader.onload=async()=>{
      try{
        let data=JSON.parse(reader.result);
        if(data?.app==="Flow Mate"&&data.encryptedBackup===true&&data.blob){
          const pass=prompt("Enter the backup passphrase to decrypt this file.");if(pass===null)return;
          data=await unseal(pass,data.blob);
        }
        if(!data||data.app!=="Flow Mate"||!data.records||typeof data.records!=="object"||Array.isArray(data.records))throw Error("Invalid file");
        if(data.formatVersion!==1&&data.formatVersion!==2)throw Error("Unsupported backup version");
        if(!confirm("Importing replaces the current records and ordinary preferences on this device. Your current passcode and encryption settings will be preserved. Continue?"))return;
        const incoming=cleanRecords(data.records);
        const allowed={cycleLength:28,periodLength:5,theme:"light",language:"en",palette:"plum",fertility:"on",remind:"",aiShare:false,profileName:"",profilePhone:"",profileEmail:""};
        const rawPrefs=data.preferences&&typeof data.preferences==="object"&&!Array.isArray(data.preferences)?data.preferences:{};
        const importedPrefs={...allowed,...rawPrefs};
        importedPrefs.cycleLength=clamp(Number(importedPrefs.cycleLength)||28,21,35);
        importedPrefs.periodLength=clamp(Number(importedPrefs.periodLength)||5,2,10);
        importedPrefs.theme=importedPrefs.theme==="dark"?"dark":"light";
        importedPrefs.fertility=importedPrefs.fertility==="off"?"off":"on";
        importedPrefs.remind=/^(?:[01]\d|2[0-3]):[0-5]\d$/.test(importedPrefs.remind)?importedPrefs.remind:"";
        importedPrefs.aiShare=importedPrefs.aiShare===true;
        importedPrefs.profileName=typeof importedPrefs.profileName==="string"?importedPrefs.profileName.slice(0,60):"";
        importedPrefs.profilePhone=typeof importedPrefs.profilePhone==="string"?importedPrefs.profilePhone.slice(0,32):"";
        importedPrefs.profileEmail=typeof importedPrefs.profileEmail==="string"?importedPrefs.profileEmail.slice(0,120):"";
        // Never import device encryption credentials, cloud-sync state, tombstones or arbitrary keys.
        const mergedPrefs={...prefs};
        for(const k of Object.keys(allowed))if(k in importedPrefs)mergedPrefs[k]=importedPrefs[k];
        records=incoming;prefs=mergedPrefs;
        const saved=await saveRecords();if(!saved)throw Error("Save failed");
        savePrefs();renderSettings();renderHome();renderCalendar();renderInsights();syncQuickCheckin();toast("Backup imported successfully.");
      }catch(err){console.error("Backup import failed",err);toast(err.name==="OperationError"?"Wrong backup passphrase or damaged encrypted backup.":"That backup is invalid or could not be saved.");}
    };
    reader.onerror=()=>toast("Could not read that backup file.");reader.readAsText(file);
  }
  async function saveQuickCheckin(){
    const d=todayISO(), old=records[d]||{flow:"none",symptoms:[],mood:"",pain:null,sleep:null,bbt:null,meds:"",notes:""};
    const picked=$$("#quickSymptoms button.selected").map(b=>b.dataset.symptom), flow=$("#quickFlow").value, mood=$("#quickMood").value;
    const merged={...old,flow,symptoms:[...new Set([...(old.symptoms||[]).filter(s=>!["Cramps","Fatigue","Headache","Low mood","Bloating"].includes(s)),...picked])],mood:mood||old.mood||"",updatedAt:new Date().toISOString()};
    if(flow==="none"&&!merged.symptoms.length&&!merged.mood&&!merged.notes&&!merged.meds&&merged.pain==null&&merged.sleep==null&&merged.bbt==null){delete records[d];}else records[d]=merged;
    const ok=await saveRecords();if(!ok)return;maybeSync();renderAll();toast("Today's check-in saved.");
  }
  function syncQuickCheckin(){const r=records[todayISO()]||{};$("#quickFlow").value=r.flow||"none";$("#quickMood").value=r.mood||"";$("#quickSymptoms").querySelectorAll("button").forEach(b=>b.classList.toggle("selected",(r.symptoms||[]).includes(b.dataset.symptom)));}
  function openPrivacy(){$("#privacyDialog").showModal();}
  function renderRing(){
    const box=$("#homeRing");if(!box||locked)return;
    const today=todayISO(),e=estimateCycle(),len=clamp(Math.round(e.typical||prefs.cycleLength||28),15,60),periodLength=clamp(Number(prefs.periodLength)||5,2,10);
    let week='<div class="week-strip" aria-label="This week">';
    for(let i=-3;i<=3;i++){const d=addDays(today,i),date=new Date(d+"T12:00:00");week+='<button type="button" class="week-day'+(i===0?" current":"")+'" data-day="'+d+'" aria-label="'+fmt(d,{weekday:"long",month:"long",day:"numeric"})+'"><span>'+date.toLocaleDateString(undefined,{weekday:"narrow"})+'</span><strong>'+date.getDate()+'</strong></button>';}
    week+='</div>';
    if(!e.last){
      box.innerHTML=week+'<article class="first-cycle-card"><div class="first-cycle-mark" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3v18M3 12h18"/></svg></div><h2>When did your last period start?</h2><p>Start with the first day of your most recent period. You can add the rest as you go.</p><button type="button" class="primary" data-go="log">Add period start</button></article>';
      return;
    }
    const day=Math.max(1,dayDiff(e.last,today)+1),progress=clamp(day/len,0,1),phase=getPhase();
    let next=e.next,until=dayDiff(today,next);if(until<0)next=addDays(next,len);
    const circumference=314.16,offset=circumference*(1-progress);
    box.innerHTML=week+'<article class="cycle-summary"><div class="cycle-ring-wrap"><svg class="cycle-ring" viewBox="0 0 120 120" role="img" aria-label="Cycle day '+day+' of an estimated '+len+' day cycle"><circle class="ring-base" cx="60" cy="60" r="50"/><circle class="ring-value" id="cycleRingValue" cx="60" cy="60" r="50" transform="rotate(-90 60 60)" stroke-dasharray="'+circumference+'" stroke-dashoffset="'+offset+'"/></svg><div class="cycle-ring-label"><strong>'+day+'</strong><span>Cycle day</span></div></div><div class="cycle-copy"><span class="phase-label">'+escapeHTML(phase)+'</span><h2>Your cycle today</h2><p>Estimated next period: <strong>'+fmt(next,{month:"short",day:"numeric"})+'</strong></p><small>Based on your recorded dates and usual cycle length.</small></div></article><button type="button" class="primary log-today" data-go="log"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>Log today</button>';
  }
  window.renderRing=renderRing;
  function init(){
    observeLanguage();
    renderSettings();$("#logDate").value=todayISO();loadLogForm(todayISO());renderHome();window.renderRing();renderCalendar();renderInsights();syncQuickCheckin();applyLanguage();
    $("#reportFrom").value=addDays(todayISO(),-90);$("#reportTo").value=todayISO();
    $$("[data-symptom]").forEach(b=>b.addEventListener("click",()=>b.classList.toggle("selected")));
    $("#saveQuickCheckin").addEventListener("click",saveQuickCheckin);
    $("#themeToggle").addEventListener("click",()=>{prefs.theme=(prefs.theme||"light")==="dark"?"light":"dark";savePrefs();renderSettings();toast(prefs.theme==="dark"?"Plum night theme enabled.":"Plum light theme enabled.");});
    $("#cycleWheel").addEventListener("click",()=>{selectedDate=todayISO();currentMonth=parseDate(todayISO());showView("calendar");});
    $("#cycleWheel").addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();selectedDate=todayISO();currentMonth=parseDate(todayISO());showView("calendar");}});
    $("#enableNotifications").addEventListener("click",async()=>{if(window.LunaNative){LunaNative.requestNotificationPermissionFromApp();toast("Allow Flow Mate notifications in the Android prompt.");return;}if(!("Notification" in window)){toast("This browser does not support notifications.");return;}try{const result=await Notification.requestPermission();renderSettings();toast(result==="granted"?"Notifications enabled.":"Notification permission was not granted.");}catch{toast("Could not request notification permission.");}});
    $("#welcomeStart").addEventListener("click",()=>{const name=$("#welcomeName").value.trim().slice(0,60),email=$("#welcomeEmail").value.trim().slice(0,120);if(email&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)){toast("Check the email address or leave it blank.");return;}if(name)prefs.profileName=name;if(email)prefs.profileEmail=email;savePrefs();renderSettings();if($("#welcomeDontShow").checked)localStorage.setItem("lunacycle.welcome.dismissed.v1","yes");$("#welcomeDialog").close();});
    $("#saveProfile").addEventListener("click",()=>{const email=$("#profileEmail").value.trim();if(email&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)){toast("Check the email address or leave it blank.");return;}prefs.profileName=$("#profileName").value.trim().slice(0,60);prefs.profilePhone=$("#profilePhone").value.trim().slice(0,32);prefs.profileEmail=email.slice(0,120);savePrefs();toast("Profile saved on this device.");});
    if(!localStorage.getItem("lunacycle.welcome.dismissed.v1")){setTimeout(()=>{if(!$("#lock").hidden)return;try{$("#welcomeDialog").showModal();}catch{}},850);}
    const initDate=todayISO();if(records[initDate]){$("#quickFlow").value=records[initDate].flow||"none";}
    setTimeout(()=>$("#splash")?.classList.add("splash-dismissed"),650);
    $$("[data-quick]").forEach(b=>b.addEventListener("click",()=>{loadLogForm(todayISO());if(b.dataset.quick==="period"){$('input[name="flow"][value="medium"]').checked=true;}if(b.dataset.quick==="symptoms"){$("#symptomChoices").scrollIntoView({behavior:"smooth",block:"center"});}showView("log");}));
    $("#logForm").addEventListener("submit",saveLog);$("#clearForm").addEventListener("click",clearLogForm);
    $("#logDate").addEventListener("change",()=>{selectedDate=$("#logDate").value;const r=records[selectedDate];if(r)loadLogForm(selectedDate);});
    $("#prevMonth").addEventListener("click",()=>{currentMonth=new Date(currentMonth.getFullYear(),currentMonth.getMonth()-1,1,12);renderCalendar();});
    $("#nextMonth").addEventListener("click",()=>{currentMonth=new Date(currentMonth.getFullYear(),currentMonth.getMonth()+1,1,12);renderCalendar();});
    $("#logSelectedDay").addEventListener("click",()=>{loadLogForm(selectedDate);showView("log");});
    $("#saveSettings").addEventListener("click",()=>{prefs.cycleLength=Number($("#settingCycle").value);prefs.periodLength=Number($("#settingPeriod").value);prefs.theme=$("#settingTheme").value;prefs.palette=$("#settingPalette").value;prefs.language=$("#settingLanguage").value==="sw"?"sw":"en";prefs.fertility=$("#settingFertile").value;prefs.remind=$("#remindTime").value;if(window.LunaNative){LunaNative.setDailyReminder(prefs.remind);}else if(prefs.remind&&window.Notification&&Notification.permission==="default")Notification.requestPermission();savePrefs();renderHome();renderCalendar();renderInsights();renderSettings();applyLanguage();toast(prefs.language==="sw"?"Mipangilio imehifadhiwa.":"Preferences saved.");});
    $("#exportPdf").addEventListener("click",exportPdf);$("#exportJson").addEventListener("click",exportBackup);$("#settingsExport").addEventListener("click",exportBackup);
    $("#importFile").addEventListener("change",e=>{if(e.target.files?.[0])importBackup(e.target.files[0]);e.target.value="";});
    $("#deleteAll").addEventListener("click",()=>{if(confirm("Permanently delete all Flow Mate records and preferences stored in this browser? This does not delete any cloud-sync copy. Export a backup first if you may need it.")){vault=null;locked=false;records={};prefs={cycleLength:28,periodLength:5,theme:"light",language:"en"};saveRecords();savePrefs();renderSettings();renderHome();renderCalendar();renderInsights();toast("Local records deleted.");}});
    $("#privacyBtn").addEventListener("click",openPrivacy);$("#aboutPrivacy").addEventListener("click",openPrivacy);$("#closePrivacy").addEventListener("click",()=>$("#privacyDialog").close());$("#privacyOkay").addEventListener("click",()=>$("#privacyDialog").close());
    window.addEventListener("beforeinstallprompt",e=>{e.preventDefault();deferredInstall=e;$("#installBtn").hidden=false;});
    $("#installBtn").addEventListener("click",async()=>{if(!deferredInstall){toast(/iphone|ipad|ipod/i.test(navigator.userAgent)?"In Safari: tap Share, then Add to Home Screen.":"Open your browser menu and choose Install app or Add to Home screen. Use Chrome or Edge over HTTPS.");return;}deferredInstall.prompt();await deferredInstall.userChoice;deferredInstall=null;$("#installBtn").hidden=true;});
    navigator.storage?.persist?.();
    $("#askFab").textContent="◉";$("#askFab").addEventListener("click",openChat);$("#chatClose").addEventListener("click",()=>{$("#chat").hidden=true;});
    $("#chatSend").addEventListener("click",()=>ask());$("#chatIn").addEventListener("keydown",e=>{if(e.key==="Enter")ask();});
    $("#chips").addEventListener("click",e=>{const b=e.target.closest("button");if(b)ask(b.textContent);});
    $("#aiShare").checked=!!prefs.aiShare;$("#aiShare").addEventListener("change",e=>{prefs.aiShare=e.target.checked;savePrefs();});
    $("#lockBtn").addEventListener("click",unlock);$("#lockPin").addEventListener("keydown",e=>{if(e.key==="Enter")unlock();});$("#pinSet").addEventListener("click",setPin);
    let hiddenAt=0;document.addEventListener("visibilitychange",()=>{if(document.hidden)hiddenAt=Date.now();else{if((prefs.pinHash||prefs.encSalt)&&Date.now()-hiddenAt>60000)showLock();rem();}});
    
    /* ---- v1.5 additions ---- */
    let barTimer;function bar(msg,label,fn,ms){$("#actionMsg").textContent=msg;const b=$("#actionBtn");b.textContent=label;b.onclick=()=>{$("#actionBar").hidden=true;fn();};$("#actionBar").hidden=false;clearTimeout(barTimer);if(ms)barTimer=setTimeout(()=>{$("#actionBar").hidden=true;},ms);}
    try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist();}catch{}
    const offl=()=>{$("#offlinePill").hidden=navigator.onLine;};addEventListener("online",offl);addEventListener("offline",offl);offl();
    let deferredInstall=null;addEventListener("beforeinstallprompt",e=>{e.preventDefault();deferredInstall=e;if(!localStorage.getItem("lunacycle.install.dismissed"))setTimeout(()=>bar("Install Flow Mate for quick, offline access.","Install",async()=>{try{deferredInstall.prompt();await deferredInstall.userChoice;}catch{}deferredInstall=null;},12000),4000);});
    $("#palettePreview")||$("#settingPalette").addEventListener("change",e=>{document.documentElement.dataset.palette=e.target.value;});
    $("#sameYesterday").addEventListener("click",async()=>{if(locked)return;const t=todayISO(),y=addDays(t,-1),r=records[y];if(!r)return toast("No entry for yesterday to copy yet.");const c={};for(const k of ["flow","mood","symptoms"])if(r[k]!=null)c[k]=Array.isArray(r[k])?[...r[k]]:r[k];records[t]={...(records[t]||{}),...c};await saveRecords();renderAll();try{navigator.vibrate&&navigator.vibrate(15);}catch{}toast("Copied yesterday's check-in.");});
    $("#deleteDay").addEventListener("click",()=>{const d=selectedDate,snap=records[d]?JSON.parse(JSON.stringify(records[d])):null;setTimeout(()=>{if(snap&&!records[d])bar("Entry deleted.","Undo",async()=>{records[d]=snap;await saveRecords();renderAll();},7000);},80);},true);
    const LB="lunacycle.lastbackup",stamp=()=>localStorage.setItem(LB,String(Date.now()));["#exportJson","#settingsExport"].forEach(s=>{const el=$(s);if(el)el.addEventListener("click",stamp);});
    setTimeout(()=>{const lb=Number(localStorage.getItem(LB)||0),n=Object.keys(records).length;if(!locked&&n>=7&&Date.now()-lb>30*864e5&&!document.querySelector("dialog[open]"))bar(lb?"It's been a month since your last backup.":"You haven't backed up your data yet.","Back up",()=>{const b=$("#exportJson")||$("#settingsExport");if(b)b.click();},15000);},6000);

    /* ---- v1.6 home ring ---- */

    $("#homeRing").addEventListener("click",ev=>{const b=ev.target.closest("[data-day],[data-go]");if(!b)return;try{if(b.dataset.day)selectedDate=b.dataset.day;}catch{}const n=document.querySelector('.nav-item[data-view="'+(b.dataset.go||"log")+'"]');if(n)n.click();});
    window.renderRing();
    showLock();rem();setInterval(()=>{if(!document.hidden)rem();},60000);
    if(!matchMedia("(display-mode: standalone)").matches&&!navigator.standalone)$("#installBtn").hidden=false;
    $("#deleteDay").addEventListener("click",()=>{if(!records[selectedDate]||!confirm("Delete the entry for this day?"))return;delete records[selectedDate];tomb(selectedDate);saveRecords();maybeSync();renderAll();toast("Entry deleted.");});
    $("#syncNow").addEventListener("click",()=>syncNow(true));$("#syncOff").addEventListener("click",syncOff);
    window.addEventListener("online",()=>{toast("Back online.");maybeSync();});window.addEventListener("offline",()=>toast("You're offline. Entries still save on this device."));
    window.addEventListener("hashchange",()=>{const id=location.hash.slice(1),el=$("#"+id);if(el?.classList.contains("view")&&!el.classList.contains("active"))showView(id);});
    if("serviceWorker" in navigator && (location.protocol==="https:"||location.hostname==="localhost"))navigator.serviceWorker.register("./sw.js").then(reg=>{if(navigator.serviceWorker.controller){navigator.serviceWorker.addEventListener("controllerchange",()=>bar("A new version of Flow Mate is ready.","Reload",()=>location.reload(),0));}}).catch(()=>{});
    if(location.hash&&$("#"+location.hash.slice(1))?.classList.contains("view"))showView(location.hash.slice(1));
  }
  try {
    init();
  } catch (error) {
    console.error("Flow Mate initialisation failed:", error);
    const splash = document.getElementById("splash");
    if (splash) splash.classList.add("splash-dismissed");
    const notice = document.getElementById("startupNotice");
    if (notice) { notice.hidden = false; notice.textContent = "Flow Mate could not finish loading. Please close and reopen the app."; }
  }
})();