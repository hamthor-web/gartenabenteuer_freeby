from pathlib import Path
s=Path(__file__).with_name('index.html').read_text()
def seg(a,b):
 i=s.index(a);return s[i:s.index(b,i)]
import subprocess
subprocess.run(['node'],check=True,text=True,input="""
const assert=require('assert'), destinations={wiese:1},visits=new Map(),hero={},repeatFlightRequest='Flug';
let seedQuest,progress,open,log,bx,by,events;
function ask(k){events.push('ask'+k)}
function talk(lines,end){events.push(...lines.map(a=>a[1]));end()}
function adventure(){events.push('planting')}
function faceTravel(){}
function cross(repeat){
"""+seg('if(repeat&&seedReturn())','            talk([[\'eyes\',\'Psst!')+"""
events.push('old')}
"""+seg('function seedReturn()','          async function cross')+"""
function enter(){hero.style={};
"""+seg('if(progress.river){','          say(\'Hinter dem Wasserfall')+"""
}
for(const river of ['bank','across'])for(const hasSeed of [true,false])for(const quest of [true,false]){
 seedQuest=quest;progress={river};events=[];visits.set(1,{hasSeed});enter();
 assert.equal(events.at(-1),hasSeed?'planting':river==='across'?'ask1':quest?'old':'ask0');
 if(hasSeed) assert(events.includes('Ich habe den Leuchtsamen dabei!'));
 console.log(river,hasSeed,quest,events.at(-1))
}
""")
