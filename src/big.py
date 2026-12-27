# Large encyclopedic sets built from fact tables. "question=answer|alias"
def chunks(cat,sec,title,text,n=10):
    rows=[r for r in text.strip().split("\n")]
    parts=[rows[i:i+n] for i in range(0,len(rows),n)]
    for i,p in enumerate(parts):
        clue(cat,sec,f"{title} ({i+1})" if len(parts)>1 else title,"\n".join(p))
def table(cat,sec,title,q,text):
    out=[]
    for r in text.strip().split("\n"):
        k,v=r.split("=",1); out.append(f"{q.format(k.strip())}={v.strip()}")
    chunks(cat,sec,title,"\n".join(out))

BR="البرازيل|Brazil";GE="ألمانيا|Germany";IT="إيطاليا|Italy";AR="الأرجنتين|Argentina";FR="فرنسا|France";UR="أوروغواي|Uruguay";EN="إنكلترا|England|انجلترا";ES="إسبانيا|Spain"
table(F,"موسوعة كأس العالم","بطل كأس العالم","بطل كأس العالم {}",f"""
1930={UR}
1934={IT}
1938={IT}
1950={UR}
1954={GE}
1958={BR}
1962={BR}
1966={EN}
1970={BR}
1974={GE}
1978={AR}
1982={IT}
1986={AR}
1990={GE}
1994={BR}
1998={FR}
2002={BR}
2006={IT}
2010={ES}
2014={GE}
2018={FR}
2022={AR}
2026={ES}
""")
table(F,"موسوعة كأس العالم","مستضيف كأس العالم","الدولة المستضيفة لمونديال {}","""
1930=أوروغواي|Uruguay
1934=إيطاليا|Italy
1938=فرنسا|France
1950=البرازيل|Brazil
1954=سويسرا|Switzerland
1958=السويد|Sweden
1962=تشيلي|Chile
1966=إنكلترا|England|انجلترا
1970=المكسيك|Mexico
1974=ألمانيا|Germany
1978=الأرجنتين|Argentina
1982=إسبانيا|Spain
1986=المكسيك|Mexico
1990=إيطاليا|Italy
1994=أمريكا|USA|الولايات المتحدة
1998=فرنسا|France
2006=ألمانيا|Germany
2010=جنوب أفريقيا|South Africa
2014=البرازيل|Brazil
2018=روسيا|Russia
""")
RM="ريال مدريد|Real Madrid";BA="برشلونة|Barcelona";BY="بايرن ميونخ|Bayern|بايرن";LI="ليفربول|Liverpool";MI="ميلان|AC Milan|Milan";IN="إنتر ميلان|Inter|انتر";MU="مانشستر يونايتد|Manchester United|يونايتد";CH="تشيلسي|Chelsea";PSG="باريس سان جيرمان|PSG|باريس"
table(F,"موسوعة دوري الأبطال","بطل دوري الأبطال","بطل نهائي دوري الأبطال {}",f"""
1999={MU}
2000={RM}
2001={BY}
2002={RM}
2003={MI}
2004=بورتو|Porto
2005={LI}
2006={BA}
2007={MI}
2008={MU}
2009={BA}
2010={IN}
2011={BA}
2012={CH}
2013={BY}
2014={RM}
2015={BA}
2016={RM}
2017={RM}
2018={RM}
2019={LI}
2020={BY}
2021={CH}
2022={RM}
2023=مانشستر سيتي|Manchester City|سيتي
2024={RM}
2025={PSG}
2026={PSG}
""")
table(F,"موسوعة النجوم","الكرة الذهبية حسب السنة","الفائز بالكرة الذهبية {}","""
1998=زيدان|Zidane
1999=ريفالدو|Rivaldo
2000=فيغو|Figo
2001=أوين|Owen
2002=رونالدو|Ronaldo|الظاهرة
2003=نيدفيد|Nedved
2004=شيفتشينكو|Shevchenko
2005=رونالدينيو|Ronaldinho
2006=كانافارو|Cannavaro
2007=كاكا|Kaka
2008=كريستيانو رونالدو|Ronaldo|رونالدو
2009=ميسي|Messi
2013=كريستيانو رونالدو|Ronaldo|رونالدو
2018=مودريتش|Modric
2019=ميسي|Messi
2022=بنزيما|Benzema
2023=ميسي|Messi
2024=رودري|Rodri
2025=ديمبيلي|Dembele
2016=كريستيانو رونالدو|Ronaldo|رونالدو
""")
table(F,"موسوعة المنتخبات","بطل أمم أوروبا","بطل يورو {}","""
1960=الاتحاد السوفيتي|USSR|السوفيت
1964=إسبانيا|Spain
1968=إيطاليا|Italy
1972=ألمانيا|Germany
1976=تشيكوسلوفاكيا|Czechoslovakia
1980=ألمانيا|Germany
1984=فرنسا|France
1988=هولندا|Netherlands
1992=الدنمارك|Denmark
1996=ألمانيا|Germany
2000=فرنسا|France
2004=اليونان|Greece
2008=إسبانيا|Spain
2012=إسبانيا|Spain
2016=البرتغال|Portugal
2020=إيطاليا|Italy
2024=إسبانيا|Spain
1956=لا توجد|لاتوجد|ماكو
""".replace("1956=لا توجد|لاتوجد|ماكو\n",""))

# ---------- games
table(G,"سنوات الإصدار","سنة صدور اللعبة","بأي سنة صدرت {}؟","""
Super Mario Bros.=1985
The Legend of Zelda=1986
Street Fighter II=1991
Sonic the Hedgehog=1991
Doom=1993
Tomb Raider=1996
Resident Evil=1996
Final Fantasy VII=1997
Metal Gear Solid=1998
Half-Life=1998
Zelda Ocarina of Time=1998
Silent Hill=1999
GTA III=2001
Halo Combat Evolved=2001
Max Payne=2001
GTA Vice City=2002
GTA San Andreas=2004
Half-Life 2=2004
World of Warcraft=2004
God of War الأولى=2005
Resident Evil 4 الأصلية=2005
BioShock=2007
Portal=2007
Assassin's Creed الأولى=2007
GTA IV=2008
Uncharted 2=2009
Red Dead Redemption الأولى=2010
Skyrim=2011
Portal 2=2011
Dark Souls=2011
The Last of Us=2013
Bloodborne=2015
Overwatch=2016
Uncharted 4=2016
Hollow Knight=2017
Fortnite=2017
God of War (نسخة كريتوس وأتريوس)=2018
Sekiro=2019
Cyberpunk 2077=2020
Baldur's Gate 3 الكاملة=2023
""")
table(G,"الشركات","منو المطور؟","منو طوّر {}؟","""
God of War=سانتا مونيكا|Santa Monica|Santa Monica Studio
Uncharted=نوتي دوغ|Naughty Dog
Halo Infinite=343|343 Industries
Gears of War 1=إيبك|Epic|Epic Games
Skyrim=بيثيسدا|Bethesda
BioShock=2K Boston|Irrational|Irrational Games|2K
Metal Gear Solid=كونامي|Konami
Final Fantasy=سكوير إنكس|Square Enix|Square|سكوير
Tekken=بانداي نامكو|Namco|Bandai Namco|نامكو
Assassin's Creed=يوبي سوفت|Ubisoft
Ghost of Tsushima=ساكر بنش|Sucker Punch
Horizon Zero Dawn=غوريلا|Guerrilla|Guerrilla Games
Spider-Man (2018)=إنسومنياك|Insomniac
Hades=سوبرجاينت|Supergiant
Hollow Knight=تيم تشيري|Team Cherry
Stardew Valley=ConcernedApe|Eric Barone|إريك بارون
Death Stranding=كوجيما|Kojima Productions|Kojima
Alan Wake=ريميدي|Remedy
It Takes Two=هيزلايت|Hazelight
Clair Obscur=ساندفال|Sandfall
""")
table(G,"الإضافات","الإضافة لأي لعبة؟","إضافة «{}» تابعة لأي لعبة؟","""
Blood and Wine=The Witcher 3|ويتشر 3|ويتشر
Hearts of Stone=The Witcher 3|ويتشر 3|ويتشر
Shadow of the Erdtree=Elden Ring|الدن رينغ
Phantom Liberty=Cyberpunk 2077|Cyberpunk|سايبربنك
The Old Hunters=Bloodborne|بلودبورن
Left Behind=The Last of Us|لاست اوف اس
Undead Nightmare=Red Dead Redemption|RDR|ريد ديد
The Ballad of Gay Tony=GTA IV|GTA 4|جي تي اي 4
The Lost and Damned=GTA IV|GTA 4|جي تي اي 4
Dawnguard=Skyrim|سكايرم
Dragonborn=Skyrim|سكايرم
Burial at Sea=BioShock Infinite|بيوشوك انفنت
Freedom Cry=Assassin's Creed IV Black Flag|Black Flag|AC4|بلاك فلاغ
Artorias of the Abyss=Dark Souls|دارك سولز
The Ringed City=Dark Souls III|دارك سولز 3
Iki Island=Ghost of Tsushima|تسوشيما
The Frozen Wilds=Horizon Zero Dawn|هورايزن
Lord of Destruction=Diablo II|ديابلو 2
Brood War=StarCraft|ستاركرافت
Wrath of the Lich King=World of Warcraft|WoW|وورلد اوف ووركرافت
""")
table(G,"الأجهزة","سنوات الأجهزة","بأي سنة صدر {} أول مرة؟","""
Atari 2600=1977
Game Boy=1989
Sega Mega Drive=1988
Super Famicom=1990
PlayStation=1994
Nintendo 64=1996
Dreamcast=1998
PlayStation 2=2000
Xbox=2001
GameCube=2001
Nintendo DS=2004
PSP=2004
Xbox 360=2005
Wii=2006
PlayStation 3=2006
PlayStation 4=2013
Xbox One=2013
Nintendo Switch=2017
Xbox Series X=2020
Nintendo Switch 2=2025
""")
chunks(G,"الأجهزة","خمّن الجهاز","""
أشهر جهاز محمول بالأبيض والأسود من نينتندو = Game Boy|غيم بوي|قيم بوي
آخر جهاز منزلي من سيغا = Dreamcast|دريم كاست
جهاز بشاشتين وقلم = Nintendo DS|DS
جهاز اشتهر بيد تحكم بالحركة سنة 2006 = Wii|وي
أكثر جهاز منزلي مبيعاً بالتاريخ = PlayStation 2|PS2|بلايستيشن 2|سوني 2
أول جهاز من مايكروسوفت = Xbox|اكس بوكس
أول جهاز محمول من سوني = PSP
يد التحكم مالته بيها شاشة كبيرة قبل السويتش = Wii U|وي يو
جهاز منزلي ومحمول سوا صدر 2017 = Nintendo Switch|Switch|سويتش
يد التحكم مالته اسمها DualSense = PlayStation 5|PS5|بلايستيشن 5
يد التحكم مالته إلها ثلاث مقابض = Nintendo 64|N64
جهاز Valve المحمول = Steam Deck|ستيم ديك
""")
chunks(G,"القصة","من القصة اعرف اللعبة (4)","""
تصحى بمختبر يديره ذكاء صناعي يوعدك بالكيك = Portal|بورتال
محارب إسبرطي يقتل آلهة الأولمب انتقاماً = God of War|غود اوف وار
كابتن برايس وفرقته ضد إرهابيين عالميين = Modern Warfare|Call of Duty|كول اوف ديوتي
رجل يدوّر على منو قتل عائلته بنيويورك الثلجية ويحچي بأسلوب أفلام النوار = Max Payne|ماكس بين
كاتب روايات تختفي زوجته ومخطوطته تتحقق بالظلام = Alan Wake|الان ويك
مغامر يدوّر على مدينة الدورادو بأول جزء = Uncharted|انشارتد
محقق فقد ذاكرته بمدينة ريفاشول = Disco Elysium|ديسكو اليسيوم
بنت تتسلق جبل وتواجه نفسها = Celeste|سيليست
قبطان قرصان اسمه إدوارد كينواي = Black Flag|Assassin's Creed IV|بلاك فلاغ
عميلة فضائية تنزل لكوكب زيبس = Metroid|مترويد
""")
chunks(G,"الشخصيات","منو هذي الشخصية؟ (3)","""
زعيم عصابة آرثر مورغان = داتش|Dutch
أم أتريوس المتوفاة = فاي|Faye
صديق CJ اللي خانه بـ San Andreas = بيغ سموك|Big Smoke
الرأس المقطوع الحكيم ويا كريتوس = ميمير|Mimir
الساحرة حبيبة غيرالت صاحبة اللون البنفسجي = ينيفر|Yennefer
أخو نيثان دريك = سام|Sam
الرجل الأصلع بطل Hitman = العميل 47|Agent 47|47
أميرة مملكة الفطر = بيتش|Peach|الأميرة بيتش
الثعلب صديق سونيك بذيلين = تيلز|Tails
المرشد الروبوت بلعبة Portal 2 = ويتلي|Wheatley
""")
chunks(G,"ثقافة عامة","ثقافة الألعاب","""
الشركة اليابانية اللي بدت بصناعة ورق اللعب = نينتندو|Nintendo
مخترع لعبة Tetris = أليكسي باجيتنوف|Pajitnov|باجيتنوف|أليكسي
مصمم ماريو وزيلدا = مياموتو|Miyamoto|شيغيرو
صانع سلسلة Metal Gear = كوجيما|Kojima|هيديو
رئيس FromSoftware ومخرج Dark Souls = ميازاكي|Miyazaki
البلد اللي انصنعت بيه Tetris = الاتحاد السوفيتي|روسيا|USSR
اختصار ألعاب تقمص الأدوار = RPG
اختصار ألعاب التصويب من منظور الشخص الأول = FPS
متجر ألعاب الحاسوب التابع لفالف = ستيم|Steam
اسم ماريو الأول قبل ما ينسمى ماريو = جمبمان|Jumpman
""")
chunks(G,"ثقافة عامة","مصطلحات اللاعبين","""
اختصار المحتوى الإضافي القابل للتنزيل = DLC
الشخصية اللي ما يتحكم بيها لاعب = NPC
العدو القوي بنهاية المرحلة = Boss|بوس|زعيم
التأخير بالاتصال = Lag|لاغ|Ping|بنك
نوع ألعاب البقاء لآخر لاعب = Battle Royale|باتل رويال
إنهاء اللعبة بأسرع وقت ممكن = Speedrun|سبيد ران
تكرار المهام لجمع الموارد = Grinding|Farming|تختيم|فارم
الخطأ البرمجي باللعبة = Bug|Glitch|بق|قلتش|باغ
البقاء بمكان وانتظار الخصوم = Camping|تخييم|كامبنغ
لعبة من فريق صغير مستقل = Indie|اندي
""")
