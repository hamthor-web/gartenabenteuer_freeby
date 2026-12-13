(()=>{
 const standalone=matchMedia('(display-mode: standalone)');
 let button;
 function update(){
   if(button)button.hidden=!!(window.gardenInstalled||navigator.standalone||standalone.matches);
 }
 window.addEventListener('beforeinstallprompt',event=>{
   event.preventDefault();window.gardenPrompt=event;update();
 });
 window.addEventListener('appinstalled',()=>{
   window.gardenPrompt=null;window.gardenInstalled=true;update();
 });
 standalone.addEventListener?.('change',update);
 if('serviceWorker' in navigator)navigator.serviceWorker.register('./sw.js').catch(()=>{});
 document.addEventListener('DOMContentLoaded',()=>{
   const hint=document.querySelector('#saveHint');
   if(!hint)return;
   button=document.createElement('button');
   button.type='button';button.id='installGarden';button.textContent='Installieren';
   hint.before(button);update();
   button.onclick=async()=>{
     const prompt=window.gardenPrompt;
     if(prompt){
       window.gardenPrompt=null;
       try{
         await prompt.prompt();
         if((await prompt.userChoice).outcome==='accepted'){window.gardenInstalled=true;update()}
         return
       }catch{}
     }
     const apple=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
     modal('Gartenabenteuer installieren',apple?
       'Öffne diese Seite in Safari. Tippe auf „Teilen“ und dann auf „Zum Home-Bildschirm“.':
       /Android/.test(navigator.userAgent)?
       'Öffne das Menü ⋮ in Chrome. Tippe auf „Zum Startbildschirm hinzufügen“ und dann auf „Installieren“.':
       'Öffne in Chrome das Menü ⋮ und wähle „Streamen, speichern und teilen“ und dann „Seite als App installieren“.');
     ui(bodyPanel,'Schließen',()=>panel.close(),'primary')
   };
 },{once:true});
})();
