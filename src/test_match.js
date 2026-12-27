// run: node src/test_match.js
const fs=require('fs'),path=require('path');
const html=fs.readFileSync(path.join(__dirname,'../www/index.html'),'utf8');
const s=html.match(/<script>([\s\S]*)<\/script>/)[1];new Function(s);
const code=s.slice(s.indexOf('const D='),s.indexOf('const $='))+s.slice(s.indexOf('const G='),s.indexOf('const names='));
const {D,G,norm,expand,findHits}=new Function(code+';return {D,G,norm,expand,findHits}')();
const lists=r=>r.a.map(x=>r.k==='clue'?x.slice(1):x);
let bad=0;const fail=(...m)=>{bad++;console.log(...m)};
// synonym groups must not overlap
const seen={};G.forEach((g,i)=>g.forEach(n=>{const k=norm(n);if(k in seen&&seen[k]!==i)fail('group overlap',n);seen[k]=i}));
// every listed answer must be accepted, and no name may mean two different pool answers
D.forEach(r=>lists(r).forEach((l,j)=>{l.forEach(a=>{if(!findHits(lists(r),a).includes(j))fail('not accepted',r.t,a)});
 if(r.k==='pool')expand(l).forEach(n=>{if(findHits(lists(r),n).some(k=>k!==j))fail('two meanings',r.t,n)})}));
const round=a=>lists({k:'pool',a});
const ok=(ans,input)=>{if(!findHits(round(ans),input).length)fail('should accept',input)};
const no=(ans,input)=>{if(findHits(round(ans),input).length)fail('should reject',input)};
const C=[['إنكلترا'],['ألمانيا'],['إيران'],['العراق'],['باراغواي'],['البرازيل'],['إيطاليا']];
['انكلترا','انجلترا','إنجلترا','England','englnd','المانيا','برازيل','البرازيلل','Brazil','ايطالية'].forEach(x=>ok(C,x));
['النمسا','أوروغواي','ايرلندا','اسبانيا','قطر','ليبيا'].forEach(x=>no(C,x));
ok([['ريال مدريد']],'الريال');ok([['ليفاندوفسكي']],'ليفاندوفيسكي');ok([['GTA V']],'قراند 5');ok([['Elden Ring']],'eldn ring');
no([['GTA IV']],'GTA V');no([['Black Ops II'],['Black Ops III']],'Black Ops');no([['2011']],'2012');no([['ميلان']],'انتر ميلان');no([['إنتر ميلان']],'ميلان');
no([['Portal 2']],'Portal');no([['Dark Souls']],'Dark Souls 3');no([['مانشستر سيتي']],'مانشستر يونايتد');
console.log(bad?bad+' problems':'all matching tests passed');process.exit(bad?1:0);
