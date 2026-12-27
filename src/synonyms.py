# Each line: names that mean the same thing. Never put an ambiguous name (e.g. "رونالدو") here.
SYN = """
إنكلترا|إنجلترا|انقلترا|England
أمريكا|الولايات المتحدة|الولايات المتحدة الأمريكية|امريكا|USA|United States|America
ألمانيا|المانيا|Germany
إيطاليا|ايطاليا|Italy
إسبانيا|اسبانيا|أسبانيا|Spain
فرنسا|France
البرازيل|برازيل|Brazil
الأرجنتين|ارجنتين|Argentina
أوروغواي|أورغواي|الأوروغواي|اوروجواي|Uruguay
هولندا|Netherlands|Holland
البرتغال|برتغال|Portugal
السعودية|المملكة العربية السعودية|Saudi Arabia|Saudi
الإمارات|الامارات العربية المتحدة|UAE|Emirates
كوريا الجنوبية|كوريا|South Korea|Korea
الاتحاد السوفيتي|الاتحاد السوفياتي|السوفيت|USSR|Soviet Union
المغرب|Morocco
العراق|Iraq
اليابان|Japan
المجر|هنغاريا|Hungary
تشيكوسلوفاكيا|Czechoslovakia
اسكتلندا|إسكتلندا|سكوتلندا|Scotland
ريال مدريد|الريال|الملكي|Real Madrid
برشلونة|برشلونه|البارسا|البرسا|Barcelona|Barca
بايرن ميونخ|بايرن|بايرن ميونيخ|البايرن|Bayern|Bayern Munich
ميلان|إيه سي ميلان|اي سي ميلان|AC Milan|Milan
إنتر ميلان|انتر|الإنتر|انترميلان|Inter|Inter Milan
مانشستر يونايتد|مان يونايتد|اليونايتد|يونايتد|Manchester United|Man United|Man Utd
مانشستر سيتي|مان سيتي|السيتي|سيتي|Manchester City|Man City
باريس سان جيرمان|باريس|بي اس جي|PSG|Paris Saint Germain
يوفنتوس|اليوفي|جوفنتوس|Juventus|Juve
ليفربول|Liverpool
تشيلسي|تشلسي|Chelsea
أرسنال|ارسنال|آرسنال|Arsenal
دورتموند|بوروسيا دورتموند|Dortmund|Borussia Dortmund
أتلتيكو مدريد|اتلتيكو|Atletico Madrid|Atletico
توتنهام|توتنهام هوتسبير|السبيرز|Tottenham|Spurs
ميسي|ليونيل ميسي|Messi|Lionel Messi
كريستيانو رونالدو|كريستيانو|رونالدو البرتغالي|CR7|Cristiano Ronaldo|Cristiano
رونالدو الظاهرة|الظاهرة|رونالدو البرازيلي|R9|Ronaldo Nazario
محمد صلاح|صلاح|مو صلاح|Salah|Mohamed Salah
زيدان|زين الدين زيدان|Zidane
مارادونا|دييغو مارادونا|Maradona
بيليه|Pele
مبابي|امبابي|كيليان مبابي|Mbappe
هالاند|ايرلينغ هالاند|Haaland
مودريتش|لوكا مودريتش|Modric
ليفاندوفسكي|ليفا|روبرت ليفاندوفسكي|Lewandowski
بنزيما|كريم بنزيما|Benzema
مورينيو|جوزيه مورينيو|Mourinho
غوارديولا|بيب|بيب غوارديولا|Guardiola|Pep
أنشيلوتي|كارلو أنشيلوتي|Ancelotti
GTA V|GTA 5|جي تي اي 5|قراند 5|حرامي السيارات 5|Grand Theft Auto V
GTA IV|GTA 4|جي تي اي 4|قراند 4|Grand Theft Auto IV
GTA VI|GTA 6|جي تي اي 6|قراند 6|Grand Theft Auto VI
San Andreas|GTA San Andreas|سان اندرياس|قراند سان اندرياس
The Witcher 3|ويتشر 3|ويتشر|ذا ويتشر|The Witcher|Witcher
The Last of Us|ذا لاست اوف اس|لاست اوف اس|لاست اوف أس|TLOU
Red Dead Redemption 2|RDR2|ريد ديد 2|ريد ديد ريدمبشن 2
Elden Ring|الدن رينغ|إلدن رينج|ايلدن رنج
God of War|غود اوف وار|قود اوف وار|جود اوف وار|إله الحرب
Minecraft|ماينكرافت|ماين كرافت
PlayStation 2|PS2|بلايستيشن 2|بلي ستيشن 2|سوني 2
PlayStation 5|PS5|بلايستيشن 5|بلي ستيشن 5|سوني 5
Nintendo|نينتندو|ننتندو
Sony|سوني|PlayStation|بلايستيشن
Microsoft|مايكروسوفت|Xbox|اكس بوكس
Rockstar|روكستار|روك ستار|Rockstar Games
Naughty Dog|نوتي دوغ|نوتي دوج
FromSoftware|فروم سوفتوير|From Software
Ubisoft|يوبي سوفت|يوبيسوفت
Capcom|كابكوم
Valve|فالف
كريتوس|Kratos
غيرالت|جيرالت|قيرالت|Geralt
"""
GROUPS = [line.split("|") for line in SYN.strip().split("\n")]
