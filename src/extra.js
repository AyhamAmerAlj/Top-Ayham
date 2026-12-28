/* ===== puzzles, encyclopedia and cards ===== */
const shuffle=a=>a.map(v=>[Math.random(),v]).sort((x,y)=>x[0]-y[0]).map(x=>x[1]);
/* who am I: [group, answer|aliases, clue1 (hard) … clue4 (easy)] */
const WHO=`
g;GTA|Grand Theft Auto;بديتُ بمنظور من فوق سنة 1997;مدني مستوحاة من مدن أمريكية;بيها نجوم مطاردة من الشرطة;تقدر تسرق أي سيارة
g;God of War|غود اوف وار;أول جزء إلي سنة 2005;سلاحي سلاسل بيها شفرتين;انتقلت من اليونان لأساطير الشمال;بطلي كريتوس
g;Assassin's Creed|اساسن كريد;عندي جهاز اسمه أنيموس;صراع قديم ضد فرسان المعبد;قفزة الإيمان علامتي;أبطالي قتلة بقلنسوة
g;Resident Evil|رزدنت ايفل;اسمي باليابان Biohazard;شركة أمبريلا سبب المصايب;مدينة راكون انمسحت بسببي;زومبي ووحوش من كابكوم
g;The Legend of Zelda|Zelda|زيلدا;بديت سنة 1986;ثلاثة مثلثات ذهبية رمزي;بطلي يلبس أخضر وما يحچي;اسمي على اسم أميرة
g;Super Mario|Mario|ماريو;أول ظهور لبطلي بلعبة دونكي كونغ;فطر يكبّرك ونجمة تخليك ما تنضر;أميرتي تنخطف دائماً;سبّاك بشوارب
g;Pokemon|بوكيمون;فكرتي من هواية جمع الحشرات;بديت على Game Boy;شعاري اصطادهم كلهم;أشهر وجه إلي بيكاتشو
g;Call of Duty|كول اوف ديوتي|COD;بديت بالحرب العالمية الثانية;بيّه أشهر طور زومبي;من أجزائي Warzone;نداء الواجب
g;The Witcher|ويتشر|The Witcher 3;أصلي روايات بولندية;بطلي يحمل سيفين فضة وحديد;لعبة الورق Gwent من عندي;غيرالت من ريفيا
g;Metal Gear|Metal Gear Solid|متل جير;بديت سنة 1987;صندوق الكرتون أشهر تمويه;صانعي كوجيما;بطلي سنيك
g;Minecraft|ماينكرافت;بدأني مبرمج سويدي اسمه نوتش;لازم تبني مأوى قبل الليل;الكريبر ينفجر بوجهك;كلشي مكعبات
g;Mortal Kombat|مورتال كومبات;انتقدوني بسبب العنف بالتسعينات;بطولة تحدد مصير العوالم;Finish Him;سكوربيون وسب زيرو
g;The Last of Us|لاست اوف اس;سبب النهاية فطر كورديسبس;أول جزء صدر على PS3;من صنع نوتي دوغ;جويل وإيلي
g;Elden Ring|الدن رينغ;كاتب روايات مشهور ساهم بعالمي;بطلي «المشوَّه»;حصاني اسمه تورنت;من FromSoftware وعنواني خاتم
f;ريال مدريد|Real Madrid;تأسست سنة 1902;لون قميصي الأساسي أبيض;ملعبي البرنابيو;أكثر نادي فاز بالأبطال
f;برشلونة|Barcelona;تأسست سنة 1899;شعاري «أكثر من نادي»;أكاديميتي لا ماسيا;ملعبي كامب نو
f;ليفربول|Liverpool;تأسست سنة 1892;طائر الليفر على شعاري;نشيدي «لن تمشي وحدك»;ملعبي أنفيلد
f;ميلان|AC Milan|Milan;تأسست سنة 1899;بوصفي الروسونيري;أشارك ملعب سان سيرو;سبع ألقاب أبطال
f;ميسي|Messi;انولدت بمدينة روساريو;بديت محترف ببرشلونة;رفعت كأس العالم 2022;رقمي 10 ولقبي البرغوث
f;مارادونا|Maradona;انولدت سنة 1960;لعبت لنابولي وصرت معبودهم;سجلت هدف القرن ضد إنكلترا;صاحب «يد الله»
f;بيليه|Pele;اسمي الحقيقي إدسون;لعبت لسانتوس;فزت بثلاث كؤوس عالم;لقبي الملك البرازيلي
f;زيدان|Zidane;أصولي جزائرية;سجلت فولي تاريخي بنهائي 2002;فزت بمونديال 1998;دربت ريال لثلاث أبطال متتالية
f;محمد صلاح|Salah|صلاح;انولدت بقرية نجريج;لعبت لبازل وروما;فزت بالأبطال 2019;الفرعون المصري
f;يونس محمود|Younis Mahmoud|يونس;انولدت قرب كركوك سنة 1983;لعبت بالدوري القطري;سجلت هدف نهائي 2007;لقبي السفاح
`.trim().split('\n').map(l=>{const p=l.split(';');return {c:p[0],a:p[1].split('|'),h:p.slice(2)}});
/* true or false */
const TF=`
1|كأس العالم 2026 أقيم بثلاث دول
0|برشلونة أكثر نادي فاز بدوري الأبطال
1|العراق فاز بكأس آسيا سنة 2007
1|إسبانيا بطلة كأس العالم 2026
0|المغرب وصل نهائي مونديال 2022
1|المغرب أول منتخب أفريقي يوصل نصف نهائي المونديال
0|مدة الشوط الواحد 40 دقيقة
1|أوروغواي استضافت أول مونديال
0|ليستر سيتي ما فاز بالدوري الإنكليزي أبداً
1|باريس سان جيرمان فاز بالأبطال سنتين متتاليتين
0|بيليه لعب لريال مدريد
1|اليونان فازت بيورو 2004
0|هولندا فازت بكأس العالم
1|ميسي لعب لإنتر ميامي
1|الحارس يكدر يمسك الكرة بس داخل منطقة جزائه
0|التسلل يتحسب من رمية التماس
1|كريتوس من إسبرطة
0|زيلدا هو اسم البطل بلعبة Zelda
1|Minecraft أكثر لعبة منفردة مبيعاً
0|PlayStation 2 من صنع مايكروسوفت
1|GTA VI صدرت سنة 2026
0|ماريو أول مرة ظهر بلعبة Sonic
1|مبتكر Tetris من الاتحاد السوفيتي
0|استوديو Naughty Dog صنع Halo
1|شخصية Pyramid Head من Silent Hill
0|The Witcher مبنية على أنمي ياباني
1|Elden Ring من تطوير FromSoftware
0|Pokemon بدأت على جهاز PlayStation
1|لويجي أخو ماريو
0|لعبة Portal من إنتاج يوبي سوفت
1|Nintendo تأسست قبل سنة 1900
0|Arthur Morgan بطل الجزء الأول من Red Dead Redemption
`.trim().split('\n').map(l=>{const [v,q]=l.split('|');return {v:v==='1',q}});
/* encyclopedia cards: [category, icon, name, facts…] */
const CARDS=`
g;🍄;Super Mario;الشركة: نينتندو;البطل اتعرف أول مرة بلعبة Donkey Kong سنة 1981;أول Super Mario Bros سنة 1985;الأعداء: باوزر وأتباعه
g;🗡️;The Legend of Zelda;الشركة: نينتندو;البداية: 1986;البطل لينك، وزيلدا هي الأميرة;الشرير الأشهر: غانون
g;🚗;Grand Theft Auto;المطور: روكستار;البداية: 1997;مدن: Liberty City وVice City وLos Santos;GTA VI صدرت 2026
g;🪓;God of War;المطور: سانتا مونيكا;البداية: 2005;البطل كريتوس;من أساطير اليونان إلى الشمال
g;🧟;Resident Evil;الشركة: كابكوم;البداية: 1996;اسمها باليابان Biohazard;الشر: شركة Umbrella
g;🍂;The Last of Us;المطور: نوتي دوغ;البداية: 2013;البطلين: جويل وإيلي;تحولت لمسلسل من HBO
g;🐺;The Witcher;المطور: CD Projekt Red;عن روايات أندريه سابكوفسكي;البطل غيرالت;الجزء الثالث سنة 2015
g;🦅;Assassin's Creed;الشركة: يوبي سوفت;البداية: 2007;صراع القتلة وفرسان المعبد;من أبطالها: ألتير وإيزيو
g;⚡;Pokemon;بدت باليابان سنة 1996;فكرة: ساتوشي تاجيري;أشهر كائن: بيكاتشو;أول جهاز: Game Boy
g;🎖️;Call of Duty;الناشر: أكتيفيجن;البداية: 2003;من فروعها Modern Warfare وBlack Ops;أكتيفيجن صارت تابعة لمايكروسوفت 2023
g;💍;Elden Ring;المطور: FromSoftware;المخرج: ميازاكي;جورج مارتن ساهم ببناء العالم;صدرت 2022
g;🐍;Metal Gear;الصانع: هيديو كوجيما;الشركة: كونامي;البداية: 1987;البطل سنيك
g;⛏️;Minecraft;المبتكر: ماركوس بيرسون (نوتش);الاستوديو: Mojang السويدي;الإصدار الكامل: 2011;مايكروسوفت اشترتها 2014
g;🐉;Mortal Kombat;أول جزء: 1992;المبتكرين: إد بون وجون توبياس;من أبطالها: ليو كانغ;اشتهرت بالـFatality
f;👑;ريال مدريد;تأسس: 1902;الملعب: سانتياغو برنابيو;15 لقب أبطال;اللقب: الميرينغي
f;🔵;برشلونة;تأسس: 1899;الملعب: كامب نو;الأكاديمية: لا ماسيا;سداسية تاريخية سنة 2009
f;🔴;ليفربول;تأسس: 1892;الملعب: أنفيلد;النشيد: You'll Never Walk Alone;بطل إسطنبول 2005
f;👹;مانشستر يونايتد;تأسس: 1878;الملعب: أولد ترافورد;حقبة فيرغسون الذهبية;الثلاثية سنة 1999
f;🦓;يوفنتوس;تأسس: 1897;المدينة: تورينو;اللقب: السيدة العجوز;أكثر نادي فاز بالدوري الإيطالي
f;🛡️;بايرن ميونخ;تأسس: 1900;الملعب: أليانز أرينا;6 ألقاب أبطال;ثلاثية 2013 و2020
f;🐐;ميسي;أرجنتيني من روساريو، 1987;برشلونة ثم باريس ثم إنتر ميامي;بطل العالم 2022;أكثر من فاز بالكرة الذهبية
f;💪;كريستيانو رونالدو;برتغالي من ماديرا، 1985;لعب لسبورتينغ ويونايتد وريال ويوفنتوس والنصر;بطل يورو 2016;هداف دوري الأبطال التاريخي
f;✨;بيليه;برازيلي، 1940-2022;أشهر أنديته سانتوس;بطل العالم 1958 و1962 و1970;لقبه الملك
f;🤌;مارادونا;أرجنتيني، 1960-2020;بطل العالم 1986;قاد نابولي للقب الدوري;هدف القرن ضد إنكلترا
f;🇮🇶;منتخب العراق;اللقب: أسود الرافدين;بطل آسيا 2007;شارك بمونديال 1986;رجع للمونديال سنة 2026
`.trim().split('\n').map(l=>{const p=l.split(';');return {c:p[0],i:p[1],n:p[2],f:p.slice(3)}});

/* a solved challenge earns one new card */
function giveCard(){const left=CARDS.filter(c=>!S.cards[c.n]);if(!left.length)return;const c=pick(left);S.cards[c.n]=1;store();setTimeout(()=>toast('🃏 بطاقة جديدة: '+c.i+' '+c.n),900)}
function addPoints(n){S.bonus+=n;store()}
const header=(t,back)=>`<div class="row"><button id="pb" style="flex:0 0 auto">→ رجوع</button><h2 style="margin:8px">${t}</h2></div>`;
function full(on){nav.style.display=on?'none':'';document.body.classList.toggle('playing',on)}
function puzzles(){
 full(false);
 const solved=c=>WHO.filter(w=>w.c===c&&S.solved[w.a[0]]).length,all=c=>WHO.filter(w=>w.c===c).length;
 app.innerHTML=`<h2>🧩 مرحلة الألغاز</h2>${liaBox('hi','يلا نحل ألغاز! 🧩')}
 <button class="card glass" data-who="g">${art('who','#7b4fc4','#2b1a55')}<b>🕵️ منو آني؟ سلاسل الألعاب</b><br><span class="mut">${solved('g')}/${all('g')} · كلما تعرف أسرع، نقاطك أكثر</span></button>
 <button class="card glass" data-who="f">${art('ball','#3f9d62','#12432a')}<b>🕵️ منو آني؟ كرة القدم</b><br><span class="mut">${solved('f')}/${all('f')} · أندية ونجوم</span></button>
 <button class="card glass" id="tf">${art('tf','#d98b3a','#6b2f12')}<b>🤥 صح لو چذب</b><br><span class="mut">10 معلومات · 3 قلوب · أفضل نتيجة ${S.tf}/10</span></button>
 <button class="card glass" id="mix">${art('mix','#3b7fc4','#14304f')}<b>🔤 الحروف المبعثرة</b><br><span class="mut">رتّب الاسم: ألعاب وأندية ولاعبين</span></button>`;
 on('[data-who]',b=>whoPlay(b.dataset.who));$('#tf').onclick=tfPlay;$('#mix').onclick=mixPlay;
}
function whoPlay(c){
 const left=WHO.filter(w=>w.c===c&&!S.solved[w.a[0]]),w=pick(left.length?left:WHO.filter(x=>x.c===c));
 let shown=1,tries=3,over=false;full(true);
 const draw=(msg='',win=false)=>{
  app.innerHTML=header('🕵️ منو آني؟')+`<div class="card glass c"><b>❤️ ${tries}</b> · الجواب الصح الآن = <b style="color:var(--gold)">${(5-shown)*25} نقطة</b></div>${w.h.slice(0,over?4:shown).map((h,i)=>`<div class="slot"><i>${i+1}</i><span>${h}</span></div>`).join('')}
  <div class="bar glass"><div id="msg">${msg}</div>${over?`<div class="c" style="margin:6px;color:var(--gold);font-weight:700"><bdi>${w.a[0]}</bdi></div><button class="on" id="nx" style="width:100%">لغز جديد</button>`:`<form class="row"><input id="in" placeholder="منو؟" autocomplete="off" style="flex:3"><button class="on">تأكيد</button></form>${shown<4?'<button id="more" style="width:100%;margin-top:8px">🔍 تلميح ثاني (النقاط تقل)</button>':''}`}</div>`;
  $('#pb').onclick=()=>go('puzzles');
  if(over){$('#nx').onclick=()=>whoPlay(c);return}
  if($('#more'))$('#more').onclick=()=>{shown++;draw()};
  app.querySelector('form').onsubmit=e=>{e.preventDefault();const v=$('#in').value;if(!norm(v))return;
   if(findHits([w.a],v).length){over=true;const p=(5-shown)*25;addPoints(p);S.solved[w.a[0]]=1;S.answers++;store();fx('win');party();liaVoice('win');draw(`🎉 عرفتها! +${p}`);giveCard();checkAch()}
   else{tries--;fx('bad');liaVoice(tries?'bad':'lose');if(!tries){over=true;draw('💔 خلصت المحاولات')}else{if(shown<4)shown++;draw('❌ مو هذا')}}};
 };draw();
}
function tfPlay(){
 const list=shuffle(TF).slice(0,10);let k=0,ok=0,lives=3,busy=false;full(true);
 const end=()=>{S.tf=Math.max(S.tf,ok);addPoints(ok*10);if(ok>=8){party();giveCard()}fx('win');checkAch();
  app.innerHTML=header('🤥 صح لو چذب')+`<div class="card glass c"><h1>${ok}/10</h1><p>+${ok*10} نقطة ${ok>=8?'· وحش! 🔥':''}</p><button class="on" id="nx" style="width:100%;margin-top:10px">مرة ثانية</button></div>`;
  $('#pb').onclick=()=>go('puzzles');$('#nx').onclick=tfPlay};
 const draw=()=>{busy=false;
  app.innerHTML=header('🤥 صح لو چذب')+`<div class="card glass c"><b>❤️ ${lives}</b> · ${k+1}/10 · صح: ${ok}</div><div class="card glass c tfcard" id="card">${list[k].q}</div><p class="c mut">اسحب يمين = صح · يسار = چذب</p><div class="row" style="margin-top:10px"><button id="yes" class="on">✅ صح</button><button id="no">🤥 چذب</button></div><div id="msg" style="margin-top:12px"></div>`;
  $('#pb').onclick=()=>go('puzzles');
  const card=$('#card');
  const answer=v=>{if(busy)return;busy=true;const right=v===list[k].v;card.style.transform=`translateX(${v?60:-60}px) rotate(${v?6:-6}deg)`;
   if(right){ok++;S.answers++;fx('ok')}else{lives--;fx('bad')}
   $('#msg').textContent=right?'✅ صح عليك':'❌ غلط، الجواب: '+(list[k].v?'صح':'چذب');store();
   setTimeout(()=>{if(!card.isConnected)return;k++;(k>=10||!lives)?end():draw()},900)};
  $('#yes').onclick=()=>answer(true);$('#no').onclick=()=>answer(false);
  let x0=null;card.onpointerdown=e=>{x0=e.clientX;card.setPointerCapture(e.pointerId)};
  card.onpointermove=e=>{if(x0!==null&&!busy)card.style.transform=`translateX(${e.clientX-x0}px) rotate(${(e.clientX-x0)/15}deg)`};
  card.onpointerup=e=>{if(x0===null)return;const d=e.clientX-x0;x0=null;if(Math.abs(d)>70)answer(d>0);else card.style.transform=''};
 };draw();
}
function mixPlay(){
 const w=pick(WHO),name=w.a[0];
 const scramble=s=>s.split(' ').map(x=>{const a=[...x];let r=x;for(let i=0;i<12&&r===x&&a.length>1;i++)r=shuffle(a).join('');return r});
 const parts=scramble(name);let over=false,hinted=false;full(true);
 const draw=(msg='')=>{
  app.innerHTML=header('🔤 الحروف المبعثرة')+`<div class="card glass c"><p class="mut">${w.c==='g'?'🎮 لعبة':'⚽ كرة قدم'}</p>${parts.map(p=>`<div class="tiles" dir="auto">${[...p].map(ch=>`<span class="glass">${ch}</span>`).join('')}</div>`).join('')}${hinted?`<p class="mut">تلميح: ${w.h[3]}</p>`:''}</div>
  <div class="bar glass"><div id="msg">${msg}</div>${over?`<div class="c" style="margin:6px;color:var(--gold)"><bdi>${name}</bdi></div><button class="on" id="nx" style="width:100%">التالي</button>`:`<form class="row"><input id="in" placeholder="رتّبها" autocomplete="off" style="flex:3"><button class="on">تأكيد</button></form><div class="row" style="margin-top:8px"><button id="hi">💡 تلميح</button><button id="gv">استسلم</button></div>`}</div>`;
  $('#pb').onclick=()=>go('puzzles');
  if(over){$('#nx').onclick=mixPlay;return}
  $('#hi').onclick=()=>{hinted=true;draw()};$('#gv').onclick=()=>{over=true;draw('هذا الجواب')};
  app.querySelector('form').onsubmit=e=>{e.preventDefault();const v=$('#in').value;if(!norm(v))return;
   if(findHits([w.a],v).length){over=true;const p=hinted?15:30;addPoints(p);S.answers++;store();fx('win');party();draw(`🎉 صح! +${p}`);giveCard();checkAch()}
   else{fx('bad');draw('❌ جرّب مرة ثانية')}};
 };draw();
}
function enc(){
 full(false);
 const have=CARDS.filter(c=>S.cards[c.n]).length;
 app.innerHTML=`<h2>📚 الموسوعة</h2><div class="card glass"><b>🃏 ألبوم البطاقات ${have}/${CARDS.length}</b><div class="meter"><i style="width:${have/CARDS.length*100}%"></i></div><p class="mut">اقرأ أي بطاقة، وفوز بالجولات والألغاز حتى تصير ذهبية.</p></div>${catTabs()}<input id="q" placeholder="🔍 دوّر بالموسوعة" style="margin:10px 0"><div id="list" class="grid"></div>`;
 const draw=q=>{$('#list').innerHTML=CARDS.map((c,i)=>[c,i]).filter(([c])=>q?norm(c.n+c.f.join(' ')).includes(norm(q)):c.c===cat).map(([c,i])=>`<button class="glass ${S.cards[c.n]?'gold':''}" data-k="${i}"><b>${c.i}</b><bdi>${c.n}</bdi></button>`).join('');
  on('[data-k]',b=>openCard(CARDS[+b.dataset.k]))};
 $('#q').oninput=e=>draw(e.target.value);on('[data-c]',b=>{cat=b.dataset.c;go('enc')});draw('');
}
function openCard(c){
 app.innerHTML=header('📚 الموسوعة')+`<div class="card glass c ${S.cards[c.n]?'gold':''}"><div style="font-size:4rem">${c.i}</div><h1 style="font-size:1.8rem;direction:rtl"><bdi>${c.n}</bdi></h1><p class="mut">${S.cards[c.n]?'🏅 بطاقة ذهبية عندك':'بعدها ما صارت ذهبية'}</p></div>${c.f.map(f=>`<div class="slot"><i>•</i><span dir="rtl">${f}</span></div>`).join('')}`;
 $('#pb').onclick=()=>go('enc');scrollTo(0,0);
}
