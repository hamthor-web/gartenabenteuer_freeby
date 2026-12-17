/* Targeted lifecycle regression for the well's independent sparkle layer.
 * Run with: node --test garden/test_vine_sparkles.js
 */
const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const source=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
const start=source.indexOf('  const vineStars=');
const end=source.indexOf('  function paint(p){',start);
assert.ok(start>=0&&end>start);
const helpers=source.slice(start,end);

function harness(){
  let reduced=false,rewind=false,wellView=true,now=0,id=0,clear=0,draw=0;
  let phases=[];
  const pending=new Map(), transforms=[];
  const ctx={
    clearRect(){clear++},save(){},restore(){},scale(x,y){transforms.push([x,y])},
    translate(){},createRadialGradient(){return {addColorStop(){}}},
    fillRect(){},beginPath(){},moveTo(){},quadraticCurveTo(){},fill(){draw++},
    set globalAlpha(v){phases.push(v)}
  };
  const sparkleFilm={isConnected:true,getContext(){return ctx}};
  const film={isConnected:true};
  const scene={isConnected:true,classList:{contains(){return wellView}}};
  const context={sparkleFilm,film,scene,
    requestAnimationFrame(fn){pending.set(++id,fn);return id},
    cancelAnimationFrame(n){pending.delete(n)},
    matchMedia(){return {matches:reduced}},
    performance:{now(){return now}},
    motionReduced(){return reduced||rewind},
    get rewindRunning(){return rewind}
  };
  const make=new Function('context','with(context){'+helpers+';return {syncVineSparkles,stopVineSparkles}}');
  const controls=make(context);
  function frame(t){now=t;const jobs=[...pending.values()];pending.clear();jobs.forEach(fn=>fn(t));}
  return { ...controls,frame,pending,sparkleFilm,film,scene,transforms,
    get draw(){return draw},get clear(){return clear},get phases(){return phases.slice(-11)},
    reduce(v){reduced=v},replay(v){rewind=v},view(v){wellView=v} };
}

test('no sparkle before the vine appears; one loop as it grows', ()=>{
  const h=harness();h.syncVineSparkles(0);assert.equal(h.draw,0);assert.equal(h.pending.size,0);
  h.syncVineSparkles(.3);assert.equal(h.draw,11);assert.deepEqual(h.transforms.at(-1),[.42,.42]);
  h.syncVineSparkles(1);assert.equal(h.pending.size,1);assert.deepEqual(h.transforms.at(-1),[1,1]);
  const a=h.phases;h.frame(500);assert.notDeepEqual(h.phases,a);assert.equal(h.pending.size,1);
});
test('stop on looking inside or leaving the scene; restart on return',()=>{
  const h=harness();h.syncVineSparkles(1);const c=h.clear;h.stopVineSparkles();
  assert.equal(h.pending.size,0);assert.ok(h.clear>c);h.view(false);h.syncVineSparkles(1);assert.equal(h.pending.size,0);
  h.view(true);h.syncVineSparkles(1);assert.equal(h.pending.size,1);
  h.film.isConnected=false;h.frame(40);assert.equal(h.pending.size,0);
});
test('returning to the question before the bucket rises removes sparkle',()=>{
  const h=harness();h.syncVineSparkles(1);h.syncVineSparkles(0);assert.equal(h.pending.size,0);
});
test('reduced motion is static; rewind can finish and resume normal twinkling',()=>{
  const h=harness();h.reduce(true);h.syncVineSparkles(1);assert.equal(h.draw,11);
  assert.equal(h.pending.size,0);h.reduce(false);h.replay(true);h.syncVineSparkles(1);const a=h.phases;
  h.frame(40);assert.deepEqual(h.phases,a);h.replay(false);h.frame(500);assert.notDeepEqual(h.phases,a);
});
test('integration keeps sparkles click-through and stops them before shaft view',()=>{
  assert.match(source,/sparkleFilm\.style\.pointerEvents='none'/);
  assert.match(source,/syncVineSparkles\(p\);\s*}\s*let liftRun/);
  assert.match(source,/function inside\(ladder\)\{\s*stopVineSparkles\(\);/);
  assert.match(source,/#31562a','#8fc449','#c8ef75/);
});
