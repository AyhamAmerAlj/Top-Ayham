/* Smart answer matching. Exact meaning first, then spelling variants, then small typos. */
const SKIP=/^(نادي|منتخب|لعبه|سلسله|دوله|شركه|اللاعب|المدرب)\s+/;
function norm(s){
 return String(s).toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f\u064B-\u065F\u0670ـ]/g,'')
  .replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d))
  .replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/ء/g,'')
  .replace(/[گڨ]/g,'غ').replace(/ڤ/g,'ف').replace(/پ/g,'ب').replace(/چ/g,'تش').replace(/ک/g,'ك').replace(/ی/g,'ي')
  .replace(/['’`]/g,'').replace(/[^a-z0-9\u0621-\u064A]+/g,' ').trim().replace(SKIP,'').replace(/^the /,'')
  .split(' ').map(w=>w.replace(/^ال(?=..)/,'')).join('');
}
const SYNMAP=new Map();G.forEach((g,i)=>g.forEach(n=>SYNMAP.set(norm(n),i)));
function expand(list){const out=new Set();list.forEach(a=>{const n=norm(a);out.add(n);const g=SYNMAP.get(n);if(g!==undefined)G[g].forEach(x=>out.add(norm(x)))});return [...out]}
/* every name the game knows: a real name of something else is never treated as a typo */
const KNOWN=new Set();D.forEach(r=>r.a.forEach(x=>expand(r.k==='clue'?x.slice(1):x).forEach(n=>KNOWN.add(n))));G.forEach(g=>g.forEach(n=>KNOWN.add(norm(n))));
/* sounds that Arabic writers swap when spelling foreign names */
const SOFT=['جغك','تط','سص','دض','ذزظ'];
function dist(a,b){
 const m=a.length,n=b.length,t=[];
 for(let i=0;i<=m;i++){t[i]=[i];for(let j=1;j<=n;j++)t[i][j]=i?0:j}
 const gap=c=>'اوي'.includes(c)?.6:1;
 const sub=(x,y)=>x===y?0:SOFT.some(g=>g.includes(x)&&g.includes(y))?.6:('اوي'.includes(x)&&'اوي'.includes(y))?.6:1;
 for(let i=1;i<=m;i++)for(let j=1;j<=n;j++){
  let v=Math.min(t[i-1][j]+gap(a[i-1]),t[i][j-1]+gap(b[j-1]),t[i-1][j-1]+sub(a[i-1],b[j-1]));
  if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])v=Math.min(v,t[i-2][j-2]+1);
  t[i][j]=v}
 return t[m][n];
}
const numbers=s=>(s.match(/\d+|i{2,3}$|iv$|vi{0,3}$/g)||[]).join();
const limit=len=>len<4?0:len<8?1:len<12?1.6:2;
/* returns indexes of the answers the input means ([] when wrong or ambiguous) */
function findHits(lists,input){
 const n=norm(input);if(!n)return [];
 const all=lists.map(expand);
 const exact=all.map((l,j)=>l.includes(n)?j:-1).filter(j=>j>=0);
 if(exact.length)return exact;
 if(/^\d+$/.test(n)||KNOWN.has(n))return [];
 let best=9,hits=[];
 all.forEach((l,j)=>{let d=9;l.forEach(a=>{if(numbers(a)!==numbers(n)||a.length<4||Math.abs(a.length-n.length)>2)return;const x=dist(n,a);if(x<=limit(Math.min(a.length,n.length))&&x<d)d=x});
  if(d<best){best=d;hits=[j]}else if(d===best&&d<9)hits.push(j)});
 return new Set(hits.map(j=>norm(lists[j][0]))).size===1?hits:[];
}
