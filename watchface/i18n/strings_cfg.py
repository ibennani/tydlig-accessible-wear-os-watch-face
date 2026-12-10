# Texts for the watch face editor (Customize), per language. Added in 1.0.9.
# generate.py writes them to res/values[-xx]/strings.xml. Order of fields:
CFG_FIELDS = """cfg_date cfg_week cfg_steps cfg_battery cfg_heart cfg_weather cfg_24h
cfg_color col_sun col_white col_yellow col_cyan col_green col_pink col_orange
cfg_aod aod_normal aod_dim aod_bright
cfg_ring ring_smooth ring_tick ring_off""".split()

C = {}
C["en"] = ["Show date", "Show week number", "Show steps", "Show battery", "Show heart rate", "Show weather", "24-hour clock",
 "Color", "Follows the sun", "White", "Yellow", "Turquoise", "Green", "Pink", "Orange",
 "Always-on brightness", "Normal", "Dimmed (saves battery)", "Bright",
 "Seconds ring", "Smooth", "Ticking (saves battery)", "Off"]
C["sv"] = ["Visa datum", "Visa veckonummer", "Visa steg", "Visa batteri", "Visa puls", "Visa väder", "24-timmarsklocka",
 "Färg", "Följer solen", "Vit", "Gul", "Turkos", "Grön", "Rosa", "Orange",
 "Ljusstyrka i always-on", "Normal", "Dämpad (sparar batteri)", "Ljus",
 "Sekundring", "Glidande", "Tickande (sparar batteri)", "Av"]
C["ar"] = ["إظهار التاريخ", "إظهار رقم الأسبوع", "إظهار الخطوات", "إظهار البطارية", "إظهار نبض القلب", "إظهار الطقس", "نظام 24 ساعة",
 "اللون", "يتبع الشمس", "أبيض", "أصفر", "فيروزي", "أخضر", "وردي", "برتقالي",
 "سطوع الشاشة الدائمة", "عادي", "خافت (يوفر البطارية)", "ساطع",
 "حلقة الثواني", "سلسة", "متقطعة (توفر البطارية)", "إيقاف"]
C["bg"] = ["Показване на датата", "Показване на номера на седмицата", "Показване на стъпките", "Показване на батерията", "Показване на пулса", "Показване на времето", "24-часов формат",
 "Цвят", "Следва слънцето", "Бял", "Жълт", "Тюркоазен", "Зелен", "Розов", "Оранжев",
 "Яркост при постоянен дисплей", "Нормална", "Приглушена (пести батерия)", "Ярка",
 "Пръстен за секундите", "Плавен", "Тиктакащ (пести батерия)", "Изключен"]
C["bs"] = ["Prikaži datum", "Prikaži broj sedmice", "Prikaži korake", "Prikaži bateriju", "Prikaži puls", "Prikaži vrijeme", "24-satni prikaz",
 "Boja", "Prati sunce", "Bijela", "Žuta", "Tirkizna", "Zelena", "Roza", "Narandžasta",
 "Svjetlina stalnog prikaza", "Normalna", "Prigušena (štedi bateriju)", "Svijetla",
 "Prsten sekundi", "Gladak", "Otkucaji (štedi bateriju)", "Isključeno"]
C["ca"] = ["Mostra la data", "Mostra el número de setmana", "Mostra els passos", "Mostra la bateria", "Mostra el pols", "Mostra el temps", "Rellotge de 24 hores",
 "Color", "Segueix el sol", "Blanc", "Groc", "Turquesa", "Verd", "Rosa", "Taronja",
 "Brillantor de la pantalla sempre activa", "Normal", "Atenuada (estalvia bateria)", "Brillant",
 "Anell de segons", "Suau", "A salts (estalvia bateria)", "Desactivat"]
C["cs"] = ["Zobrazit datum", "Zobrazit číslo týdne", "Zobrazit kroky", "Zobrazit baterii", "Zobrazit tep", "Zobrazit počasí", "24hodinový formát",
 "Barva", "Podle slunce", "Bílá", "Žlutá", "Tyrkysová", "Zelená", "Růžová", "Oranžová",
 "Jas stále zapnutého displeje", "Normální", "Ztlumený (šetří baterii)", "Jasný",
 "Kruh sekund", "Plynulý", "Tikající (šetří baterii)", "Vypnuto"]
C["da"] = ["Vis dato", "Vis ugenummer", "Vis skridt", "Vis batteri", "Vis puls", "Vis vejr", "24-timers ur",
 "Farve", "Følger solen", "Hvid", "Gul", "Turkis", "Grøn", "Lyserød", "Orange",
 "Lysstyrke for altid tændt", "Normal", "Dæmpet (sparer batteri)", "Lys",
 "Sekundring", "Glidende", "Tikkende (sparer batteri)", "Fra"]
C["de"] = ["Datum anzeigen", "Kalenderwoche anzeigen", "Schritte anzeigen", "Akku anzeigen", "Puls anzeigen", "Wetter anzeigen", "24-Stunden-Format",
 "Farbe", "Folgt der Sonne", "Weiß", "Gelb", "Türkis", "Grün", "Rosa", "Orange",
 "Helligkeit im Always-on-Modus", "Normal", "Gedimmt (spart Akku)", "Hell",
 "Sekundenring", "Gleitend", "Tickend (spart Akku)", "Aus"]
C["el"] = ["Εμφάνιση ημερομηνίας", "Εμφάνιση αριθμού εβδομάδας", "Εμφάνιση βημάτων", "Εμφάνιση μπαταρίας", "Εμφάνιση παλμών", "Εμφάνιση καιρού", "24ωρη μορφή",
 "Χρώμα", "Ακολουθεί τον ήλιο", "Λευκό", "Κίτρινο", "Τιρκουάζ", "Πράσινο", "Ροζ", "Πορτοκαλί",
 "Φωτεινότητα μόνιμης οθόνης", "Κανονική", "Χαμηλή (εξοικονομεί μπαταρία)", "Υψηλή",
 "Δακτύλιος δευτερολέπτων", "Ομαλός", "Με χτύπους (εξοικονομεί μπαταρία)", "Ανενεργός"]
C["es"] = ["Mostrar fecha", "Mostrar número de semana", "Mostrar pasos", "Mostrar batería", "Mostrar pulso", "Mostrar tiempo", "Reloj de 24 horas",
 "Color", "Sigue al sol", "Blanco", "Amarillo", "Turquesa", "Verde", "Rosa", "Naranja",
 "Brillo de pantalla siempre activa", "Normal", "Atenuado (ahorra batería)", "Brillante",
 "Anillo de segundos", "Suave", "A saltos (ahorra batería)", "Desactivado"]
C["et"] = ["Näita kuupäeva", "Näita nädala numbrit", "Näita samme", "Näita akut", "Näita pulssi", "Näita ilma", "24-tunnine kell",
 "Värv", "Järgib päikest", "Valge", "Kollane", "Türkiis", "Roheline", "Roosa", "Oranž",
 "Alati sees ekraani heledus", "Tavaline", "Hämardatud (säästab akut)", "Hele",
 "Sekundirõngas", "Sujuv", "Tiksuv (säästab akut)", "Väljas"]
C["fi"] = ["Näytä päivämäärä", "Näytä viikkonumero", "Näytä askeleet", "Näytä akku", "Näytä syke", "Näytä sää", "24 tunnin kello",
 "Väri", "Seuraa aurinkoa", "Valkoinen", "Keltainen", "Turkoosi", "Vihreä", "Vaaleanpunainen", "Oranssi",
 "Aina päällä -näytön kirkkaus", "Normaali", "Himmennetty (säästää akkua)", "Kirkas",
 "Sekuntirengas", "Liukuva", "Tikittävä (säästää akkua)", "Pois"]
C["fr"] = ["Afficher la date", "Afficher le numéro de semaine", "Afficher les pas", "Afficher la batterie", "Afficher le pouls", "Afficher la météo", "Format 24 heures",
 "Couleur", "Suit le soleil", "Blanc", "Jaune", "Turquoise", "Vert", "Rose", "Orange",
 "Luminosité de l’écran toujours actif", "Normale", "Atténuée (économise la batterie)", "Vive",
 "Anneau des secondes", "Fluide", "Saccadé (économise la batterie)", "Désactivé"]
C["ga"] = ["Taispeáin an dáta", "Taispeáin uimhir na seachtaine", "Taispeáin céimeanna", "Taispeáin an ceallra", "Taispeáin ráta croí", "Taispeáin an aimsir", "Clog 24 uair",
 "Dath", "Leanann an ghrian", "Bán", "Buí", "Turcaid", "Glas", "Bándearg", "Oráiste",
 "Gile an taispeáint i gcónaí", "Gnáth", "Maolaithe (sábhálann ceallra)", "Geal",
 "Fáinne soicindí", "Réidh", "Ag ticeáil (sábhálann ceallra)", "As"]
C["hr"] = ["Prikaži datum", "Prikaži broj tjedna", "Prikaži korake", "Prikaži bateriju", "Prikaži puls", "Prikaži vrijeme", "24-satni prikaz",
 "Boja", "Prati sunce", "Bijela", "Žuta", "Tirkizna", "Zelena", "Ružičasta", "Narančasta",
 "Svjetlina stalnog prikaza", "Normalna", "Prigušena (štedi bateriju)", "Svijetla",
 "Prsten sekundi", "Gladak", "Otkucaji (štedi bateriju)", "Isključeno"]
C["hu"] = ["Dátum megjelenítése", "Hét számának megjelenítése", "Lépések megjelenítése", "Akkumulátor megjelenítése", "Pulzus megjelenítése", "Időjárás megjelenítése", "24 órás formátum",
 "Szín", "Követi a napot", "Fehér", "Sárga", "Türkiz", "Zöld", "Rózsaszín", "Narancs",
 "Mindig bekapcsolt kijelző fényereje", "Normál", "Tompított (kíméli az akkut)", "Világos",
 "Másodperc-gyűrű", "Folyamatos", "Ugró (kíméli az akkut)", "Ki"]
C["is"] = ["Sýna dagsetningu", "Sýna vikunúmer", "Sýna skref", "Sýna rafhlöðu", "Sýna púls", "Sýna veður", "24 tíma klukka",
 "Litur", "Fylgir sólinni", "Hvítur", "Gulur", "Grænblár", "Grænn", "Bleikur", "Appelsínugulur",
 "Birta alltaf-á-skjás", "Venjuleg", "Dempuð (sparar rafhlöðu)", "Björt",
 "Sekúnduhringur", "Mjúkur", "Tifandi (sparar rafhlöðu)", "Slökkt"]
C["it"] = ["Mostra data", "Mostra numero settimana", "Mostra passi", "Mostra batteria", "Mostra battito", "Mostra meteo", "Formato 24 ore",
 "Colore", "Segue il sole", "Bianco", "Giallo", "Turchese", "Verde", "Rosa", "Arancione",
 "Luminosità schermo sempre attivo", "Normale", "Attenuata (risparmia batteria)", "Alta",
 "Anello dei secondi", "Fluido", "A scatti (risparmia batteria)", "Disattivato"]
C["ja"] = ["日付を表示", "週番号を表示", "歩数を表示", "バッテリーを表示", "心拍数を表示", "天気を表示", "24時間表示",
 "色", "太陽に合わせる", "白", "黄", "ターコイズ", "緑", "ピンク", "オレンジ",
 "常時表示の明るさ", "標準", "暗め（バッテリー節約）", "明るめ",
 "秒リング", "なめらか", "刻み（バッテリー節約）", "オフ"]
C["ko"] = ["날짜 표시", "주 번호 표시", "걸음 수 표시", "배터리 표시", "심박수 표시", "날씨 표시", "24시간제",
 "색상", "태양 따라가기", "흰색", "노란색", "청록색", "초록색", "분홍색", "주황색",
 "AOD 밝기", "보통", "어둡게(배터리 절약)", "밝게",
 "초 링", "부드럽게", "틱(배터리 절약)", "끄기"]
C["lt"] = ["Rodyti datą", "Rodyti savaitės numerį", "Rodyti žingsnius", "Rodyti bateriją", "Rodyti pulsą", "Rodyti orus", "24 valandų laikrodis",
 "Spalva", "Seka saulę", "Balta", "Geltona", "Turkio", "Žalia", "Rožinė", "Oranžinė",
 "Visada įjungto ekrano ryškumas", "Įprastas", "Pritemdytas (taupo bateriją)", "Ryškus",
 "Sekundžių žiedas", "Sklandus", "Tiksintis (taupo bateriją)", "Išjungta"]
C["lv"] = ["Rādīt datumu", "Rādīt nedēļas numuru", "Rādīt soļus", "Rādīt akumulatoru", "Rādīt pulsu", "Rādīt laikapstākļus", "24 stundu pulkstenis",
 "Krāsa", "Seko saulei", "Balta", "Dzeltena", "Tirkīza", "Zaļa", "Rozā", "Oranža",
 "Vienmēr ieslēgta ekrāna spilgtums", "Parasts", "Aptumšots (taupa akumulatoru)", "Spilgts",
 "Sekunžu gredzens", "Plūstošs", "Tikšķošs (taupa akumulatoru)", "Izslēgts"]
C["mk"] = ["Прикажи датум", "Прикажи број на недела", "Прикажи чекори", "Прикажи батерија", "Прикажи пулс", "Прикажи време", "24-часовен формат",
 "Боја", "Го следи сонцето", "Бела", "Жолта", "Тиркизна", "Зелена", "Розова", "Портокалова",
 "Осветленост на секогаш вклучен екран", "Нормална", "Пригушена (штеди батерија)", "Светла",
 "Прстен за секунди", "Мазен", "Чукачки (штеди батерија)", "Исклучено"]
C["mt"] = ["Uri d-data", "Uri n-numru tal-ġimgħa", "Uri l-passi", "Uri l-batterija", "Uri r-rata tal-qalb", "Uri t-temp", "Arloġġ ta’ 24 siegħa",
 "Kulur", "Isegwi x-xemx", "Abjad", "Isfar", "Turkważ", "Aħdar", "Roża", "Oranġjo",
 "Dawl tal-iskrin dejjem mixgħul", "Normali", "Imċajpar (jiffranka l-batterija)", "Qawwi",
 "Ċirku tas-sekondi", "Bla waqfien", "Bit-tektik (jiffranka l-batterija)", "Mitfi"]
C["nb"] = ["Vis dato", "Vis ukenummer", "Vis skritt", "Vis batteri", "Vis puls", "Vis vær", "24-timersklokke",
 "Farge", "Følger solen", "Hvit", "Gul", "Turkis", "Grønn", "Rosa", "Oransje",
 "Lysstyrke for alltid på", "Normal", "Dempet (sparer batteri)", "Lys",
 "Sekundring", "Glidende", "Tikkende (sparer batteri)", "Av"]
C["nl"] = ["Datum tonen", "Weeknummer tonen", "Stappen tonen", "Batterij tonen", "Hartslag tonen", "Weer tonen", "24-uursklok",
 "Kleur", "Volgt de zon", "Wit", "Geel", "Turquoise", "Groen", "Roze", "Oranje",
 "Helderheid altijd-aan-scherm", "Normaal", "Gedimd (spaart batterij)", "Helder",
 "Secondenring", "Vloeiend", "Tikkend (spaart batterij)", "Uit"]
C["pl"] = ["Pokaż datę", "Pokaż numer tygodnia", "Pokaż kroki", "Pokaż baterię", "Pokaż tętno", "Pokaż pogodę", "Zegar 24-godzinny",
 "Kolor", "Podąża za słońcem", "Biały", "Żółty", "Turkusowy", "Zielony", "Różowy", "Pomarańczowy",
 "Jasność ekranu zawsze włączonego", "Normalna", "Przyciemniona (oszczędza baterię)", "Jasna",
 "Pierścień sekund", "Płynny", "Skokowy (oszczędza baterię)", "Wyłączony"]
C["pt"] = ["Mostrar data", "Mostrar número da semana", "Mostrar passos", "Mostrar bateria", "Mostrar frequência cardíaca", "Mostrar tempo", "Relógio de 24 horas",
 "Cor", "Segue o sol", "Branco", "Amarelo", "Turquesa", "Verde", "Rosa", "Laranja",
 "Brilho do ecrã sempre ligado", "Normal", "Escurecido (poupa bateria)", "Claro",
 "Anel dos segundos", "Suave", "Aos saltos (poupa bateria)", "Desligado"]
C["ro"] = ["Afișează data", "Afișează numărul săptămânii", "Afișează pașii", "Afișează bateria", "Afișează pulsul", "Afișează vremea", "Format de 24 de ore",
 "Culoare", "Urmează soarele", "Alb", "Galben", "Turcoaz", "Verde", "Roz", "Portocaliu",
 "Luminozitatea ecranului mereu activ", "Normală", "Redusă (economisește bateria)", "Ridicată",
 "Inelul secundelor", "Fluid", "Sacadat (economisește bateria)", "Dezactivat"]
C["ru"] = ["Показывать дату", "Показывать номер недели", "Показывать шаги", "Показывать заряд", "Показывать пульс", "Показывать погоду", "24-часовой формат",
 "Цвет", "Следует за солнцем", "Белый", "Жёлтый", "Бирюзовый", "Зелёный", "Розовый", "Оранжевый",
 "Яркость постоянного экрана", "Обычная", "Приглушённая (экономит заряд)", "Яркая",
 "Кольцо секунд", "Плавное", "Тикающее (экономит заряд)", "Выкл."]
C["sk"] = ["Zobraziť dátum", "Zobraziť číslo týždňa", "Zobraziť kroky", "Zobraziť batériu", "Zobraziť tep", "Zobraziť počasie", "24-hodinový formát",
 "Farba", "Podľa slnka", "Biela", "Žltá", "Tyrkysová", "Zelená", "Ružová", "Oranžová",
 "Jas vždy zapnutého displeja", "Normálny", "Stlmený (šetrí batériu)", "Jasný",
 "Kruh sekúnd", "Plynulý", "Tikajúci (šetrí batériu)", "Vypnuté"]
C["sl"] = ["Prikaži datum", "Prikaži številko tedna", "Prikaži korake", "Prikaži baterijo", "Prikaži srčni utrip", "Prikaži vreme", "24-urni prikaz",
 "Barva", "Sledi soncu", "Bela", "Rumena", "Turkizna", "Zelena", "Rožnata", "Oranžna",
 "Svetlost vedno vklopljenega zaslona", "Običajna", "Zatemnjena (varčuje z baterijo)", "Svetla",
 "Obroč sekund", "Gladek", "Tiktakajoč (varčuje z baterijo)", "Izklopljeno"]
C["sq"] = ["Shfaq datën", "Shfaq numrin e javës", "Shfaq hapat", "Shfaq baterinë", "Shfaq pulsin", "Shfaq motin", "Ora 24-orëshe",
 "Ngjyra", "Ndjek diellin", "E bardhë", "E verdhë", "Bruz", "E gjelbër", "Rozë", "Portokalli",
 "Ndriçimi i ekranit gjithmonë aktiv", "Normal", "I zbehur (kursen baterinë)", "I ndritshëm",
 "Unaza e sekondave", "E butë", "Me tik-tak (kursen baterinë)", "Joaktive"]
C["sr"] = ["Прикажи датум", "Прикажи број недеље", "Прикажи кораке", "Прикажи батерију", "Прикажи пулс", "Прикажи време", "24-часовни приказ",
 "Боја", "Прати сунце", "Бела", "Жута", "Тиркизна", "Зелена", "Розе", "Наранџаста",
 "Осветљеност увек укљученог екрана", "Нормална", "Пригушена (штеди батерију)", "Светла",
 "Прстен секунди", "Гладак", "Откуцаји (штеди батерију)", "Искључено"]
C["tr"] = ["Tarihi göster", "Hafta numarasını göster", "Adımları göster", "Pili göster", "Nabzı göster", "Hava durumunu göster", "24 saat biçimi",
 "Renk", "Güneşi izler", "Beyaz", "Sarı", "Turkuaz", "Yeşil", "Pembe", "Turuncu",
 "Her zaman açık ekran parlaklığı", "Normal", "Kısık (pil tasarrufu)", "Parlak",
 "Saniye halkası", "Akıcı", "Tik tak (pil tasarrufu)", "Kapalı"]
C["uk"] = ["Показувати дату", "Показувати номер тижня", "Показувати кроки", "Показувати заряд", "Показувати пульс", "Показувати погоду", "24-годинний формат",
 "Колір", "Слідує за сонцем", "Білий", "Жовтий", "Бірюзовий", "Зелений", "Рожевий", "Помаранчевий",
 "Яскравість постійного екрана", "Звичайна", "Приглушена (економить заряд)", "Яскрава",
 "Кільце секунд", "Плавне", "Цокаюче (економить заряд)", "Вимк."]
C["zh"] = ["显示日期", "显示周数", "显示步数", "显示电量", "显示心率", "显示天气", "24 小时制",
 "颜色", "跟随太阳", "白色", "黄色", "青绿色", "绿色", "粉色", "橙色",
 "息屏显示亮度", "正常", "调暗（省电）", "调亮",
 "秒环", "平滑", "跳动（省电）", "关闭"]

# Added later in 1.0.9.
C["zh-Hant"] = ["顯示日期", "顯示週數", "顯示步數", "顯示電量", "顯示心率", "顯示天氣", "24 小時制",
 "顏色", "跟隨太陽", "白色", "黃色", "青綠色", "綠色", "粉紅色", "橘色",
 "螢幕常亮亮度", "正常", "調暗（省電）", "調亮",
 "秒環", "平滑", "跳動（省電）", "關閉"]
C["pt-BR"] = ["Mostrar data", "Mostrar número da semana", "Mostrar passos", "Mostrar bateria", "Mostrar batimentos", "Mostrar clima", "Relógio de 24 horas",
 "Cor", "Segue o sol", "Branco", "Amarelo", "Turquesa", "Verde", "Rosa", "Laranja",
 "Brilho da tela sempre ativa", "Normal", "Escurecido (economiza bateria)", "Claro",
 "Anel dos segundos", "Suave", "Aos saltos (economiza bateria)", "Desligado"]
C["hi"] = ["तारीख दिखाएं", "सप्ताह संख्या दिखाएं", "कदम दिखाएं", "बैटरी दिखाएं", "हृदय गति दिखाएं", "मौसम दिखाएं", "24-घंटे की घड़ी",
 "रंग", "सूरज के साथ बदले", "सफ़ेद", "पीला", "फ़िरोज़ी", "हरा", "गुलाबी", "नारंगी",
 "ऑलवेज़-ऑन चमक", "सामान्य", "धीमी (बैटरी बचाती है)", "तेज़",
 "सेकंड रिंग", "सहज", "टिक-टिक (बैटरी बचाती है)", "बंद"]
C["id"] = ["Tampilkan tanggal", "Tampilkan nomor minggu", "Tampilkan langkah", "Tampilkan baterai", "Tampilkan detak jantung", "Tampilkan cuaca", "Jam 24 jam",
 "Warna", "Mengikuti matahari", "Putih", "Kuning", "Toska", "Hijau", "Merah muda", "Oranye",
 "Kecerahan layar selalu aktif", "Normal", "Redup (hemat baterai)", "Terang",
 "Cincin detik", "Halus", "Berdetak (hemat baterai)", "Mati"]
C["th"] = ["แสดงวันที่", "แสดงเลขสัปดาห์", "แสดงก้าว", "แสดงแบตเตอรี่", "แสดงชีพจร", "แสดงสภาพอากาศ", "นาฬิกา 24 ชั่วโมง",
 "สี", "ตามดวงอาทิตย์", "ขาว", "เหลือง", "ฟ้าอมเขียว", "เขียว", "ชมพู", "ส้ม",
 "ความสว่างหน้าจอเปิดตลอด", "ปกติ", "หรี่ (ประหยัดแบตเตอรี่)", "สว่าง",
 "วงแหวนวินาที", "ลื่นไหล", "เดินทีละวินาที (ประหยัดแบตเตอรี่)", "ปิด"]
C["vi"] = ["Hiện ngày", "Hiện số tuần", "Hiện số bước", "Hiện pin", "Hiện nhịp tim", "Hiện thời tiết", "Đồng hồ 24 giờ",
 "Màu", "Theo mặt trời", "Trắng", "Vàng", "Xanh ngọc", "Xanh lá", "Hồng", "Cam",
 "Độ sáng màn hình luôn bật", "Bình thường", "Tối hơn (tiết kiệm pin)", "Sáng",
 "Vòng giây", "Mượt", "Nhảy từng giây (tiết kiệm pin)", "Tắt"]
C["he"] = ["הצגת תאריך", "הצגת מספר שבוע", "הצגת צעדים", "הצגת סוללה", "הצגת דופק", "הצגת מזג אוויר", "שעון 24 שעות",
 "צבע", "עוקב אחרי השמש", "לבן", "צהוב", "טורקיז", "ירוק", "ורוד", "כתום",
 "בהירות תצוגה תמידית", "רגילה", "מעומעמת (חוסך סוללה)", "בהירה",
 "טבעת שניות", "רציפה", "מתקתקת (חוסך סוללה)", "כבויה"]
C["ms"] = ["Tunjukkan tarikh", "Tunjukkan nombor minggu", "Tunjukkan langkah", "Tunjukkan bateri", "Tunjukkan kadar jantung", "Tunjukkan cuaca", "Jam 24 jam",
 "Warna", "Mengikut matahari", "Putih", "Kuning", "Firus", "Hijau", "Merah jambu", "Oren",
 "Kecerahan paparan sentiasa hidup", "Biasa", "Malap (jimat bateri)", "Terang",
 "Gelang saat", "Lancar", "Berdetik (jimat bateri)", "Mati"]

for k, v in C.items():
    assert len(v) == len(CFG_FIELDS), (k, len(v))
