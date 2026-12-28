/* ===== Lia: the in-game guide (adult, 24) ===== */
function liaSVG(mood){
 const eyes={
  happy:`<path d="M70 106q12-13 24 0M126 106q12-13 24 0" fill="none" stroke="#3a1c14" stroke-width="4.5" stroke-linecap="round"/>`,
  sad:`<g><ellipse cx="82" cy="108" rx="10" ry="11" fill="url(#iris)"/><ellipse cx="138" cy="108" rx="10" ry="11" fill="url(#iris)"/><circle cx="85" cy="104" r="3.5" fill="#fff"/><circle cx="141" cy="104" r="3.5" fill="#fff"/><path d="M69 101q13-4 25 1M126 102q12-5 25-1" fill="none" stroke="#3a1c14" stroke-width="4" stroke-linecap="round"/><path d="M71 119q-6 10 0 14q6-4 0-14" fill="#8fd3ff"/></g>`,
  normal:`<g class="blink"><ellipse cx="82" cy="106" rx="10" ry="13" fill="url(#iris)"/><ellipse cx="138" cy="106" rx="10" ry="13" fill="url(#iris)"/><circle cx="86" cy="101" r="4" fill="#fff"/><circle cx="142" cy="101" r="4" fill="#fff"/><circle cx="79" cy="111" r="2" fill="#fff"/><circle cx="135" cy="111" r="2" fill="#fff"/><path d="M68 97q14-10 28-1M124 96q14-9 28 1" fill="none" stroke="#3a1c14" stroke-width="4.5" stroke-linecap="round"/></g>`
 };
 const brows=mood==='sad'?'M70 89l22-8M128 81l22 8':'M70 84q11-6 23-2M127 82q12-4 23 2';
 const mouth={happy:'<path d="M94 134q16 24 32 0z" fill="#a5303c"/><path d="M101 146q9-7 18 0q-9 8-18 0" fill="#ff8a94"/>',sad:'<path d="M99 144q11-10 22 0" fill="none" stroke="#a5303c" stroke-width="3.5" stroke-linecap="round"/>',normal:'<path d="M99 137q11 10 22 0" fill="none" stroke="#a5303c" stroke-width="3.5" stroke-linecap="round"/>'};
 return `<svg viewBox="0 0 220 230" role="img" aria-label="Lia">
 <defs><linearGradient id="hair" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6a4d"/><stop offset=".5" stop-color="#d4302a"/><stop offset="1" stop-color="#8c1420"/></linearGradient>
 <linearGradient id="skin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1e8"/><stop offset="1" stop-color="#ffd9c8"/></linearGradient>
 <linearGradient id="iris" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b1408"/><stop offset="1" stop-color="#d9752f"/></linearGradient>
 <linearGradient id="dress" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2f6f62"/><stop offset="1" stop-color="#143a36"/></linearGradient></defs>
 <path d="M110 14C52 14 34 62 36 112c2 46-14 72-26 92 28 10 52 2 58-12l84 0c6 14 30 22 58 12-12-20-28-46-26-92 2-50-16-98-74-98z" fill="url(#hair)"/>
 <path d="M96 152h28v30q-14 12-28 0z" fill="url(#skin)"/>
 <path d="M36 230c4-32 26-46 60-52q14 14 28 0c34 6 56 20 60 52z" fill="url(#dress)"/>
 <path d="M96 178q14 16 28 0" fill="none" stroke="#eabd80" stroke-width="3"/><circle cx="110" cy="192" r="5" fill="#eabd80"/>
 <path d="M58 90c0-40 22-58 52-58s52 18 52 58c0 44-32 74-52 74s-52-30-52-74z" fill="url(#skin)"/>
 <ellipse cx="72" cy="128" rx="11" ry="6" fill="#ff7b7b" opacity=".45"/><ellipse cx="148" cy="128" rx="11" ry="6" fill="#ff7b7b" opacity=".45"/>
 ${eyes[mood]||eyes.normal}<path d="${brows}" fill="none" stroke="#9c2a20" stroke-width="3" stroke-linecap="round"/>
 <path d="M110 116q3 8-2 10" fill="none" stroke="#e3a48f" stroke-width="2" stroke-linecap="round"/>${mouth[mood]||mouth.normal}
 <path d="M54 100C44 42 76 18 112 18c40 0 68 28 54 86-4-22-10-34-20-44-6 14-18 22-30 24 6-8 8-16 8-24-14 22-38 32-56 34 4-6 6-12 6-18-10 8-16 16-20 24z" fill="url(#hair)"/>
 <path d="M76 38q28-16 62-4" fill="none" stroke="#ffb49a" stroke-width="5" stroke-linecap="round" opacity=".7"/>
 <path d="M54 92c-10 36 0 66-10 92q20-14 22-44zM166 92c10 36 0 66 10 92q-20-14-22-44z" fill="url(#hair)"/>
 <g fill="#eabd80"><path d="M154 48l5 11 12 2-9 8 2 12-10-6-11 6 2-12-9-8 12-2z"/></g></svg>`;
}
const LIA={
 hi:['هلا! آني Lia، مرشدتك 🌹','جاهز؟ آني وياك','اليوم نكسر رقمك القياسي!'],
 ok:['هيهي~ عرفتها! 😆','يا سلام عليك ✨','كفو! استمر هيچ','قلت لك إنت شاطر 🌟'],
 bad:['أوووه… لا بأس، جرّب مرة ثانية 🥺','قريبة! لا تستسلم 💪','هممم، فكّر زين 🤔'],
 win:['هيهيهي~ فزنااا! 🎉','آني فخورة بيك! 👏','بطل! هذا اللي أريده 🏆'],
 lose:['لا تزعل… المرة الجاية إلنا 🥺','زعلت شوية، بس أعرف تگدر 💔']
};
const MOOD={hi:'normal',ok:'happy',bad:'sad',win:'happy',lose:'sad',help:'normal'};
const liaLine=k=>pick(LIA[k]);
const liaBox=(k,text,extra='')=>S.lia?`<div class="card glass lia"><div class="face" id="liaface">${liaSVG(MOOD[k])}</div><div><b>Lia</b><br><span id="liasay">${text||liaLine(k)}</span>${extra}</div></div>`:'';
function liaReact(k){if(!S.lia)return;const f=$('#liaface');if(f){f.innerHTML=liaSVG(MOOD[k]);$('#liasay').textContent=liaLine(k)}liaVoice(k)}
/* her own little laugh, cheer and sad tune */
function liaVoice(k){
 if(!S.sound)return;const tune={ok:[988,1319,988,1319],win:[784,988,1175,1568,1175,1568],bad:[659,554],lose:[659,587,494,392]}[k];if(!tune)return;
 try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();ac.resume();tune.forEach((f,i)=>{const o=ac.createOscillator(),g=ac.createGain(),t=ac.currentTime+.25+i*(k==='lose'?.22:.09);o.type='triangle';o.frequency.setValueAtTime(f,t);o.frequency.exponentialRampToValueAtTime(f*(k==='bad'||k==='lose'?.9:1.12),t+.08);g.gain.setValueAtTime(.08,t);g.gain.exponentialRampToValueAtTime(.001,t+.16);o.connect(g);g.connect(ac.destination);o.start(t);o.stop(t+.18)})}catch(e){}
}
/* one free rescue per round */
function liaHelp(){
 if(R.liaUsed||R.over)return;const j=R.r.a.map((x,i)=>i).find(i=>!R.found.includes(i));if(j===undefined)return;
 const a=String(R.r.k==='clue'?R.r.a[j][1]:R.r.a[j][0]);R.liaUsed=true;R.hinted[R.r.k==='pool'?'p'+R.found.length:j]=`💁‍♀️ يبدأ بـ «<bdi>${a.slice(0,Math.ceil(a.length/2))}</bdi>…»`;draw('💁‍♀️ Lia ساعدتك');
}
/* banner art for challenges */
function art(type,c1,c2){
 const shapes={
  who:'<circle cx="150" cy="44" r="22" fill="none" stroke="#fff" stroke-width="7"/><path d="M166 62l20 20" stroke="#fff" stroke-width="8" stroke-linecap="round"/><text x="150" y="53" font-size="26" text-anchor="middle" fill="#fff" font-weight="700">؟</text>',
  ball:'<circle cx="150" cy="50" r="32" fill="#fff"/><path d="M150 36l13 10-5 15h-16l-5-15z" fill="#222"/><path d="M150 36V19M163 46l17-6M158 61l10 15M142 61l-10 15M137 46l-17-6" stroke="#222" stroke-width="3"/>',
  tf:'<circle cx="120" cy="50" r="26" fill="#2e9d5b"/><path d="M108 50l9 9 16-18" fill="none" stroke="#fff" stroke-width="7"/><circle cx="182" cy="50" r="26" fill="#c23b32"/><path d="M172 40l20 20M192 40l-20 20" stroke="#fff" stroke-width="7"/>',
  mix:['T','O','P'].map((t,i)=>`<g transform="rotate(${[-12,7,-5][i]} ${112+i*38} 50)"><rect x="${96+i*38}" y="33" width="33" height="34" rx="8" fill="#fff"/><text x="${112+i*38}" y="58" font-size="23" text-anchor="middle" font-weight="700" fill="#5a2d12">${t}</text></g>`).join(''),
  day:'<rect x="118" y="22" width="64" height="60" rx="12" fill="#fff"/><rect x="118" y="22" width="64" height="18" rx="9" fill="#c23b32"/><path d="M135 61l11 11 21-22" fill="none" stroke="#5a2d12" stroke-width="7"/>'
 }[type];
 return `<svg class="art" viewBox="0 0 300 100" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="a-${type}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></linearGradient></defs><rect width="300" height="100" fill="url(#a-${type})"/><circle cx="40" cy="15" r="45" fill="#fff" opacity=".12"/><circle cx="265" cy="95" r="55" fill="#fff" opacity=".1"/>${shapes}</svg>`;
}
/* more encyclopedia cards */
CARDS.push(...`
g;🦔;Sonic;الشركة: سيغا;أول جزء: 1991;صديقه تيلز;عدوه دكتور إيغمان
g;👊;Street Fighter;الشركة: كابكوم;أول جزء: 1987;الأشهر: Street Fighter II سنة 1991;من أبطالها: ريو وكين
g;🥋;Tekken;الشركة: بانداي نامكو;أول جزء: 1994;بطولة القبضة الحديدية;عائلة ميشيما محور القصة
g;🧱;Tetris;المبتكر: أليكسي باجيتنوف;انصنعت بالاتحاد السوفيتي 1984;اشتهرت ويا Game Boy;من أكثر الألعاب مبيعاً
g;🌌;Halo;البداية: 2001;المطور الأصلي: بنجي;البطل ماستر تشيف;حصرية Xbox الأشهر
g;🏹;Tomb Raider;أول جزء: 1996;البطلة لارا كروفت;عالمة آثار مغامرة;تحولت لأفلام
g;🗺️;Uncharted;المطور: نوتي دوغ;أول جزء: 2007;البطل نيثان دريك;مغامرات كنوز
g;🌫️;Silent Hill;الشركة: كونامي;أول جزء: 1999;رعب نفسي;أشهر وحش: Pyramid Head
g;🔥;Dark Souls;المطور: FromSoftware;المخرج: ميازاكي;أول جزء: 2011;معروفة بصعوبتها
g;🤠;Red Dead Redemption;المطور: روكستار;الأول: 2010;الثاني: 2018;أبطالها: جون مارستون وآرثر مورغان
g;🐛;Hollow Knight;المطور: Team Cherry;صدرت: 2017;عالم حشرات تحت الأرض;الجزء الثاني: Silksong
g;💉;BioShock;أول جزء: 2007;مدينة رابتشر تحت البحر;Big Daddy رمزها;Infinite بمدينة طايرة
g;🌀;Portal;المطور: فالف;أول جزء: 2007;مسدس البوابات;الشريرة: GLaDOS
g;🎮;PlayStation;الشركة: سوني;أول جهاز: 1994 باليابان;PS2 أكثر جهاز مبيعاً;PS5 صدر 2020
f;⚫;إنتر ميلان;تأسس: 1908;الملعب: سان سيرو;اللقب: النيراتزوري;ثلاثية 2010
f;🔴;ميلان;تأسس: 1899;سبع ألقاب أبطال;اللقب: الروسونيري;من أساطيره: مالديني
f;🔫;أرسنال;تأسس: 1886;الملعب: الإمارات;اللقب: المدفعجية;موسم بلا خسارة 2003-2004
f;🐝;دورتموند;تأسس: 1909;الملعب: سيغنال إيدونا بارك;الجدار الأصفر;بطل أوروبا 1997
f;❌;أياكس;تأسس: 1900;من أمستردام;مدرسة كرويف;4 ألقاب أبطال
f;🗼;باريس سان جيرمان;تأسس: 1970;الملعب: حديقة الأمراء;أول لقب أبطال 2025;احتفظ باللقب 2026
f;🧡;كرويف;هولندي، 1947-2016;3 كرات ذهبية;رمز الكرة الشاملة;لاعب ومدرب برشلونة
f;🎩;زيدان;فرنسي، مواليد 1972;بطل العالم 1998;الكرة الذهبية 1998;3 أبطال متتالية كمدرب
f;🐢;مبابي;فرنسي، مواليد 1998;بطل العالم 2018;هداف المونديال التاريخي;يلعب لريال مدريد
f;🤖;هالاند;نرويجي، مواليد 2000;انولد بمدينة ليدز;36 هدف بموسم البريميرليغ;يلعب لمانشستر سيتي
f;🏆;كأس العالم;بدأ: 1930 بأوروغواي;كل أربع سنوات;البرازيل الأكثر فوزاً (5);نسخة 2026 بـ48 منتخب
f;⭐;دوري أبطال أوروبا;بدأ: 1955;اسمه القديم: كأس أوروبا;ريال مدريد الأكثر فوزاً;تغير اسمه 1992
`.trim().split('\n').map(l=>{const p=l.split(';');return {c:p[0],i:p[1],n:p[2],f:p.slice(3)}}));
