# Ranked Top 10: order matters, higher rank = more points. Checked 2026-12-28.
def rank(cat,title,items,note):
    P.append({"c":cat,"s":"توب 10 بالنقاط","t":title,"h":note,"k":"rank","a":[x.split("|") for x in items.split(";")]})
rank(F,"🏆 هدافي دوري الأبطال","كريستيانو رونالدو|Cristiano Ronaldo|رونالدو;ميسي|Messi;ليفاندوفسكي|Lewandowski;بنزيما|Benzema;مبابي|Mbappe;راؤول|Raul;هالاند|Haaland;هاري كين|Kane|كين;توماس مولر|Muller|مولر;فان نيستلروي|Van Nistelrooy|نيستلروي","حسب الأهداف، لغاية كانون الأول 2026")
rank(F,"🏆 أكثر الأندية تتويجاً بالأبطال","ريال مدريد|Real Madrid;ميلان|AC Milan|Milan;بايرن ميونخ|Bayern|بايرن;ليفربول|Liverpool;برشلونة|Barcelona;أياكس|Ajax;إنتر ميلان|Inter|انتر;مانشستر يونايتد|Manchester United|يونايتد","حسب عدد الألقاب")
rank(F,"🏆 أكثر المنتخبات تتويجاً بالمونديال","البرازيل|Brazil;ألمانيا|Germany;إيطاليا|Italy;الأرجنتين|Argentina;فرنسا|France;أوروغواي|Uruguay;إسبانيا|Spain;إنكلترا|England","حسب عدد الألقاب")
rank(G,"🏆 الألعاب الأكثر مبيعاً","Minecraft|ماينكرافت;GTA V|GTA 5;Red Dead Redemption 2|RDR2|ريد ديد 2;Wii Sports|وي سبورتس;Mario Kart 8|Mario Kart 8 Deluxe|ماريو كارت 8|ماريو كارت;PUBG|ببجي|بوبجي;Terraria|تيراريا;Skyrim|سكايرم;The Witcher 3|ويتشر 3|ويتشر;Human Fall Flat|هيومن فول فلات","حسب المبيعات (بدون جمع نسخ Tetris)")
rank(G,"🏆 الأجهزة الأكثر مبيعاً","PlayStation 2|PS2|بلايستيشن 2;Nintendo Switch|Switch|سويتش;Nintendo DS|DS;Game Boy|قيم بوي;PlayStation 4|PS4|بلايستيشن 4;PlayStation|PS1|بلايستيشن 1;Wii|وي;PlayStation 5|PS5|بلايستيشن 5;PlayStation 3|PS3|بلايستيشن 3;Xbox 360|اكس بوكس 360","حسب عدد الأجهزة المباعة")
FAME="ترتيب الشهرة تقديري: الأشهر نقاطه أكثر"
rank(G,"⭐ أشهر شخصيات الألعاب","ماريو|Mario;سونيك|Sonic;بيكاتشو|Pikachu;لارا كروفت|Lara Croft|لارا;كريتوس|Kratos;لينك|Link;ماستر تشيف|Master Chief;باك مان|Pac-Man;غيرالت|Geralt;آرثر مورغان|Arthur Morgan|آرثر",FAME)
rank(G,"⭐ أشهر سلاسل الألعاب","Mario|Super Mario|ماريو;Pokemon|بوكيمون;Call of Duty|كول اوف ديوتي;GTA|Grand Theft Auto|جاتا;FIFA|فيفا|EA FC;The Legend of Zelda|Zelda|زيلدا;Assassin's Creed|اساسن كريد;Resident Evil|رزدنت ايفل;God of War|غود اوف وار;Sonic|سونيك",FAME)
rank(F,"⭐ أشهر أساطير الكرة","ميسي|Messi;كريستيانو رونالدو|Cristiano Ronaldo|رونالدو;بيليه|Pele;مارادونا|Maradona;زيدان|Zidane;رونالدينيو|Ronaldinho;رونالدو الظاهرة|Ronaldo Nazario|الظاهرة;كرويف|Cruyff;بيكهام|Beckham;نيمار|Neymar",FAME)
