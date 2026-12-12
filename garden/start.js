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
function showWelcome(){
 playing=false;checkpoint=null;mainGame.hidden=true;welcome.hidden=false;
 const kid=profiles.find(k=>k.id===player);
 $('#selection').hidden=true;$('#hello').textContent=kid?'Hallo, '+kid.name+'!':'Willkommen!';
 const box=$('#playChoices');box.replaceChildren();
 const saved=readJson(saveKey)?.checkpoint;
 if(saved)ui(box,saved.step==='finished'?'Zum Spielende':'Spiel fortsetzen',()=>launch(true),'primary');
 ui(box,saved?'Neu anfangen':'Spiel beginnen',saved?restartGame:()=>launch(false),saved?'':'primary');
 ui(box,'Kind wechseln',pickProfile);
 if(kid)ui(box,'Profil löschen',()=>askFirst('Profil wirklich löschen?',kid.name+' und der zugehörige Spielstand werden auf diesem Gerät gelöscht.','Profil löschen',()=>{
  writeLocal(saveKey,null);writeLocal(saveKey+'.font',null);profiles=profiles.filter(k=>k.id!==player);player=null;storeProfiles();pickProfile()
 }));
 else if(saved)ui(box,'Spielstand löschen',()=>askFirst('Spielstand löschen?','Der Spielstand ohne Namen wird entfernt.','Spielstand löschen',()=>{writeLocal(saveKey,null);showWelcome()}));
 window.scrollTo(0,0)
}
function launch(resume){
 playing=true;welcome.hidden=true;mainGame.hidden=false;window.scrollTo(0,0);
 font=[0,1,2].includes(readJson(saveKey+'.font'))?readJson(saveKey+'.font'):0;
 applyFont();showScale();if(resume)begin();else reset();
 requestAnimationFrame(()=>{showScale();alignTalk()})
}
function applyFont(){document.documentElement.style.setProperty('--fs',['1.14rem','1.35rem','1.55rem'][font])}
function restartGame(){
 askFirst('Möchtest du wirklich von vorne anfangen?','Dein bisheriger Spielstand geht dabei verloren.','Neu anfangen',()=>launch(false));
 bodyPanel.querySelector('button').textContent=playing?'Weiterspielen':'Abbrechen'
}
function home(){
 if(!playing)return;
 saveGame();playing=false;checkpoint=null;
 if(persistent){location.reload();return}
 reset(true);showWelcome()
}
function goHome(){
 modal('Zur Startseite?',persistent?'Du kannst später an der letzten Aufgabe weiterspielen.':'Bleibe in diesem Fenster, damit dein Spielstand erhalten bleibt.');
 ui(bodyPanel,'Weiterspielen',()=>panel.close(),'cancel').focus();
 ui(bodyPanel,'Zur Startseite',()=>{panel.close();home()})
}
window.gartenBack=()=>{if(panel.open){panel.close();return true}if(settings.open){settings.open=false;return true}if(playing){goHome();return true}if(!$('#selection').hidden&&player){showWelcome();return true}return false};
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
$('#size').onclick=()=>{font=(font+1)%3;applyFont();writeLocal(saveKey+'.font',String(font));requestAnimationFrame(alignTalk)};
document.querySelectorAll('.infoBtn').forEach(btn=>btn.onclick=info);
$('.cover').style.backgroundImage='url("'+A.garden+'")';$('#king').src=A.hero;
const loaded=readJson(profileKey);
profiles=Array.isArray(loaded?.profiles)?loaded.profiles.filter(k=>typeof k?.name==='string'&&typeof k.id==='string'):[];
player=profiles.some(k=>k.id===loaded?.player)?loaded.player:loaded?.player==='guest'||readJson(guestKey)?.checkpoint?'guest':null;
try{localStorage.setItem('garten.writecheck','1');localStorage.removeItem('garten.writecheck')}catch{warnStorage()}
if(player)choose(player);else pickProfile();
