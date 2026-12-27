import json
P=[];C=[]
def pool(cat,sec,title,items,hint=""):
    P.append({"c":cat,"s":sec,"t":title,"h":hint,"k":"pool","a":[x.split("|") for x in items.split(";")]})
def clue(cat,sec,title,items):
    a=[]
    for x in items.strip().split("\n"):
        q,ans=x.split("=")
        a.append([q.strip()]+ans.strip().split("|"))
    P.append({"c":cat,"s":sec,"t":title,"h":"لكل تلميح جواب واحد","k":"clue","a":a})

F,G="f","g"
# ---------- football
pool(F,"المنتخبات","منتخبات فازت بكأس العالم (الرجال)","البرازيل|Brazil;المانيا|Germany;إيطاليا|Italy;الأرجنتين|Argentina;فرنسا|France;أوروغواي|Uruguay|الأوروغواي;إنكلترا|England|انجلترا;إسبانيا|Spain|اسبانيا")
pool(F,"المنتخبات","دول استضافت كأس العالم للرجال (1930-2026)","أوروغواي|Uruguay;إيطاليا|Italy;فرنسا|France;البرازيل|Brazil;سويسرا|Switzerland;السويد|Sweden;تشيلي|Chile|التشيلي;إنكلترا|England|انجلترا;المكسيك|Mexico;المانيا|Germany;الأرجنتين|Argentina;إسبانيا|Spain;أمريكا|USA|الولايات المتحدة|امريكا;كوريا الجنوبية|South Korea|كوريا;اليابان|Japan;جنوب أفريقيا|South Africa;روسيا|Russia;قطر|Qatar;كندا|Canada")
pool(F,"المنتخبات","منتخبات عربية تأهلت لكأس العالم","العراق|Iraq;مصر|Egypt;المغرب|Morocco;تونس|Tunisia;الجزائر|Algeria;السعودية|Saudi Arabia;الكويت|Kuwait;الإمارات|UAE;قطر|Qatar;الأردن|Jordan")
pool(F,"المنتخبات","منتخبات فازت ببطولة أمم أوروبا","إسبانيا|Spain;المانيا|Germany;إيطاليا|Italy;فرنسا|France;الاتحاد السوفيتي|USSR|السوفيت;تشيكوسلوفاكيا|Czechoslovakia;هولندا|Netherlands;الدنمارك|Denmark;اليونان|Greece;البرتغال|Portugal")
pool(F,"المنتخبات","منتخبات فازت بكوبا أمريكا","الأرجنتين|Argentina;أوروغواي|Uruguay;البرازيل|Brazil;باراغواي|Paraguay;بيرو|Peru;تشيلي|Chile;كولومبيا|Colombia;بوليفيا|Bolivia")
pool(F,"المنتخبات","منتخبات فازت بكأس آسيا","العراق|Iraq;اليابان|Japan;السعودية|Saudi Arabia;إيران|Iran;قطر|Qatar;كوريا الجنوبية|South Korea|كوريا;إسرائيل|Israel;أستراليا|Australia;الكويت|Kuwait")
pool(F,"الأندية","أندية فازت بدوري أبطال أوروبا","ريال مدريد|Real Madrid;ميلان|AC Milan|Milan;ليفربول|Liverpool;بايرن ميونخ|Bayern|بايرن;برشلونة|Barcelona;أياكس|Ajax;إنتر ميلان|Inter|انتر;مانشستر يونايتد|Manchester United|يونايتد;يوفنتوس|Juventus;بنفيكا|Benfica;نوتنغهام فورست|Nottingham Forest|نوتنغهام;بورتو|Porto;تشيلسي|Chelsea;سلتيك|Celtic;هامبورغ|Hamburg;ستيوا بوخارست|Steaua|ستيوا;مارسيليا|Marseille;دورتموند|Dortmund|بوروسيا دورتموند;فينورد|Feyenoord;أستون فيلا|Aston Villa;آيندهوفن|PSV|ايندهوفن;النجم الأحمر|Red Star|ريد ستار;مانشستر سيتي|Manchester City|سيتي;باريس سان جيرمان|PSG|باريس")
pool(F,"الأندية","أبطال الدوري الإنكليزي الممتاز (منذ 1992)","مانشستر يونايتد|Manchester United|يونايتد;بلاكبيرن|Blackburn;أرسنال|Arsenal;تشيلسي|Chelsea;مانشستر سيتي|Manchester City|سيتي;ليستر سيتي|Leicester|ليستر;ليفربول|Liverpool")
pool(F,"الأندية","أندية فازت بالدوري الإسباني","ريال مدريد|Real Madrid;برشلونة|Barcelona;أتلتيكو مدريد|Atletico|اتلتيكو;أتلتيك بلباو|Athletic|بلباو;فالنسيا|Valencia;ريال سوسيداد|Real Sociedad|سوسيداد;إشبيلية|Sevilla|اشبيلية;ريال بيتيس|Betis|بيتيس;ديبورتيفو لاكورونيا|Deportivo|ديبورتيفو")
pool(F,"النجوم","الفائزون بالكرة الذهبية (1956-2025)","ميسي|Messi;كريستيانو رونالدو|Cristiano Ronaldo|رونالدو|كرستيانو;كرويف|Cruyff;بلاتيني|Platini;فان باستن|Van Basten;بيكنباور|Beckenbauer;رونالدو الظاهرة|Ronaldo Nazario|الظاهرة;دي ستيفانو|Di Stefano;زيدان|Zidane;رونالدينيو|Ronaldinho;كاكا|Kaka;مودريتش|Modric;بنزيما|Benzema;رودري|Rodri;ديمبيلي|Dembele;فيغو|Figo;ريفالدو|Rivaldo;أوين|Owen;نيدفيد|Nedved;شيفتشينكو|Shevchenko;كانافارو|Cannavaro;ويا|Weah;باجيو|Baggio;ستويتشكوف|Stoichkov;خوليت|Gullit;ماتيوس|Matthaus;أوزيبيو|Eusebio;ياشين|Yashin;جورج بيست|George Best|بيست;مولر|Muller;رومينيغه|Rummenigge;كيغان|Keegan;باولو روسي|Rossi|روسي;سامر|Sammer;بابان|Papin")
pool(F,"النجوم","أندية لعب لها زلاتان إبراهيموفيتش","مالمو|Malmo;أياكس|Ajax;يوفنتوس|Juventus;إنتر ميلان|Inter|انتر;برشلونة|Barcelona;ميلان|AC Milan|Milan;باريس سان جيرمان|PSG|باريس;مانشستر يونايتد|Manchester United|يونايتد;لوس أنجلوس غالاكسي|LA Galaxy|غالاكسي")
clue(F,"خمّن اللاعب","أساطير: منو أنا؟","""
أرجنتيني، سجلت هدف «يد الله» سنة 1986 = مارادونا|Maradona
برازيلي، فزت بثلاث كؤوس عالم كلاعب = بيليه|Pele
فرنسي، نطحت ماتيراتزي بنهائي 2006 = زيدان|Zidane
حارس إيطالي، رفعت كأس العالم 2006 = بوفون|Buffon
إنكليزي، مشهور بضرباتي الحرة ولعبت ليونايتد وريال = بيكهام|Beckham
مصري، لقبي «الملك» في ليفربول = محمد صلاح|Salah|صلاح
بولندي، سجلت خمسة أهداف بتسع دقائق = ليفاندوفسكي|Lewandowski
نرويجي، حطمت رقم أهداف موسم البريميرليغ بـ36 = هالاند|Haaland
عراقي، «السفاح» وقائد منتخب كأس آسيا 2007 = يونس محمود|Younis Mahmoud|يونس
إسباني، سجلت هدف نهائي كأس العالم 2010 = إنييستا|Iniesta|انيستا
""")
clue(F,"خمّن النادي","لقب النادي، شنو اسمه؟","""
الميرينغي = ريال مدريد|Real Madrid
البلوغرانا = برشلونة|Barcelona
الشياطين الحمر = مانشستر يونايتد|Manchester United|يونايتد
الريدز بملعب أنفيلد = ليفربول|Liverpool
المدفعجية = أرسنال|Arsenal
السيدة العجوز = يوفنتوس|Juventus
النيراتزوري = إنتر ميلان|Inter|انتر
الروسونيري = ميلان|AC Milan|Milan
العملاق البافاري = بايرن ميونخ|Bayern|بايرن
أسود الفيستفالي بالأصفر والأسود = دورتموند|Dortmund
""")
clue(F,"خمّن الملعب","الملعب لأي نادي؟","""
أولد ترافورد = مانشستر يونايتد|Manchester United|يونايتد
أنفيلد = ليفربول|Liverpool
كامب نو = برشلونة|Barcelona
سانتياغو برنابيو = ريال مدريد|Real Madrid
أليانز أرينا = بايرن ميونخ|Bayern|بايرن
ستامفورد بريدج = تشيلسي|Chelsea
الإمارات = أرسنال|Arsenal
حديقة الأمراء = باريس سان جيرمان|PSG|باريس
سيغنال إيدونا بارك = دورتموند|Dortmund
دييغو أرماندو مارادونا = نابولي|Napoli
""")
clue(F,"قوانين ومعلومات","شكد تعرف بالكرة؟ (جاوب برقم أو كلمة)","""
عدد لاعبي الفريق داخل الملعب = 11|أحد عشر
مدة المباراة الأصلية بالدقائق = 90|تسعين
مدة كل شوط إضافي بالدقائق = 15|خمسة عشر
عدد البطاقات الصفراء التي تعني الطرد = 2|اثنين
سنة أول كأس عالم = 1930
سنة فوز العراق بكأس آسيا = 2007
عدد منتخبات كأس العالم 2026 = 48
الدولة التي فازت بكأس العالم 2026 = إسبانيا|Spain
عدد ألقاب البرازيل في كأس العالم = 5|خمسة
اسم تقنية الحكم المساعد بالفيديو = VAR|فار
""")
# ---------- games: general
pool(G,"السلاسل","أجزاء Grand Theft Auto الرئيسية","GTA 1|Grand Theft Auto|جي تي اي 1;GTA 2|جي تي اي 2;GTA III|GTA 3|جي تي اي 3;Vice City|فايس سيتي;San Andreas|سان اندرياس;GTA IV|GTA 4|جي تي اي 4;GTA V|GTA 5|جي تي اي 5;GTA VI|GTA 6|جي تي اي 6")
pool(G,"السلاسل","ألعاب FromSoftware من نوع السولز","Demon's Souls|ديمون سولز;Dark Souls|دارك سولز 1|دارك سولز;Dark Souls II|دارك سولز 2;Dark Souls III|دارك سولز 3;Bloodborne|بلودبورن;Sekiro|سيكيرو;Elden Ring|الدن رينغ;Nightreign|Elden Ring Nightreign|نايت رين")
pool(G,"أجهزة وخرائط","أجهزة نينتندو المنزلية","NES|Famicom|فاميكوم|ان اي اس;Super Nintendo|SNES|سوبر نينتندو;Nintendo 64|N64|نينتندو 64;GameCube|قيم كيوب;Wii|وي;Wii U|وي يو;Switch|سويتش;Switch 2|سويتش 2")
pool(G,"أجهزة وخرائط","خرائط PUBG","Erangel|ارانجل|ايرانجل;Miramar|ميرامار;Sanhok|سانهوك;Vikendi|فيكندي;Karakin|كاراكين;Paramo|بارامو;Haven|هيفن;Taego|تايغو;Deston|ديستون;Rondo|روندو")
pool(G,"الشخصيات","مقاتلو Street Fighter II (كل النسخ)","Ryu|ريو;Ken|كين;Chun-Li|تشون لي;Guile|غايل;Zangief|زانغيف;Dhalsim|دالسيم;Blanka|بلانكا;E. Honda|هوندا;Balrog|بالروغ;Vega|فيغا;Sagat|ساغات;M. Bison|Bison|بايسون;Cammy|كامي;Fei Long|في لونغ;Dee Jay|دي جي;T. Hawk|هوك;Akuma|اكوما")
pool(G,"الشخصيات","مقاتلو Mortal Kombat","Scorpion|سكوربيون;Sub-Zero|سب زيرو;Liu Kang|ليو كانغ;Kung Lao|كونغ لاو;Raiden|رايدن;Johnny Cage|جوني كيج;Sonya Blade|Sonya|سونيا;Kano|كانو;Jax|جاكس;Kitana|كيتانا;Mileena|ميلينا;Reptile|ريبتايل;Shang Tsung|شانغ تسونغ;Shao Kahn|شاو كان;Goro|غورو;Baraka|باراكا;Noob Saibot|نوب;Smoke|سموك;Ermac|ارماك;Jade|جيد;Kabal|كابال;Quan Chi|كوان تشي;Cassie Cage|كاسي;Kotal Kahn|كوتال")
# ---------- ratings
pool(G,"التقييمات","الفائزة بلعبة السنة في The Game Awards (2014-2026)","Dragon Age Inquisition|دراغون ايج;The Witcher 3|ويتشر 3|ويتشر;Overwatch|اوفرواتش;Breath of the Wild|Zelda Breath of the Wild|زيلدا;God of War|غود اوف وار|قود اوف وار;Sekiro|سيكيرو;The Last of Us Part II|The Last of Us 2|ذا لاست اوف اس 2|لاست اوف اس;It Takes Two|ات تيكس تو;Elden Ring|الدن رينغ;Baldur's Gate 3|بالدورز غيت;Astro Bot|استرو بوت;Clair Obscur Expedition 33|Clair Obscur|Expedition 33|كلير اوبسكور;GTA VI|GTA 6|جي تي اي 6")
pool(G,"التقييمات","ألعاب تقييمها 96 فما فوق على Metacritic","Ocarina of Time|Zelda Ocarina of Time|اوكارينا;Tony Hawk's Pro Skater 2|توني هوك 2;Tony Hawk's Pro Skater 3|توني هوك 3;GTA IV|GTA 4;GTA V|GTA 5;GTA III|GTA 3;SoulCalibur|سول كاليبر;Super Mario Galaxy|ماريو جالاكسي;Super Mario Galaxy 2|جالاكسي 2;Breath of the Wild|زيلدا بريث;Tears of the Kingdom|تيرز اوف ذا كنغدم;Red Dead Redemption 2|RDR2|ريد ديد 2;Super Mario Odyssey|ماريو اوديسي;Metroid Prime|مترويد برايم;Perfect Dark|بيرفكت دارك;Halo Combat Evolved|Halo|هيلو;Half-Life|هاف لايف;Half-Life 2|هاف لايف 2;Elden Ring|الدن رينغ;Uncharted 2|انشارتد 2;Resident Evil 4|رزدنت ايفل 4;Baldur's Gate 3|بالدورز غيت;Metal Gear Solid 2|متل جير 2;Tekken 3|تيكن 3;Mass Effect 2|ماس افكت 2")
# ---------- story
clue(G,"القصة","من القصة اعرف اللعبة (1)","""
صياد وحوش يدوّر على ابنته بالتبني سيري = The Witcher 3|ويتشر 3|ويتشر
إله حرب سابق وابنه ينثرون رماد الأم من أعلى قمة = God of War|غود اوف وار|قود اوف وار
مهرب يعبر أمريكا الموبوءة ويا بنت عندها مناعة = The Last of Us|لاست اوف اس|ذا لاست اوف اس
خارج عن القانون بعصابة فان دير ليند يمرض بالسل = Red Dead Redemption 2|RDR2|ريد ديد 2|ريد ديد
ثلاثة مجرمين بمدينة لوس سانتوس = GTA V|GTA 5|جي تي اي 5
فارس يصحى بعد مئة سنة حتى ينقذ مملكة هايرول = Breath of the Wild|زيلدا|Zelda
ساقط من برنامج فضائي يحارب تحالف الكوفينانت = Halo|هيلو
عالم فيزياء يقاتل بعتلة بعد تجربة فاشلة = Half-Life|هاف لايف
شينوبي بذراع صناعية يحمي سيده الصغير = Sekiro|سيكيرو
فارس صغير يستكشف مملكة حشرات تحت الأرض = Hollow Knight|هولو نايت
""")
clue(G,"القصة","من القصة اعرف اللعبة (2)","""
ساعي بريد يصحى بصحراء موهافي بعد رصاصة برأسه = Fallout New Vegas|New Vegas|فول اوت
مدينة تحت البحر اسمها رابتشر = BioShock|بيوشوك
شرطي يرجع لقرية إسبانية حتى ينقذ بنت الرئيس = Resident Evil 4|رزدنت ايفل 4|RE4
ابن إله العالم السفلي يحاول يهرب من بيت أبوه = Hades|هيديس
أخين يهربون من سجن ويدورون كنز القرصان هنري أفري = Uncharted 4|انشارتد 4|انشارتد
ساموراي يحارب الغزو المغولي بجزيرة تسوشيما = Ghost of Tsushima|تسوشيما
صيادة بعالم تحكمه آلات على شكل حيوانات = Horizon Zero Dawn|هورايزن
مرتزق برأسه شريحة بيها روح مغني متمرد = Cyberpunk 2077|سايبربنك
قائد فضائي اسمه شيبرد ينقذ المجرة من الريبرز = Mass Effect|ماس افكت
جندي اسمه سنيك يتسلل لقاعدة شادو موسيس = Metal Gear Solid|متل جير
""")
clue(G,"الشخصيات","منو هذي الشخصية؟","""
بطل God of War = كريتوس|Kratos
بنت لها مناعة بلعبة The Last of Us = إيلي|Ellie
بطل Red Dead Redemption 2 = آرثر مورغان|Arthur Morgan|آرثر
بطلة Tomb Raider = لارا كروفت|Lara Croft|لارا
صائد الكنوز بطل Uncharted = نيثان دريك|Nathan Drake|دريك|ناثان
بطل Halo بالبدلة الخضراء = ماستر تشيف|Master Chief
البطل الأخضر اللي الناس تسميه غلط زيلدا = لينك|Link
بطل The Witcher = غيرالت|Geralt|جيرالت
القنفذ الأزرق السريع = سونيك|Sonic
بطلة GTA VI ويا جيسون = لوسيا|Lucia
""")
clue(G,"الشخصيات","الأشرار: منو؟","""
العدو الأشهر لماريو = باوزر|Bowser
شرير Final Fantasy VII بالسيف الطويل = سيفيروث|Sephiroth
مجنون Far Cry 3 صاحب جملة تعريف الجنون = فاس|Vaas
شرير Resident Evil بالنظارة السوداء = ويسكر|Wesker
الذكاء الصناعي الشرير بلعبة Portal = غلادوس|GLaDOS
شرير Metal Gear Solid 3 وأبو الصواعق = فولغين|Volgin
عدو Sonic العالم الأصلع = إيغمان|Eggman|روبوتنيك|Robotnik
أمير الشر بسلسلة Diablo = ديابلو|Diablo
أبو الآلهة اللي قتله كريتوس بالجزء الثالث = زيوس|Zeus
ملك Outworld بلعبة Mortal Kombat = شاو كان|Shao Kahn
""")
clue(G,"الشركات","منو طوّر اللعبة؟","""
GTA = روكستار|Rockstar
The Last of Us = نوتي دوغ|Naughty Dog
Elden Ring = فروم سوفتوير|FromSoftware|فروم
The Witcher 3 = سي دي بروجكت|CD Projekt|CD Projekt Red
Minecraft = موجانغ|Mojang
Counter-Strike 2 = فالف|Valve
Halo الأصلية = بنجي|Bungie
Baldur's Gate 3 = لاريان|Larian
Resident Evil = كابكوم|Capcom
Fortnite = إيبك|Epic|Epic Games
""")
