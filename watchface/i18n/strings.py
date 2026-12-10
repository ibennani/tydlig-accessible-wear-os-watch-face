# Watch face texts per language. generate.py turns this file, plus date data
# from CLDR (dates.json), into res/raw-*/watchface.xml and res/values-*/strings.xml.
#
# Fields, in order:
#  week            label above the date, %s = week number
#  steps_today     label under the step count
#  battery         label under the battery percentage (keep it short: it sits inside the ring)
#  heart_rate      label under the heart rate
#  goal_reached    TalkBack suffix after the steps sentence
#  low             TalkBack suffix after the battery sentence
#  sun, clear, partly_cloudy, cloudy, rain, snow, sleet, thunderstorm, fog, unknown_weather
#                  weather words read by TalkBack
#  cfg_seconds, cfg_ring, cfg_sparkle
#                  (cfg_ring and the other editor texts added in 1.0.9 come from strings_cfg.py)
#                  names of the options in the watch face editor
#  sr_date         TalkBack: weekday, day, month, week (generate.py may reorder for some languages)
#  sr_battery      TalkBack: percent, suffix
#  sr_tap_time     TalkBack: hour, minute
#  sr_tap_seconds  TalkBack
#  sr_steps        TalkBack: steps, goal, suffix
#  sr_tap_heart_rate  TalkBack: bpm
#  sr_tap_weather  TalkBack: degrees, weather word
#  sr_tap_weather_missing  TalkBack

FIELDS = """week steps_today battery heart_rate goal_reached low
sun clear partly_cloudy cloudy rain snow sleet thunderstorm fog unknown_weather
cfg_seconds cfg_ring cfg_sparkle
sr_date sr_battery sr_tap_time sr_tap_seconds sr_steps sr_tap_heart_rate sr_tap_weather sr_tap_weather_missing""".split()

L = {}

L["en"] = ["Week %s", "steps today", "battery", "heart rate", ", goal reached", ", low",
 "sun", "clear", "partly cloudy", "cloudy", "rain", "snow", "sleet", "thunderstorm", "fog", "unknown weather",
 "Show seconds", "Show seconds ring", "Sparkle (animated)",
 "%s %s %s, week %s", "battery %s percent%s", "%s:%s, opens alarm", "Seconds, opens timer",
 "%s steps of %s%s", "heart rate %s beats per minute, tap to measure", "%s degrees, %s, opens weather",
 "weather unavailable, opens weather"]

L["sv"] = ["Vecka %s", "steg idag", "batteri", "puls", ", målet nått", ", lågt",
 "sol", "klart", "halvklart", "molnigt", "regn", "snö", "snöblandat", "åska", "dimma", "okänt väder",
 "Visa sekunder", "Visa sekundring", "Gnista (animerad)",
 "%s %s %s, vecka %s", "batteri %s procent%s", "%s:%s, öppnar alarm", "Sekunder, öppnar timer",
 "%s steg av %s%s", "puls %s slag per minut, tryck för att mäta", "%s grader, %s, öppnar väder",
 "väder saknas, öppnar väder"]

L["ar"] = ["الأسبوع %s", "خطوات اليوم", "البطارية", "نبض القلب", "، تم بلوغ الهدف", "، منخفضة",
 "مشمس", "صافٍ", "غائم جزئيًا", "غائم", "مطر", "ثلج", "مطر وثلج", "عاصفة رعدية", "ضباب", "الطقس غير معروف",
 "إظهار الثواني", "إظهار حلقة الثواني", "بريق (متحرك)",
 "%s %s %s، الأسبوع %s", "البطارية %s بالمئة%s", "%s:%s، يفتح المنبّه", "الثواني، يفتح المؤقّت",
 "%s خطوة من %s%s", "نبض القلب %s نبضة في الدقيقة، انقر للقياس", "%s درجة، %s، يفتح الطقس",
 "الطقس غير متوفر، يفتح الطقس"]

L["bg"] = ["Седмица %s", "крачки днес", "батерия", "пулс", ", целта е постигната", ", ниска",
 "слънчево", "ясно", "разкъсана облачност", "облачно", "дъжд", "сняг", "суграшица", "гръмотевична буря", "мъгла", "неизвестно време",
 "Показване на секунди", "Показване на пръстен за секунди", "Искра (анимирана)",
 "%s %s %s, седмица %s", "батерия %s процента%s", "%s:%s, отваря будилника", "Секунди, отваря таймера",
 "%s крачки от %s%s", "пулс %s удара в минута, докоснете за измерване", "%s градуса, %s, отваря времето",
 "няма данни за времето, отваря времето"]

L["bs"] = ["Sedmica %s", "koraci danas", "baterija", "puls", ", cilj dostignut", ", slaba",
 "sunčano", "vedro", "djelimično oblačno", "oblačno", "kiša", "snijeg", "susnježica", "grmljavina", "magla", "nepoznato vrijeme",
 "Prikaži sekunde", "Prikaži prsten sekundi", "Iskra (animirana)",
 "%s %s %s, sedmica %s", "baterija %s posto%s", "%s:%s, otvara alarm", "Sekunde, otvara tajmer",
 "%s koraka od %s%s", "puls %s otkucaja u minuti, dodirnite za mjerenje", "%s stepeni, %s, otvara vrijeme",
 "vrijeme nije dostupno, otvara vrijeme"]

L["ca"] = ["Setmana %s", "passos avui", "bateria", "pulsacions", ", objectiu assolit", ", baixa",
 "sol", "serè", "parcialment ennuvolat", "ennuvolat", "pluja", "neu", "aiguaneu", "tempesta", "boira", "temps desconegut",
 "Mostra els segons", "Mostra l'anell dels segons", "Espurna (animada)",
 "%s %s %s, setmana %s", "bateria %s per cent%s", "%s:%s, obre les alarmes", "Segons, obre el temporitzador",
 "%s passos de %s%s", "pulsacions %s per minut, toca per mesurar", "%s graus, %s, obre el temps",
 "temps no disponible, obre el temps"]

L["cs"] = ["Týden %s", "kroky dnes", "baterie", "tep", ", cíl splněn", ", nízká",
 "slunečno", "jasno", "polojasno", "zataženo", "déšť", "sníh", "déšť se sněhem", "bouřka", "mlha", "neznámé počasí",
 "Zobrazit sekundy", "Zobrazit prstenec sekund", "Jiskra (animovaná)",
 "%s %s %s, týden %s", "baterie %s procent%s", "%s:%s, otevře budík", "Sekundy, otevře časovač",
 "%s kroků z %s%s", "tep %s úderů za minutu, klepnutím změříte", "%s stupňů, %s, otevře počasí",
 "počasí není k dispozici, otevře počasí"]

L["da"] = ["Uge %s", "skridt i dag", "batteri", "puls", ", mål nået", ", lavt",
 "sol", "klart", "delvis skyet", "overskyet", "regn", "sne", "slud", "torden", "tåge", "ukendt vejr",
 "Vis sekunder", "Vis sekundring", "Gnist (animeret)",
 "%s %s %s, uge %s", "batteri %s procent%s", "%s:%s, åbner alarm", "Sekunder, åbner timer",
 "%s skridt af %s%s", "puls %s slag i minuttet, tryk for at måle", "%s grader, %s, åbner vejr",
 "vejr ikke tilgængeligt, åbner vejr"]

L["de"] = ["Woche %s", "Schritte heute", "Akku", "Puls", ", Ziel erreicht", ", niedrig",
 "sonnig", "klar", "teilweise bewölkt", "bewölkt", "Regen", "Schnee", "Schneeregen", "Gewitter", "Nebel", "unbekanntes Wetter",
 "Sekunden anzeigen", "Sekundenring anzeigen", "Funkeln (animiert)",
 "%s %s %s, Woche %s", "Akku %s Prozent%s", "%s:%s, öffnet Wecker", "Sekunden, öffnet Timer",
 "%s Schritte von %s%s", "Puls %s Schläge pro Minute, zum Messen tippen", "%s Grad, %s, öffnet Wetter",
 "Wetter nicht verfügbar, öffnet Wetter"]

L["el"] = ["Εβδομάδα %s", "βήματα σήμερα", "μπαταρία", "παλμοί", ", ο στόχος επιτεύχθηκε", ", χαμηλή",
 "ηλιοφάνεια", "αίθριος", "λίγα σύννεφα", "συννεφιά", "βροχή", "χιόνι", "χιονόνερο", "καταιγίδα", "ομίχλη", "άγνωστος καιρός",
 "Εμφάνιση δευτερολέπτων", "Εμφάνιση δακτυλίου δευτερολέπτων", "Λάμψη (κινούμενη)",
 "%s %s %s, εβδομάδα %s", "μπαταρία %s τοις εκατό%s", "%s:%s, ανοίγει το ξυπνητήρι", "Δευτερόλεπτα, ανοίγει το χρονόμετρο",
 "%s βήματα από %s%s", "παλμοί %s ανά λεπτό, πατήστε για μέτρηση", "%s βαθμοί, %s, ανοίγει τον καιρό",
 "ο καιρός δεν είναι διαθέσιμος, ανοίγει τον καιρό"]

L["es"] = ["Semana %s", "pasos hoy", "batería", "pulso", ", objetivo cumplido", ", baja",
 "sol", "despejado", "parcialmente nublado", "nublado", "lluvia", "nieve", "aguanieve", "tormenta", "niebla", "tiempo desconocido",
 "Mostrar segundos", "Mostrar anillo de segundos", "Destello (animado)",
 "%s %s %s, semana %s", "batería %s por ciento%s", "%s:%s, abre alarmas", "Segundos, abre el temporizador",
 "%s pasos de %s%s", "pulso %s latidos por minuto, toca para medir", "%s grados, %s, abre el tiempo",
 "tiempo no disponible, abre el tiempo"]

L["et"] = ["Nädal %s", "sammud täna", "aku", "pulss", ", eesmärk täidetud", ", madal",
 "päike", "selge", "vahelduv pilvisus", "pilvine", "vihm", "lumi", "lörts", "äike", "udu", "tundmatu ilm",
 "Näita sekundeid", "Näita sekundirõngast", "Säde (animeeritud)",
 "%s %s %s, nädal %s", "aku %s protsenti%s", "%s:%s, avab äratuse", "Sekundid, avab taimeri",
 "%s sammu %s-st%s", "pulss %s lööki minutis, puuduta mõõtmiseks", "%s kraadi, %s, avab ilma",
 "ilm pole saadaval, avab ilma"]

L["fi"] = ["Viikko %s", "askeleet tänään", "akku", "syke", ", tavoite saavutettu", ", vähissä",
 "aurinkoista", "selkeää", "puolipilvistä", "pilvistä", "sadetta", "lunta", "räntää", "ukkosta", "sumua", "tuntematon sää",
 "Näytä sekunnit", "Näytä sekuntirengas", "Kipinä (animoitu)",
 "%s %s %s, viikko %s", "akku %s prosenttia%s", "%s:%s, avaa hälytykset", "Sekunnit, avaa ajastimen",
 "%s askelta / %s%s", "syke %s lyöntiä minuutissa, mittaa napauttamalla", "%s astetta, %s, avaa sään",
 "säätietoja ei ole, avaa sään"]

L["fr"] = ["Semaine %s", "pas aujourd'hui", "batterie", "pouls", ", objectif atteint", ", faible",
 "soleil", "dégagé", "partiellement nuageux", "nuageux", "pluie", "neige", "neige fondue", "orage", "brouillard", "météo inconnue",
 "Afficher les secondes", "Afficher l'anneau des secondes", "Étincelle (animée)",
 "%s %s %s, semaine %s", "batterie %s pour cent%s", "%s:%s, ouvre les alarmes", "Secondes, ouvre le minuteur",
 "%s pas sur %s%s", "pouls %s battements par minute, touchez pour mesurer", "%s degrés, %s, ouvre la météo",
 "météo indisponible, ouvre la météo"]

L["ga"] = ["Seachtain %s", "céimeanna inniu", "ceallra", "ráta croí", ", sprioc bainte amach", ", íseal",
 "grian", "glan", "scamallach go páirteach", "scamallach", "báisteach", "sneachta", "flichshneachta", "stoirm thoirní", "ceo", "aimsir anaithnid",
 "Taispeáin soicindí", "Taispeáin fáinne na soicindí", "Drithle (beochan)",
 "%s %s %s, seachtain %s", "ceallra %s faoin gcéad%s", "%s:%s, osclaíonn aláram", "Soicindí, osclaíonn amadóir",
 "%s céim as %s%s", "ráta croí %s buille sa nóiméad, tapáil chun tomhas", "%s céim, %s, osclaíonn aimsir",
 "níl aimsir ar fáil, osclaíonn aimsir"]

L["hr"] = ["Tjedan %s", "koraci danas", "baterija", "puls", ", cilj postignut", ", slaba",
 "sunčano", "vedro", "djelomično oblačno", "oblačno", "kiša", "snijeg", "susnježica", "grmljavina", "magla", "nepoznato vrijeme",
 "Prikaži sekunde", "Prikaži prsten sekundi", "Iskra (animirana)",
 "%s %s %s, tjedan %s", "baterija %s posto%s", "%s:%s, otvara alarm", "Sekunde, otvara mjerač vremena",
 "%s koraka od %s%s", "puls %s otkucaja u minuti, dodirnite za mjerenje", "%s stupnjeva, %s, otvara vrijeme",
 "vrijeme nije dostupno, otvara vrijeme"]

L["hu"] = ["%s. hét", "lépés ma", "akku", "pulzus", ", cél teljesítve", ", alacsony",
 "napos", "derült", "részben felhős", "felhős", "eső", "hó", "havas eső", "zivatar", "köd", "ismeretlen időjárás",
 "Másodpercek megjelenítése", "Másodpercgyűrű megjelenítése", "Szikra (animált)",
 "%s %s., %s, %s. hét", "akkumulátor %s százalék%s", "%s:%s, megnyitja az ébresztőt", "Másodpercek, megnyitja az időzítőt",
 "%s lépés a %s-ből%s", "pulzus %s ütés percenként, koppintson a méréshez", "%s fok, %s, megnyitja az időjárást",
 "nincs időjárásadat, megnyitja az időjárást"]

L["is"] = ["Vika %s", "skref í dag", "rafhlaða", "púls", ", markmiði náð", ", lág",
 "sól", "heiðskírt", "hálfskýjað", "skýjað", "rigning", "snjór", "slydda", "þrumuveður", "þoka", "óþekkt veður",
 "Sýna sekúndur", "Sýna sekúnduhring", "Neisti (hreyfður)",
 "%s %s %s, vika %s", "rafhlaða %s prósent%s", "%s:%s, opnar vekjara", "Sekúndur, opnar tímamæli",
 "%s skref af %s%s", "púls %s slög á mínútu, ýttu til að mæla", "%s gráður, %s, opnar veður",
 "veður ekki tiltækt, opnar veður"]

L["it"] = ["Settimana %s", "passi oggi", "batteria", "battito", ", obiettivo raggiunto", ", bassa",
 "sole", "sereno", "parzialmente nuvoloso", "nuvoloso", "pioggia", "neve", "nevischio", "temporale", "nebbia", "meteo sconosciuto",
 "Mostra i secondi", "Mostra l'anello dei secondi", "Scintilla (animata)",
 "%s %s %s, settimana %s", "batteria %s per cento%s", "%s:%s, apre le sveglie", "Secondi, apre il timer",
 "%s passi su %s%s", "battito %s al minuto, tocca per misurare", "%s gradi, %s, apre il meteo",
 "meteo non disponibile, apre il meteo"]

L["ja"] = ["第%s週", "今日の歩数", "電池", "心拍数", "、目標達成", "、残量わずか",
 "晴れ", "快晴", "晴れ時々曇り", "曇り", "雨", "雪", "みぞれ", "雷雨", "霧", "天気不明",
 "秒を表示", "秒リングを表示", "きらめき（アニメーション）",
 "%s%s日 %s、第%s週", "電池 %s パーセント%s", "%s:%s、アラームを開く", "秒、タイマーを開く",
 "%s歩、目標%s歩%s", "心拍数 毎分%s回、タップして測定", "%s度、%s、天気を開く",
 "天気情報なし、天気を開く"]

L["ko"] = ["%s주차", "오늘 걸음 수", "배터리", "심박수", ", 목표 달성", ", 부족",
 "맑음", "맑음", "구름 조금", "흐림", "비", "눈", "진눈깨비", "뇌우", "안개", "알 수 없는 날씨",
 "초 표시", "초 링 표시", "반짝임(애니메이션)",
 "%s %s일 %s, %s주차", "배터리 %s퍼센트%s", "%s:%s, 알람 열기", "초, 타이머 열기",
 "%s걸음, 목표 %s걸음%s", "심박수 분당 %s회, 탭하여 측정", "%s도, %s, 날씨 열기",
 "날씨 정보 없음, 날씨 열기"]

L["lt"] = ["Savaitė %s", "žingsniai šiandien", "baterija", "pulsas", ", tikslas pasiektas", ", senka",
 "saulėta", "giedra", "mažai debesuota", "debesuota", "lietus", "sniegas", "šlapdriba", "perkūnija", "rūkas", "nežinomi orai",
 "Rodyti sekundes", "Rodyti sekundžių žiedą", "Kibirkštis (animuota)",
 "%s, %s %s d., savaitė %s", "baterija %s procentų%s", "%s:%s, atidaro žadintuvą", "Sekundės, atidaro laikmatį",
 "%s žingsnių iš %s%s", "pulsas %s dūžių per minutę, palieskite, kad išmatuotumėte", "%s laipsnių, %s, atidaro orus",
 "orų duomenų nėra, atidaro orus"]

L["lv"] = ["Nedēļa %s", "soļi šodien", "baterija", "pulss", ", mērķis sasniegts", ", zems",
 "saulains", "skaidrs", "daļēji mākoņains", "mākoņains", "lietus", "sniegs", "slapjš sniegs", "pērkona negaiss", "migla", "nezināmi laikapstākļi",
 "Rādīt sekundes", "Rādīt sekunžu gredzenu", "Dzirkstele (animēta)",
 "%s %s %s, nedēļa %s", "akumulators %s procenti%s", "%s:%s, atver modinātāju", "Sekundes, atver taimeri",
 "%s soļi no %s%s", "pulss %s sitieni minūtē, pieskarieties, lai mērītu", "%s grādi, %s, atver laikapstākļus",
 "laikapstākļi nav pieejami, atver laikapstākļus"]

L["mk"] = ["Недела %s", "чекори денес", "батерија", "пулс", ", целта е постигната", ", слаба",
 "сончево", "ведро", "делумно облачно", "облачно", "дожд", "снег", "лапавица", "грмотевици", "магла", "непознато време",
 "Прикажи секунди", "Прикажи прстен на секунди", "Искра (анимирана)",
 "%s %s %s, недела %s", "батерија %s проценти%s", "%s:%s, го отвора алармот", "Секунди, го отвора тајмерот",
 "%s чекори од %s%s", "пулс %s отчукувања во минута, допрете за мерење", "%s степени, %s, го отвора времето",
 "времето не е достапно, го отвора времето"]

L["mt"] = ["Ġimgħa %s", "passi llum", "batterija", "polz", ", mira milħuqa", ", baxxa",
 "xemxi", "ċar", "parzjalment imsaħħab", "imsaħħab", "xita", "silġ", "xita bis-silġ", "maltempata bir-ragħad", "ċpar", "temp mhux magħruf",
 "Uri s-sekondi", "Uri ċ-ċirku tas-sekondi", "Xrara (animata)",
 "%s %s %s, ġimgħa %s", "batterija %s fil-mija%s", "%s:%s, jiftaħ l-allarm", "Sekondi, jiftaħ it-tajmer",
 "%s passi minn %s%s", "polz %s taħbita kull minuta, agħfas biex tkejjel", "%s gradi, %s, jiftaħ it-temp",
 "it-temp mhux disponibbli, jiftaħ it-temp"]

L["nb"] = ["Uke %s", "skritt i dag", "batteri", "puls", ", målet nådd", ", lavt",
 "sol", "klart", "delvis skyet", "skyet", "regn", "snø", "sludd", "torden", "tåke", "ukjent vær",
 "Vis sekunder", "Vis sekundring", "Gnist (animert)",
 "%s %s %s, uke %s", "batteri %s prosent%s", "%s:%s, åpner alarm", "Sekunder, åpner nedtelling",
 "%s skritt av %s%s", "puls %s slag per minutt, trykk for å måle", "%s grader, %s, åpner vær",
 "vær ikke tilgjengelig, åpner vær"]

L["nl"] = ["Week %s", "stappen vandaag", "batterij", "hartslag", ", doel gehaald", ", laag",
 "zon", "helder", "half bewolkt", "bewolkt", "regen", "sneeuw", "natte sneeuw", "onweer", "mist", "onbekend weer",
 "Seconden tonen", "Secondenring tonen", "Fonkeling (geanimeerd)",
 "%s %s %s, week %s", "batterij %s procent%s", "%s:%s, opent wekker", "Seconden, opent timer",
 "%s stappen van %s%s", "hartslag %s slagen per minuut, tik om te meten", "%s graden, %s, opent weer",
 "weer niet beschikbaar, opent weer"]

L["pl"] = ["Tydzień %s", "kroki dziś", "bateria", "tętno", ", cel osiągnięty", ", niski poziom",
 "słonecznie", "bezchmurnie", "częściowe zachmurzenie", "pochmurno", "deszcz", "śnieg", "deszcz ze śniegiem", "burza", "mgła", "nieznana pogoda",
 "Pokaż sekundy", "Pokaż pierścień sekund", "Iskra (animowana)",
 "%s %s %s, tydzień %s", "bateria %s procent%s", "%s:%s, otwiera alarmy", "Sekundy, otwiera minutnik",
 "%s kroków z %s%s", "tętno %s uderzeń na minutę, dotknij, aby zmierzyć", "%s stopni, %s, otwiera pogodę",
 "pogoda niedostępna, otwiera pogodę"]

L["pt"] = ["Semana %s", "passos hoje", "bateria", "pulsação", ", meta atingida", ", fraca",
 "sol", "céu limpo", "parcialmente nublado", "nublado", "chuva", "neve", "granizo", "trovoada", "nevoeiro", "tempo desconhecido",
 "Mostrar segundos", "Mostrar anel dos segundos", "Brilho (animado)",
 "%s %s %s, semana %s", "bateria %s por cento%s", "%s:%s, abre os alarmes", "Segundos, abre o temporizador",
 "%s passos de %s%s", "pulsação %s batimentos por minuto, toque para medir", "%s graus, %s, abre o tempo",
 "tempo indisponível, abre o tempo"]

L["ro"] = ["Săptămâna %s", "pași azi", "baterie", "puls", ", obiectiv atins", ", scăzută",
 "soare", "senin", "parțial noros", "noros", "ploaie", "ninsoare", "lapoviță", "furtună", "ceață", "vreme necunoscută",
 "Afișează secundele", "Afișează inelul secundelor", "Scânteie (animată)",
 "%s %s %s, săptămâna %s", "baterie %s la sută%s", "%s:%s, deschide alarmele", "Secunde, deschide cronometrul",
 "%s pași din %s%s", "puls %s bătăi pe minut, atingeți pentru a măsura", "%s grade, %s, deschide vremea",
 "vremea nu este disponibilă, deschide vremea"]

L["ru"] = ["Неделя %s", "шаги сегодня", "батарея", "пульс", ", цель достигнута", ", низкий заряд",
 "солнечно", "ясно", "переменная облачность", "облачно", "дождь", "снег", "мокрый снег", "гроза", "туман", "погода неизвестна",
 "Показывать секунды", "Показывать кольцо секунд", "Искра (анимация)",
 "%s %s %s, неделя %s", "батарея %s процентов%s", "%s:%s, открывает будильник", "Секунды, открывает таймер",
 "%s шагов из %s%s", "пульс %s ударов в минуту, нажмите, чтобы измерить", "%s градусов, %s, открывает погоду",
 "погода недоступна, открывает погоду"]

L["sk"] = ["Týždeň %s", "kroky dnes", "batéria", "tep", ", cieľ splnený", ", nízka",
 "slnečno", "jasno", "polojasno", "zamračené", "dážď", "sneh", "dážď so snehom", "búrka", "hmla", "neznáme počasie",
 "Zobraziť sekundy", "Zobraziť prstenec sekúnd", "Iskra (animovaná)",
 "%s %s %s, týždeň %s", "batéria %s percent%s", "%s:%s, otvorí budík", "Sekundy, otvorí časovač",
 "%s krokov z %s%s", "tep %s úderov za minútu, ťuknutím zmeriate", "%s stupňov, %s, otvorí počasie",
 "počasie nie je k dispozícii, otvorí počasie"]

L["sl"] = ["Teden %s", "koraki danes", "baterija", "utrip", ", cilj dosežen", ", nizka",
 "sončno", "jasno", "delno oblačno", "oblačno", "dež", "sneg", "žled", "nevihta", "megla", "neznano vreme",
 "Prikaži sekunde", "Prikaži obroč sekund", "Iskra (animirana)",
 "%s %s %s, teden %s", "baterija %s odstotkov%s", "%s:%s, odpre budilko", "Sekunde, odpre časovnik",
 "%s korakov od %s%s", "utrip %s udarcev na minuto, tapnite za meritev", "%s stopinj, %s, odpre vreme",
 "vreme ni na voljo, odpre vreme"]

L["sq"] = ["Java %s", "hapa sot", "bateria", "pulsi", ", synimi u arrit", ", e ulët",
 "diell", "kthjellët", "pjesërisht vranët", "vranët", "shi", "borë", "llohë", "stuhi me bubullima", "mjegull", "mot i panjohur",
 "Shfaq sekondat", "Shfaq unazën e sekondave", "Shkëndijë (e animuar)",
 "%s %s %s, java %s", "bateria %s për qind%s", "%s:%s, hap alarmin", "Sekondat, hap kohëmatësin",
 "%s hapa nga %s%s", "pulsi %s rrahje në minutë, prek për të matur", "%s gradë, %s, hap motin",
 "moti nuk është i disponueshëm, hap motin"]

L["sr"] = ["Недеља %s", "кораци данас", "батерија", "пулс", ", циљ достигнут", ", слаба",
 "сунчано", "ведро", "делимично облачно", "облачно", "киша", "снег", "суснежица", "грмљавина", "магла", "непознато време",
 "Прикажи секунде", "Прикажи прстен секунди", "Искра (анимирана)",
 "%s %s %s, недеља %s", "батерија %s процената%s", "%s:%s, отвара аларм", "Секунде, отвара тајмер",
 "%s корака од %s%s", "пулс %s откуцаја у минуту, додирните за мерење", "%s степени, %s, отвара време",
 "време није доступно, отвара време"]

L["tr"] = ["Hafta %s", "bugünkü adım", "pil", "nabız", ", hedefe ulaşıldı", ", düşük",
 "güneşli", "açık", "parçalı bulutlu", "bulutlu", "yağmur", "kar", "karla karışık yağmur", "gök gürültülü fırtına", "sis", "bilinmeyen hava",
 "Saniyeleri göster", "Saniye halkasını göster", "Parıltı (animasyonlu)",
 "%s %s %s, hafta %s", "pil yüzde %s%s", "%s:%s, alarmı açar", "Saniyeler, zamanlayıcıyı açar",
 "%s / %s adım%s", "nabız dakikada %s atım, ölçmek için dokunun", "%s derece, %s, hava durumunu açar",
 "hava durumu yok, hava durumunu açar"]

L["uk"] = ["Тиждень %s", "кроки сьогодні", "батарея", "пульс", ", мету досягнуто", ", низький заряд",
 "сонячно", "ясно", "мінлива хмарність", "хмарно", "дощ", "сніг", "мокрий сніг", "гроза", "туман", "невідома погода",
 "Показувати секунди", "Показувати кільце секунд", "Іскра (анімація)",
 "%s %s %s, тиждень %s", "батарея %s відсотків%s", "%s:%s, відкриває будильник", "Секунди, відкриває таймер",
 "%s кроків із %s%s", "пульс %s ударів за хвилину, торкніться, щоб виміряти", "%s градусів, %s, відкриває погоду",
 "погода недоступна, відкриває погоду"]

L["zh"] = ["第%s周", "今日步数", "电量", "心率", "，已达成目标", "，电量低",
 "晴", "晴朗", "多云间晴", "多云", "雨", "雪", "雨夹雪", "雷雨", "雾", "天气未知",
 "显示秒", "显示秒环", "闪光（动画）",
 "%s%s日 %s，第%s周", "电量百分之%s%s", "%s:%s，打开闹钟", "秒，打开计时器",
 "%s步，目标%s步%s", "心率每分钟%s次，点按即可测量", "%s度，%s，打开天气",
 "无天气信息，打开天气"]

# Added in 1.0.9.
L["zh-Hant"] = ["第%s週", "今日步數", "電量", "心率", "，已達成目標", "，電量低",
 "晴", "晴朗", "晴時多雲", "多雲", "雨", "雪", "雨夾雪", "雷雨", "霧", "天氣不明",
 "顯示秒數", "顯示秒環", "閃光（動畫）",
 "%s%s日 %s，第%s週", "電量百分之%s%s", "%s:%s，開啟鬧鐘", "秒數，開啟計時器",
 "%s步，目標%s步%s", "心率每分鐘%s下，輕觸即可測量", "%s度，%s，開啟天氣",
 "無天氣資訊，開啟天氣"]

L["pt-BR"] = ["Semana %s", "passos hoje", "bateria", "batimentos", ", meta atingida", ", baixa",
 "sol", "céu limpo", "parcialmente nublado", "nublado", "chuva", "neve", "chuva com neve", "trovoada", "neblina", "tempo desconhecido",
 "Mostrar segundos", "Mostrar anel dos segundos", "Brilho (animado)",
 "%s %s %s, semana %s", "bateria %s por cento%s", "%s:%s, abre o alarme", "Segundos, abre o timer",
 "%s passos de %s%s", "frequência cardíaca %s batimentos por minuto, toque para medir", "%s graus, %s, abre o clima",
 "clima indisponível, abre o clima"]

L["hi"] = ["सप्ताह %s", "आज के कदम", "बैटरी", "हृदय गति", ", लक्ष्य पूरा", ", कम",
 "धूप", "साफ़", "आंशिक बादल", "बादल", "बारिश", "बर्फ़", "ओले और बारिश", "आंधी-तूफ़ान", "कोहरा", "मौसम अज्ञात",
 "सेकंड दिखाएं", "सेकंड रिंग दिखाएं", "चमक (एनिमेटेड)",
 "%s %s %s, सप्ताह %s", "बैटरी %s प्रतिशत%s", "%s:%s, अलार्म खोलता है", "सेकंड, टाइमर खोलता है",
 "%s कदम, लक्ष्य %s%s", "हृदय गति %s धड़कन प्रति मिनट, मापने के लिए टैप करें", "%s डिग्री, %s, मौसम खोलता है",
 "मौसम उपलब्ध नहीं, मौसम खोलता है"]

L["id"] = ["Minggu %s", "langkah hari ini", "baterai", "denyut", ", target tercapai", ", lemah",
 "cerah", "cerah", "cerah berawan", "berawan", "hujan", "salju", "hujan es", "badai petir", "kabut", "cuaca tidak diketahui",
 "Tampilkan detik", "Tampilkan cincin detik", "Kilau (animasi)",
 "%s %s %s, minggu %s", "baterai %s persen%s", "%s:%s, membuka alarm", "Detik, membuka timer",
 "%s langkah dari %s%s", "detak jantung %s per menit, ketuk untuk mengukur", "%s derajat, %s, membuka cuaca",
 "cuaca tidak tersedia, membuka cuaca"]

L["th"] = ["สัปดาห์ %s", "ก้าววันนี้", "แบตเตอรี่", "ชีพจร", ", ถึงเป้าหมายแล้ว", ", ต่ำ",
 "แดดจัด", "ท้องฟ้าแจ่มใส", "มีเมฆบางส่วน", "มีเมฆมาก", "ฝน", "หิมะ", "ฝนปนหิมะ", "พายุฝนฟ้าคะนอง", "หมอก", "ไม่ทราบสภาพอากาศ",
 "แสดงวินาที", "แสดงวงแหวนวินาที", "ประกาย (เคลื่อนไหว)",
 "%s %s %s, สัปดาห์ %s", "แบตเตอรี่ %s เปอร์เซ็นต์%s", "%s:%s, เปิดนาฬิกาปลุก", "วินาที, เปิดตัวจับเวลา",
 "%s ก้าว จาก %s%s", "ชีพจร %s ครั้งต่อนาที, แตะเพื่อวัด", "%s องศา, %s, เปิดสภาพอากาศ",
 "ไม่มีข้อมูลสภาพอากาศ, เปิดสภาพอากาศ"]

L["vi"] = ["Tuần %s", "bước hôm nay", "pin", "nhịp tim", ", đã đạt mục tiêu", ", yếu",
 "nắng", "quang đãng", "có mây rải rác", "nhiều mây", "mưa", "tuyết", "mưa tuyết", "dông", "sương mù", "thời tiết không rõ",
 "Hiện giây", "Hiện vòng giây", "Lấp lánh (hoạt ảnh)",
 "%s %s %s, tuần %s", "pin %s phần trăm%s", "%s:%s, mở báo thức", "Giây, mở hẹn giờ",
 "%s bước trên %s%s", "nhịp tim %s nhịp mỗi phút, nhấn để đo", "%s độ, %s, mở thời tiết",
 "không có dữ liệu thời tiết, mở thời tiết"]

L["he"] = ["שבוע %s", "צעדים היום", "סוללה", "דופק", ", היעד הושג", ", נמוכה",
 "שמש", "בהיר", "מעונן חלקית", "מעונן", "גשם", "שלג", "גשם ושלג", "סופת רעמים", "ערפל", "מזג אוויר לא ידוע",
 "הצגת שניות", "הצגת טבעת שניות", "ניצוץ (מונפש)",
 "%s %s %s, שבוע %s", "סוללה %s אחוז%s", "%s:%s, פותח שעון מעורר", "שניות, פותח טיימר",
 "%s צעדים מתוך %s%s", "דופק %s פעימות לדקה, הקש למדידה", "%s מעלות, %s, פותח מזג אוויר",
 "אין נתוני מזג אוויר, פותח מזג אוויר"]

L["ms"] = ["Minggu %s", "langkah hari ini", "bateri", "nadi", ", sasaran dicapai", ", lemah",
 "cerah", "cerah", "separa mendung", "mendung", "hujan", "salji", "hujan salji", "ribut petir", "kabus", "cuaca tidak diketahui",
 "Tunjukkan saat", "Tunjukkan gelang saat", "Kilauan (animasi)",
 "%s %s %s, minggu %s", "bateri %s peratus%s", "%s:%s, buka penggera", "Saat, buka pemasa",
 "%s langkah daripada %s%s", "kadar jantung %s denyutan seminit, ketik untuk mengukur", "%s darjah, %s, buka cuaca",
 "cuaca tidak tersedia, buka cuaca"]

for k, v in L.items():
    assert len(v) == len(FIELDS), (k, len(v))
