const welcome=$('#welcome'),mainGame=$('main'),panel=$('#panel'),bodyPanel=$('#panelBody');
const profileKey='garten.kinder.v1',guestKey='gartenprobe.spielstand.1',volatileStore=new Map();
let saveKey=guestKey,profiles=[],player='guest',playing=false,persistent=true;
function warnStorage(){persistent=false;$('#storageWarning').hidden=false}
function readLocal(k){
 if(volatileStore.has(k))return volatileStore.get(k);
 try{return localStorage.getItem(k)}catch{warnStorage();return null}
}
function writeLocal(k,v){
 try{if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v);volatileStore.delete(k)}
 catch{volatileStore.set(k,v);warnStorage()}
}
function readJson(k){try{return JSON.parse(readLocal(k))}catch{return null}}
function storeProfiles(){writeLocal(profileKey,JSON.stringify({profiles,player}))}
function choose(id){
 player=id;saveKey=id==='guest'?guestKey:'garten.stand.'+id;
 storeProfiles();showWelcome()
}
function ui(el,title,action,style=''){
 const b=document.createElement('button');b.type='button';b.textContent=title;b.className=style;b.onclick=action;el.append(b);return b
}
function modal(title,message){
 bodyPanel.replaceChildren();const h=document.createElement('h2');h.id='panelTitle';h.textContent=title;bodyPanel.append(h);
 if(message){const p=document.createElement('p');p.textContent=message;bodyPanel.append(p)}
 if(!panel.open)panel.showModal();panel.scrollTop=0
}
function askFirst(title,text,yes,fn){
 modal(title,text);
 ui(bodyPanel,'Abbrechen',()=>panel.close(),'cancel').focus();
 ui(bodyPanel,yes,()=>{panel.close();fn()},'destructive')
}
function info(){
 bodyPanel.replaceChildren($('#infoText').content.cloneNode(true));
 if(!panel.open)panel.showModal();
 panel.scrollTop=0;
 $('#adult').onclick=()=>{
  const a=11+Math.floor(Math.random()*9),b=3+Math.floor(Math.random()*6);
  modal('Für Erwachsene','Bitte löse die Aufgabe, um die weiteren Spiele zu öffnen.');
  const form=document.createElement('form'),label=document.createElement('label'),input=document.createElement('input');
  label.textContent='Wie viel ist '+a+' mal '+b+'?';input.inputMode='numeric';input.autocomplete='off';input.required=true;
  label.append(input);form.append(label);bodyPanel.append(form);
  const check=document.createElement('button');check.textContent='Weiter';check.className='primary';form.append(check);
  const note=document.createElement('p');note.role='status';form.append(note);
  form.onsubmit=e=>{
   e.preventDefault();if(Number(input.value)!==a*b){note.textContent='Bitte rechne noch einmal nach.';return}
   modal('Weitere Spiele','Die Links öffnen die Website oder Google Play.');
   for(const [text,href] of [['Weitere Lesespiele auf der Website','https://lesespiele.heike-amthor.de/'],['Alle Apps von Heike Amthor bei Google Play','https://play.google.com/store/apps/developer?id=Heike+Amthor']]){
    const link=document.createElement('a');link.textContent=text;link.href=href;link.rel='noopener noreferrer';link.target='_blank';bodyPanel.append(link)
   }
   ui(bodyPanel,'Zurück',info);ui(bodyPanel,'Schließen',()=>panel.close(),'cancel')
  };
  ui(bodyPanel,'Zurück',info);input.focus()
 };
 bodyPanel.querySelectorAll('a').forEach(l=>{l.target='_blank';l.rel='noopener noreferrer'});
 ui(bodyPanel,'Schließen',()=>panel.close(),'cancel');
}
function pickProfile(){
 $('#hello').textContent='Wer spielt mit?';$('#selection').hidden=false;$('#playChoices').replaceChildren();$('#nameError').textContent='';
 const names=$('#names');names.replaceChildren();
 for(const kid of profiles)ui(names,kid.name,()=>choose(kid.id),'primary')
}
// The prologue has its own navigation and never records a game action.
const prologue=$('#prologue'),proFilm=$('#proFilm');
const proLines=['Weißt du, was ich mich manchmal frage?','Wie wäre es wohl, selbst in einer Geschichte zu sein?','Oh! Was ist denn das?','Huch!','Ähm … kommst du mit?'];
let proPage=0,proScale=100;
const proChime=$('#proChime'),proSound=$('#proSound');
function fadeIntro(sound, duration, done) {
  if (sound.paused) return done();
  const start = performance.now();
  const volume = sound.volume;
  const timer = setInterval(() => {
    const left = Math.max(0, 1 - (performance.now() - start) / duration);
    sound.volume = volume * left * left;
    if (left === 0 || sound.paused) {
      clearInterval(timer);
      sound.pause();
      sound.volume = volume;
      done();
    }
  }, 20);
}
const welcomeSound=$('#welcomeSound');
let chimeBlocked=false,chimeOff=false,chimeAttempt=0;
function chimeLabel(text){
 proSound.textContent=welcomeSound.textContent=text;
}
function playIntroChime(){
 if(chimeOff || playing || !proChime.paused)return;
 const attempt=++chimeAttempt;
 chimeBlocked=false;
 chimeLabel('Ton aus');
 proChime.play().catch(error=>{
  if(attempt!==chimeAttempt)return;
  chimeBlocked=error.name==='NotAllowedError';
  chimeLabel('Ton an');
 });
}
function stopIntroChime(){
 chimeAttempt++;
 chimeBlocked=false;
 proChime.pause();
 chimeLabel('Ton an');
}
proSound.onclick=welcomeSound.onclick=()=>{
 chimeOff=!proChime.paused;
 if(chimeOff)stopIntroChime();
 else playIntroChime();
};
function openBook(){
 walker.stop();footsteps.stop();stopSnort();stopCaveEcho();

 playing=false;mainGame.hidden=true;welcome.hidden=true;prologue.hidden=false;
 font=[0,1,2].includes(readJson(saveKey+'.font'))?readJson(saveKey+'.font'):0;applyFont();
 bookPage(0);
}
function bookPage(n){
 if(n===0 || (n===1 && chimeBlocked))playIntroChime();
 proPage=n;prologue.dataset.page=String(n);
 $('#proLine').textContent=proLines[n];$('#proNext').textContent=n===4?'Na klar!':'Weiter';
 $('#proBook').hidden=n<2;
 if(n===0&&!motionReduced()){
  proFilm.currentTime=0;proFilm.play().catch(()=>{
   if(!prologue.hidden && proPage===0 && proFilm.paused)proFilm.controls=true
  })
 }else if(n>=2)proFilm.pause();
 else if(motionReduced())proFilm.pause();
 window.scrollTo(0,0)
}
function leaveBook(){
 welcomeSound.hidden=false;
 if(chimeBlocked)playIntroChime();
 proFilm.pause();prologue.hidden=true;
 welcome.hidden=false;
 if(player)showWelcome();else pickProfile();
 window.scrollTo(0,0)
}
function startFresh(){
 writeLocal(saveKey,null);
 launch(false);
 $('#story').textContent='Vor dem kleinen Würstchen stehen drei Kisten. Hinter jeder Kiste ist eine bunte Tür.';
}
function bookBack(){
 if(proPage)return bookPage(proPage-1);
 leaveBook()
}
$('#proBack').onclick=bookBack;
$('#proNext').onclick=()=>proPage<4?bookPage(proPage+1):leaveBook();
$('#proSkip').onclick=leaveBook;
$('#proFont').onclick=()=>{font=(font+1)%3;applyFont();writeLocal(saveKey+'.font',String(font))};
$('#proZoom').onclick=()=>{proScale=proScale===100?75:proScale===75?88:100;prologue.style.setProperty('--art',proScale+'%')};
document.addEventListener('keydown',e=>{if(!prologue.hidden&&e.key==='Escape'){e.preventDefault();bookBack()}});

function showWelcome(){
 playing=false;checkpoint=null;mainGame.hidden=true;welcome.hidden=false;
 const kid=profiles.find(k=>k.id===player);
 $('#selection').hidden=true;$('#hello').textContent=kid?'Hallo, '+kid.name+'!':'Willkommen!';
 const box=$('#playChoices');box.replaceChildren();
 const saved=readJson(saveKey)?.checkpoint;
 if(saved)ui(box,saved.step==='finished'?'Zum Spielende':'Spiel fortsetzen',()=>launch(true),'primary');
 ui(box,saved?'Neu anfangen':'Spiel beginnen',saved?restartGame:startFresh,saved?'':'primary');
 ui(box,'Kind wechseln',pickProfile);
 if(kid)ui(box,'Profil löschen',()=>askFirst('Profil wirklich löschen?',kid.name+' und der zugehörige Spielstand werden auf diesem Gerät gelöscht.','Profil löschen',()=>{
  writeLocal(saveKey,null);writeLocal(saveKey+'.font',null);profiles=profiles.filter(k=>k.id!==player);player=null;storeProfiles();pickProfile()
 }));
 else if(saved)ui(box,'Spielstand löschen',()=>askFirst('Spielstand löschen?','Der Spielstand ohne Namen wird entfernt.','Spielstand löschen',()=>{writeLocal(saveKey,null);showWelcome()}));
 window.scrollTo(0,0)
}
function launch(resume,rewindPacket=null){
 welcomeSound.hidden=true;
 fadeIntro(proChime,1100,stopIntroChime);
 stopSnort();
 startRewindJournal(resume,rewindPacket);
 playing=true;welcome.hidden=true;mainGame.hidden=false;window.scrollTo(0,0);
 font=[0,1,2].includes(readJson(saveKey+'.font'))?readJson(saveKey+'.font'):0;
 applyFont();showScale();reserveGame();if(resume)begin(rewindPacket?JSON.parse(JSON.stringify(rewindPacket.base)):readJson(saveKey));else reset();
 requestAnimationFrame(()=>{showScale();alignTalk()})
}
function applyFont(){document.documentElement.style.setProperty('--fs',['1.14rem','1.35rem','1.55rem'][font])}
function restartGame(){
 askFirst('Möchtest du wirklich von vorne anfangen?','Dein bisheriger Spielstand geht dabei verloren.','Neu anfangen',startFresh);
 bodyPanel.querySelector('button').textContent=playing?'Weiterspielen':'Abbrechen'
}
function home(){
 if(!playing)return;
 saveGame();playing=false;checkpoint=null;
 if(persistent){
  try{sessionStorage.setItem('garten.returnHome','1')}catch{}
  location.reload();return
 }
 reset(true);showWelcome()
}
function goHome(){
 stopSnort();
 modal('Zur Startseite?',persistent?'Du kannst später an der letzten Aufgabe weiterspielen.':'Bleibe in diesem Fenster, damit dein Spielstand erhalten bleibt.');
 ui(bodyPanel,'Weiterspielen',()=>panel.close(),'cancel').focus();
 ui(bodyPanel,'Zur Startseite',()=>{panel.close();home()})
}
window.gartenBack=()=>{if(!prologue.hidden){bookBack();return true}if(panel.open){panel.close();return true}if(settings.open){settings.open=false;return true}if(playing){if(!$('#readBack').disabled)readPrevious();else if(!rewindRunning)goHome();return true}if(!$('#selection').hidden&&player){showWelcome();return true}return false};
$('#newName').onsubmit=e=>{
 e.preventDefault();const name=$('#nickname').value.trim().normalize('NFC').replace(/\s+/g,' ');
 if(!name||name.length>20){$('#nameError').textContent='Bitte gib einen kurzen Spitznamen ein.';return}
 if(profiles.some(k=>k.name.toLocaleLowerCase('de')===name.toLocaleLowerCase('de'))){$('#nameError').textContent='Diesen Namen gibt es schon. Tippe ihn oben an.';return}
 const id=Array.from(crypto.getRandomValues(new Uint32Array(4)),x=>x.toString(16)).join('-');
 profiles.push({id,name});$('#nickname').value='';choose(id)
};
$('#guest').onclick=()=>choose('guest');
$('#goHome').onclick=goHome;
$('#restart').onclick=restartGame;
$('#size').onclick=()=>{font=(font+1)%3;applyFont();writeLocal(saveKey+'.font',String(font));reserveGame();requestAnimationFrame(alignTalk)};
document.querySelectorAll('.infoBtn').forEach(btn=>btn.onclick=info);
// Beide Ansichten verwenden dieselben Ebenen und Koordinaten.
for(const garden of [$('#proGarden'),$('#welcomeGarden')]){
  for(const name of ['garden','wall',...C]){
   const image=new Image(),r=pos[name]||{x:0,y:0,width:1672,height:941};
   image.src=A[name];image.alt='';
   image.style.cssText='left:'+r.x/16.72+'%;top:'+r.y/9.41+'%;width:'+r.width/16.72+'%;height:'+r.height/9.41+'%';
   garden.insertBefore(image,garden.querySelector("#king"))
  }
}
for(const left of [20,42,64]){
 const chest=new Image();chest.src=A.closed;chest.alt='';
 chest.style.cssText='left:'+left+'%;width:18%;bottom:1%';
 $('#welcomeGarden').append(chest)
}
$('#proHero').src=$('#king').src=A.hero;
const loaded=readJson(profileKey);
profiles=Array.isArray(loaded?.profiles)?loaded.profiles.filter(k=>typeof k?.name==='string'&&typeof k.id==='string'):[];
player=profiles.some(k=>k.id===loaded?.player)?loaded.player:loaded?.player==='guest'||readJson(guestKey)?.checkpoint?'guest':null;
try{localStorage.setItem('garten.writecheck','1');localStorage.removeItem('garten.writecheck')}catch{warnStorage()}
if(player)choose(player);else pickProfile();

// Deterministic replay: rebuild the previous interactive page from its actual actions.
// The ordinary saved checkpoint remains unchanged until replay has reached and verified the target.
const rewindKey='garten.rewind.request.v1';
let priorRewind=null,rewindJournal=[],rewindBase=null,rewindSeed=1,rewindResume=false;
let rewindOverlay=null,rewindAvailable=false;
try{sessionStorage.setItem(rewindKey+'.check','1');sessionStorage.removeItem(rewindKey+'.check');rewindAvailable=true}catch{}
function rewindButtons(){
 return Array.from(document.querySelectorAll('#scene button,#actions button')).filter(b=>
  !b.disabled&&!b.closest('[hidden],[inert]')&&b.getClientRects().length&&getComputedStyle(b).visibility!=='hidden'&&!b.matches('[data-restart],[data-echo-replay]'));
}
function rewindLabel(b){
 return [b.id||'',b.getAttribute('aria-label')||'',b.textContent.trim(),b.dataset.chest??'',b.dataset.door??'',b.dataset.path??'',b.className].join('|')
}
function rewindSnapshot(){
 const buttons=rewindButtons();
 const bubble=root.querySelector(':scope > .dialogue-balloon:not(.measure)');
 const feedback=$('#feedback');
 return {key:JSON.stringify([phase,$('#story').textContent,bubble?.dataset.speaker||'',bubble?.textContent||$('#bubble').textContent,feedback.hidden?'':feedback.textContent,buttons.map(rewindLabel)]),buttons}
}
function updateRewindButton(){
 $('#readBack').disabled=rewindRunning||(!rewindJournal.length&&!priorRewind)
}
// Only reversible operations in the current scene keep a live handler.
// No DOM references in saved profiles. Rebuilds invalidate all old handlers.
let liveSteps=new WeakMap();
function cacheStep(entry,button){
 if(!button.captureBack)return;
 const restore=button.captureBack();
 if(restore)liveSteps.set(entry,{restore,seed:gameRandomState});
}
function quickBack(entry){
 const undo=liveSteps.get(entry);
 if(!undo)return false;
 try{
  stopCaveEcho();
  gameRandomState=undo.seed;
  undo.restore();
  if(rewindSnapshot().key!==entry.key)return false;
  rewindJournal.pop();
  liveSteps.delete(entry);
  updateRewindButton();
  if(checkpoint)saveGame();else writeLocal(saveKey,null);
  return true;
 }catch{return false}
}
function rememberRewindEntry(snapshot,button){
 if(rewindRunning||!playing||!snapshot)return;
 const i=snapshot.buttons.indexOf(button);
 if(i<0)return;
 const entry={key:snapshot.key,index:i,label:rewindLabel(button)};
 const field=$('#actions input[type=text]');
 if(field)entry.answer=field.value;
 cacheStep(entry,button);
 rewindJournal.push(entry);
 updateRewindButton()
}
function rememberKnock(long,snapshot){
 if(!snapshot)return;
 const button=snapshot.buttons.find(b=>b.textContent.trim()===(long?'Lang':'Kurz'));
 if(button)rememberRewindEntry(snapshot,button)
}
document.addEventListener('click',e=>{
 if(rewindRunning){if(e.isTrusted){e.preventDefault();e.stopImmediatePropagation()}return}
 if(!playing||!e.isTrusted)return;
 const button=e.target.closest('button');
 if(!button||!button.closest('#scene,#actions')||button.matches('.drum,[data-restart],[data-replay]')||button.onclick===restartGame)return;
 rememberRewindEntry(rewindSnapshot(),button)
},true);
document.addEventListener('keydown',e=>{if(rewindRunning&&e.isTrusted){e.preventDefault();e.stopImmediatePropagation()}},true);
function startRewindJournal(resume,packet){
 liveSteps=new WeakMap();
 if(packet){
  priorRewind=packet.prior||null;rewindBase=packet.base;rewindSeed=packet.seed;rewindResume=packet.resume;
  rewindJournal=[];gameRandomState=rewindSeed;return
 }
 rewindBase=resume?readJson(saveKey):null;
 priorRewind=rewindBase?.previousStep||null;
 if(rewindBase)delete rewindBase.previousStep;
 rewindResume=!!resume;rewindSeed=crypto.getRandomValues(new Uint32Array(1))[0]||1;
 gameRandomState=rewindSeed;rewindJournal=[];updateRewindButton()
}
function showRewindOverlay(message){
 if(!rewindOverlay){
  rewindOverlay=document.createElement('div');
  rewindOverlay.style.cssText='position:fixed;inset:0;z-index:10000;background:#f1f0e5;display:grid;place-content:center;text-align:center;padding:24px;color:#26382d;font:inherit';
  rewindOverlay.setAttribute('role','status');
  document.body.append(rewindOverlay)
 }
 rewindOverlay.textContent=message
}
// Preserve the boundary between two sessions, including legacy saves without a journal.
function previousStep(){
 if(!rewindJournal.length)return priorRewind;
 return {directTasks:true,player,base:rewindBase,seed:rewindSeed,resume:rewindResume,prior:priorRewind,
   target:rewindJournal.at(-1),entries:rewindJournal.slice(0,-1)}
}
function readPrevious(){
 stopSnort();
 if(rewindRunning||(!rewindJournal.length&&!priorRewind))return;
 if(rewindJournal.length&&quickBack(rewindJournal.at(-1)))return;
 const request=previousStep();
 saveGame();
 stopCaveEcho();
 rewindRunning=true;
 updateRewindButton();
 // A separate tree preserves the visible scene without duplicating live controls.
 try{
  rewindOverlay=document.createElement('div');
  rewindOverlay.inert=true;
  rewindOverlay.style.cssText='position:fixed;inset:0;overflow:hidden;background:#f1f0e5;z-index:10000';
  const shadow=rewindOverlay.attachShadow({mode:'closed'});
  const copy=mainGame.cloneNode(true);
  shadow.append(...Array.from(document.querySelectorAll('head style'),style=>style.cloneNode(true)),copy);
  document.body.append(rewindOverlay);
  const originals=mainGame.querySelectorAll('canvas');
  copy.querySelectorAll('canvas').forEach((canvas,i)=>{
    if(canvas.width&&canvas.height)canvas.getContext('2d').drawImage(originals[i],0,0)
  });
  copy.querySelector('.copy').scrollTop=mainGame.querySelector('.copy').scrollTop;
  rewindOverlay.scrollTop=window.scrollY
 }catch{
  rewindOverlay?.remove();rewindOverlay=null;
  showRewindOverlay('Eine Seite zurück …')
 }
 replayRewind(request,true)
}
const rewindDelay=ms=>new Promise(resolve=>setTimeout(resolve,ms));
// Older journals recorded a separate Weiter before the task. Skip only
// those prompts, and only after their corresponding task has appeared.
function oldPrompt(entry,current){
 const [step,story,,thought]=JSON.parse(entry.key);
 const [now,text,,bubble]=JSON.parse(current.key);
 if(entry.label.split('|')[2]!=='Weiter'||!current.buttons.length)return false;
 if(step==='key')return now==='door';
 if(step!==now)return false;
 if(['intro','door','fork'].includes(step))return true;
 if(thought==='Da hängen ja Zettel an den Türen!')return !!document.querySelector('.doorChoices');
 if(story==='Unter einem der drei Blätter glitzert etwas.')return text.startsWith(story);
 if(story.startsWith('Der Schmetterling hebt das Blatt')||thought==='Da glitzert doch etwas!')return !!document.querySelector('.collectSeed');
 return !!story && story===text && thought===bubble && !current.buttons.some(b=>b.textContent==='Weiter')
}
async function waitForRewindPage(entry,legacy=false){
 // Older saves can still contain the former names in dialogue and button labels.
 const rename=text=>text.replace(/Tüdelino|Flämmchen/g,'Wollke').replace(/Flitzi/g,'Häkelgeist').replace(/Ist hier unten jemand\?/g,'Ist da jemand?');
 const key=rename(entry.key),label=rename(entry.label);
 const end=performance.now()+8000;
 while(performance.now()<end){
  const current=rewindSnapshot();
  if(legacy){
   if(oldPrompt(entry,current))return null;
   const [step,,,,,labels]=JSON.parse(key);
   const normalize=v=>v.replace('next||Weiter|','next||Durch die Tür gehen|');
   const changed=['intro','door','opened','fork'].includes(step) ||
     (step==='destination' && (labels.some(v=>!v.includes('||Weiter|'))||document.querySelector('.collectSeed')));
   if(changed && step===phase && labels.length===current.buttons.length &&
      labels.every((v,i)=>normalize(v)===rewindLabel(current.buttons[i]))){
     entry.key=current.key;
     entry.label=rewindLabel(current.buttons[entry.index]);
     return current.buttons[entry.index];
   }
  }
  // A previous save may predate the optional detour after finding the seed.
  if(key!==current.key&&key.includes('Damit kann ich dem Wesen in der Höhle helfen!')){
   const old=JSON.parse(key),now=JSON.parse(current.key);
   const options=now[5].filter(v=>!v.includes('|Ich gehe in den Rankengarten.|'));
   const index=now[5].indexOf(label);
   if(index>=0&&JSON.stringify([...now.slice(0,5),options])===JSON.stringify(old)){
    entry.index=index;entry.key=current.key;
    return current.buttons[index]
   }
  }
  const button=current.buttons[entry.index];
  if(button && current.key===key && rewindLabel(button)===label){
   const field=$('#actions input[type=text]');
   if(field && typeof entry.answer==='string')field.value=entry.answer;
   return button
  }
  await rewindDelay(4)
 }
 throw Error('Die frühere Seite stimmt nicht mit dem aufgezeichneten Zustand überein.')
}
async function replayRewind(packet,inPlace=false){
 rewindRunning=true;
 if(!inPlace)showRewindOverlay('Eine Seite zurück …');
 try{
  if(packet.player!==player)throw Error('Das Spielprofil hat sich geändert.');
  if(!Array.isArray(packet.entries)||!packet.target)throw Error('Ungültiger Rücksprung.');
  launch(packet.resume,packet);
  const restored=[];
  for(const entry of packet.entries){
   const button=await waitForRewindPage(entry,!packet.directTasks);
   if(!button)continue;
   cacheStep(entry,button);
   restored.push(entry);
   button.click();await Promise.resolve()
  }
  await waitForRewindPage(packet.target,!packet.directTasks);
  rewindJournal=restored;
  rewindRunning=false;rewindOverlay?.remove();rewindOverlay=null;
  if(echoPage)playCaveEcho();
  updateRewindButton();if(checkpoint)saveGame();else writeLocal(saveKey,null);showScale();reserveGame();alignTalk()
 }catch(error){
  rewindOverlay?.remove();rewindOverlay=null;
  if(inPlace&&rewindAvailable){
   try{
    sessionStorage.setItem(rewindKey,JSON.stringify(packet));
    location.reload();return
   }catch{}
  }
  console.warn('Rücknavigation:',error);
  // No replay checkpoint has been persisted. A normal reload restores the saved task.
  playing=false;rewindRunning=false;rewindJournal=[];updateRewindButton();
  showRewindOverlay('Die vorige Seite konnte nicht vollständig wiederhergestellt werden. Dein zuletzt gespeicherter Spielstand bleibt erhalten.');
  ui(rewindOverlay,'Zum gespeicherten Spielstand',()=>location.reload(),'primary')
 }
}
$('#readBack').onclick=readPrevious;
// Leave system edge gestures, scrolling, zooming and the drum pad alone.
let swipeStart=null;
mainGame.addEventListener('touchstart',e=>{
 const t=e.touches[0];
 swipeStart=e.touches.length===1&&t.clientX>24&&!e.target.closest('header,input,.drum,dialog')?
  {x:t.clientX,y:t.clientY,time:e.timeStamp}:null
},{passive:true});
mainGame.addEventListener('touchcancel',()=>{swipeStart=null});
mainGame.addEventListener('touchend',e=>{
 const start=swipeStart;swipeStart=null;
 if(!start||e.touches.length||e.timeStamp-start.time>900||panel.open||settings.open||$('#readBack').disabled)return;
 const t=e.changedTouches[0],dx=t.clientX-start.x,dy=t.clientY-start.y;
 if(dx>=Math.max(65,innerWidth*.13)&&dx>2.5*Math.abs(dy)){
   if(e.cancelable)e.preventDefault();
   readPrevious()
 }
},{passive:false});
function startPendingRewind(){
 if(!rewindAvailable)return;
 let packet;
 try{const raw=sessionStorage.getItem(rewindKey);if(!raw)return;sessionStorage.removeItem(rewindKey);packet=JSON.parse(raw)}catch{return}
 replayRewind(packet);return true
}
const measurementLines=["So, wie du meinen Schal zerfleddert hast, kannst du mich jetzt auch Fledderlotte nennen!", "Wenn meine Wolle zu nah ans Feuer kommt, brennt sie an den Spitzen ein bisschen an.", "Nein, der ist mir zu schwer! Denk dir was anderes aus!", "Suche das Wort „Blume“ und das passende Bild.", "Aber wer hat dann vorher gerufen?", "Ach, ich habe das Wasser vergessen!", "Andere Geister kommen aus einer Flasche.", "Da hängen ja Zettel an den Türen!", "Danke, jetzt kann ich wieder fliegen!", "Dann kann ich endlich wieder suchen!", "Dann muss ich noch mal ins Gartenhäuschen.", "Dann versuch doch mal das Gegenteil!", "Daraus wächst eine Leuchtblume.", "Das macht der schon den ganzen Tag.", "Den Leuchtsamen habe ich doch schon auf der Blumenwiese gefunden!", "Deshalb habe ich doch um Hilfe gerufen!", "Die Schlinge ist eine Schlaufe aus Wolle. Schau links vom gelben Stein.", "Die wird noch mal wichtig sein!", "Du bist ein DRACHE und brauchst Licht?!", "Wie kann ich dir helfen?", "Du trennst mir ja den ganzen Schal auf!", "Eine Ranke ist ein Teil einer Pflanze, der sich um etwas windet.", "Häkelgeist, hast du ein Feuerzeug?", "Geht das auch ohne Leuchtsamen?", "Hast du vielleicht ein bisschen Licht dabei?", "Hast du vorhin am Brunnen um Hilfe gerufen?", "Heute hatte ich wohl Glück, dass du vorbeigekommen bist.", "Huch, die Blumen kitzeln in der Nase!", "Ich bin der Häkelgeist.", "Ich will doch meine Wolle nicht versengen!", "Ich bin hier, um dir zu helfen.", "Ich dachte, am anderen Ende hängt ein Schatz.", "Ich glaube, ich hätte heute Morgen auf das zweite Brötchen verzichten sollen.", "Ich hab nicht mal eine Hosentasche.", "Ich habe doch nur einen Samen eingepflanzt!", "Ich habe erst gerufen, als du über den Faden gestolpert bist.", "Ich hole den Leuchtsamen aus dem Garten!", "Ich komme aus einer Häkelnadel.", "Ich könnte ein Feuer anzünden.", "Ich schaue mal im Gartenhäuschen nach.", "Ich wollte eine Abkürzung nehmen.", "Je mehr ich ziehe, desto fester sitzen die Dinger!", "Kann ich dir irgendwie helfen?", "Kannst du meinen Schal befreien?", "Könntest du mich vielleicht befreien?", "Meine Oma nennt mich auch immer „Schatz“!", "Mein erster Tipp: Merk dir die Farbe, die auf deinem Schlüsselanhänger steht.", "Und ich habe mein Feuer verloren.", "Ich will meinen Schlafanzug nicht nass machen.", "Und seitdem suchst du es im Dunkeln?", "Und wer hilft hier eigentlich wem?", "Und wie du siehst, bin ich aus Wolle gemacht!", "Vergleiche die Farbe auf deinem Anhänger mit den Hinweisen auf den Zetteln.", "Vielleicht sollte ich mal antworten.", "Von hier sehen alle Türen gleich aus.", "Wo hast du es denn zuletzt gesehen?", "Zum Glück ist der Weg schon frei!"];
let measuredFor='';
function reserveGame(){
 if(mainGame.hidden)return;
 const game=mainGame.querySelector('.game'),copy=game.querySelector('.copy');
 const sw=root.getBoundingClientRect().width,cw=copy.getBoundingClientRect().width;
 const key=[sw,cw,innerWidth,innerHeight,font,customWidth].join('/');
 if(!sw||!cw||key===measuredFor)return;
 measuredFor=key;
 const tray=document.createElement('div');
 tray.className='game measuring';
 tray.style.cssText='position:fixed;left:-20000px;top:0;visibility:hidden;pointer-events:none;display:block;width:'+cw+'px;contain:layout style;z-index:-1';
 tray.inert=true;tray.append($('#layoutCases').content.cloneNode(true));
 const sample=document.createElement('div');sample.className='scene chatting';
 sample.style.cssText='width:'+sw+'px;overflow:visible';
 for(const text of measurementLines){
  const line=document.createElement('div');line.className='dialogue-balloon talk';
  line.dataset.speaker='hero';line.textContent=text;sample.append(line)
 }
 tray.append(sample);document.body.append(tray);
 const tallest=Math.max(...Array.from(tray.querySelectorAll('.copy'),el=>el.offsetHeight));
 const speech=Math.max(...Array.from(sample.children,el=>el.offsetHeight));
 tray.remove();
 const top=Math.max(16,Math.ceil(speech+28-root.offsetHeight*.18));
 const reserve=top+root.offsetHeight+tallest+Math.ceil(parseFloat(getComputedStyle(copy).marginTop)||0)+2;
 game.style.setProperty('--reading-top',top+'px');
 game.style.setProperty('--reading-total',reserve+'px');
 game.dataset.measured='true';
 alignTalk()
}
window.addEventListener('resize',reserveGame);
document.fonts.ready.then(()=>{measuredFor='';reserveGame()});
new ResizeObserver(reserveGame).observe(root);
let returningHome=false;
try{
 returningHome=sessionStorage.getItem('garten.returnHome')==='1';
 sessionStorage.removeItem('garten.returnHome')
}catch{}
if(!startPendingRewind()&&!returningHome)openBook();
