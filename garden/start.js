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
 endReading();
 playing=true;welcome.hidden=true;mainGame.hidden=false;window.scrollTo(0,0);
 font=[0,1,2].includes(readJson(saveKey+'.font'))?readJson(saveKey+'.font'):0;
 applyFont();showScale();reserveGame();if(resume)begin();else reset();
 requestAnimationFrame(()=>{showScale();alignTalk()})
}
function applyFont(){document.documentElement.style.setProperty('--fs',['1.14rem','1.35rem','1.55rem'][font])}
function restartGame(){
 askFirst('Möchtest du wirklich von vorne anfangen?','Dein bisheriger Spielstand geht dabei verloren.','Neu anfangen',()=>launch(false));
 bodyPanel.querySelector('button').textContent=playing?'Weiterspielen':'Abbrechen'
}
function home(){
 if(!playing)return;
 endReading();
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
$('#size').onclick=()=>{font=(font+1)%3;applyFont();writeLocal(saveKey+'.font',String(font));reserveGame();requestAnimationFrame(alignTalk)};
document.querySelectorAll('.infoBtn').forEach(btn=>btn.onclick=info);
$('.cover').style.backgroundImage='url("'+A.garden+'")';$('#king').src=A.hero;
const loaded=readJson(profileKey);
profiles=Array.isArray(loaded?.profiles)?loaded.profiles.filter(k=>typeof k?.name==='string'&&typeof k.id==='string'):[];
player=profiles.some(k=>k.id===loaded?.player)?loaded.player:loaded?.player==='guest'||readJson(guestKey)?.checkpoint?'guest':null;
try{localStorage.setItem('garten.writecheck','1');localStorage.removeItem('garten.writecheck')}catch{warnStorage()}
if(player)choose(player);else pickProfile();

// Page-by-page reading directly on the game screen; live game state is not rewound.
let readHistory=null,readIndex=0,readView=null,readInert=false;
function endReading(){
 if(!readView)return;
 readView.remove();readView=null;readHistory=null;
 mainGame.classList.remove('readingPast');root.inert=readInert;
 const copy=mainGame.querySelector('.copy');
 for(const el of copy.children)el.inert=false;
 $('#readBack').disabled=pages.length<2;
}
function renderReadPage(){
 const p=readHistory[readIndex];
 readView.replaceChildren();
 if(p.n){const story=document.createElement('p');story.className='story';story.textContent=p.n;readView.append(story)}
 if(p.q){const bubble=document.createElement('p');bubble.className='pastBubble';bubble.dataset.speaker=p.w;bubble.textContent=p.q;readView.append(bubble)}
 const next=ui(readView,'Weiter',()=>{
   if(++readIndex>=readHistory.length-1){endReading();return}
   renderReadPage()
 },'action');
 $('#readBack').disabled=readIndex===0;
 next.focus({preventScroll:true});
}
function readPrevious(){
 if(!readView){
  if(pages.length<2)return;
  readHistory=pages.map(p=>{
    const current=t=>typeof t==='string'?t.replace(/Tüdelino|Flämmchen/g,'Wollke').replace(/Ich bin Flitzi, der Geist aus der Häkelnadel/g,'Ich bin der Häkelgeist').replace(/Ob Flitzi/g,'Ob der Häkelgeist').replace(/ruft Flitzi/g,'ruft den Häkelgeist').replace(/Flitzi/g,'Häkelgeist'):t;
    return {...p,n:current(p.n),q:current(p.q)}
  });readIndex=readHistory.length-1;
  readInert=root.inert;root.inert=true;
  const copy=mainGame.querySelector('.copy');
  for(const el of copy.children)el.inert=true;
  readView=document.createElement('div');readView.className='inlineRead';readView.setAttribute('aria-live','polite');copy.append(readView);
  mainGame.classList.add('readingPast');
 }
 if(readIndex>0){readIndex--;renderReadPage()}
}
const readStyle=document.createElement('style');
readStyle.textContent=`
 main.readingPast .copy > :not(.inlineRead){display:none!important}
 main.readingPast #scene > .dialogue-balloon:not(.measure){visibility:hidden!important}
 .inlineRead .pastBubble{font-size:var(--fs,1.14rem);line-height:1.4;margin:8px 0;overflow-wrap:break-word}
 .inlineRead .action{display:block;margin:8px auto;padding:10px 24px}
`;
document.head.append(readStyle);
$('#readBack').onclick=readPrevious;
const measurementLines=["Aber wer hat dann vorher gerufen?", "Ach, ich habe das Wasser vergessen!", "Andere Geister kommen aus einer Flasche.", "Da hängen ja Zettel an den Türen!", "Danke, jetzt kann ich wieder fliegen!", "Dann kann ich endlich wieder suchen!", "Dann muss ich noch mal ins Gartenhäuschen.", "Dann versuch doch mal das Gegenteil!", "Daraus wächst eine Leuchtblume.", "Das macht der schon den ganzen Tag.", "Den Leuchtsamen habe ich doch schon auf der Blumenwiese gefunden!", "Deshalb habe ich doch um Hilfe gerufen!", "Die Schlinge ist eine Schlaufe aus Wolle. Schau links vom gelben Stein.", "Die wird noch mal wichtig sein!", "Du bist ein DRACHE und brauchst Licht?!", "Du hast doch bestimmt wieder eine Frage.", "Du trennst mir ja den ganzen Schal auf!", "Eine Ranke ist ein Teil einer Pflanze, der sich um etwas windet.", "Häkelgeist, hast du ein Feuerzeug?", "Geht das auch ohne Leuchtsamen?", "Hast du vielleicht ein bisschen Licht dabei?", "Hast du vorhin am Brunnen um Hilfe gerufen?", "Heute hatte ich wohl Glück, dass du vorbeigekommen bist.", "Huch, die Blumen kitzeln in der Nase!", "Ich bin der Häkelgeist.", "Ich bin doch aus Wolle, soll ich mich verbrennen?", "Ich bin hier, um dir zu helfen.", "Ich dachte, am anderen Ende hängt ein Schatz.", "Ich glaube, ich hätte heute Morgen auf das zweite Brötchen verzichten sollen.", "Ich hab nicht mal eine Hosentasche.", "Ich habe doch nur einen Samen eingepflanzt!", "Ich habe erst gerufen, als du über den Faden gestolpert bist.", "Ich hole den Leuchtsamen aus dem Garten!", "Ich komme aus einer Häkelnadel.", "Ich könnte ein Feuer anzünden.", "Ich schaue mal im Gartenhäuschen nach.", "Ich wollte eine Abkürzung nehmen.", "Je mehr ich ziehe, desto fester sitzen die Dinger!", "Kann ich dir irgendwie helfen?", "Kannst du meinen Schal befreien?", "Könntest du mich vielleicht befreien?", "Meine Oma nennt mich auch immer „Schatz“!", "Merk dir die Farbe, die auf deinem Schlüsselanhänger steht.", "Und ich habe mein Feuer verloren.", "Und mein Schlafanzug ist gerade erst trocken.", "Und seitdem suchst du es im Dunkeln?", "Und wer hilft hier eigentlich wem?", "Und wie du siehst, bin ich aus Wolle gemacht!", "Vergleiche die Farbe auf deinem Anhänger mit den Hinweisen auf den Zetteln.", "Vielleicht sollte ich mal antworten.", "Von hier sehen alle Türen gleich aus.", "Wo hast du es denn zuletzt gesehen?", "Zum Glück ist der Weg schon frei!"];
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
