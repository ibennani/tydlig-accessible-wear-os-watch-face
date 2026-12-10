# Date line per language: short weekday names (Sunday first, as [DAY_OF_WEEK] 1..7),
# short month names (January first) and the order, from CLDR's
# "weekday, day, abbreviated month" format (Unicode CLDR, as shipped in ICU).
# Where CLDR uses a numeric month in that format (bg, cs, fi, lt, pt, sk),
# the abbreviated month name from the same CLDR data is used instead, so the
# date reads the same way in every language.
# {w} = weekday, {d} = day of month, {m} = month.

D = {}

def add(code, pattern, wd, mo):
    wd = wd.split(","); mo = mo.split(",")
    assert len(wd) == 7 and len(mo) == 12, code
    D[code] = (pattern, wd, mo)

add("en", "{w} {d} {m}", "Sun,Mon,Tue,Wed,Thu,Fri,Sat", "Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec")
# Swedish keeps the names the watch face has always used.
add("sv", "{w} {d} {m}", "sön,mån,tis,ons,tors,fre,lör", "jan,feb,mars,apr,maj,juni,juli,aug,sep,okt,nov,dec")
add("ar", "{w}، {d} {m}", "الأحد,الاثنين,الثلاثاء,الأربعاء,الخميس,الجمعة,السبت", "يناير,فبراير,مارس,أبريل,مايو,يونيو,يوليو,أغسطس,سبتمبر,أكتوبر,نوفمبر,ديسمبر")
add("bg", "{w}, {d} {m}", "нд,пн,вт,ср,чт,пт,сб", "яну,фев,март,апр,май,юни,юли,авг,сеп,окт,ное,дек")
add("bs", "{w}, {d}. {m}", "ned,pon,uto,sri,čet,pet,sub", "jan,feb,mar,apr,maj,jun,jul,aug,sep,okt,nov,dec")
add("ca", "{w}, {d} {m}", "dg.,dl.,dt.,dc.,dj.,dv.,ds.", "de gen.,de febr.,de març,d’abr.,de maig,de juny,de jul.,d’ag.,de set.,d’oct.,de nov.,de des.")
add("cs", "{w} {d}. {m}", "ne,po,út,st,čt,pá,so", "led,úno,bře,dub,kvě,čvn,čvc,srp,zář,říj,lis,pro")
add("da", "{w} {d}. {m}", "søn.,man.,tirs.,ons.,tors.,fre.,lør.", "jan.,feb.,mar.,apr.,maj,jun.,jul.,aug.,sep.,okt.,nov.,dec.")
add("de", "{w}, {d}. {m}", "So.,Mo.,Di.,Mi.,Do.,Fr.,Sa.", "Jan.,Feb.,März,Apr.,Mai,Juni,Juli,Aug.,Sept.,Okt.,Nov.,Dez.")
add("el", "{w} {d} {m}", "Κυρ,Δευ,Τρί,Τετ,Πέμ,Παρ,Σάβ", "Ιαν,Φεβ,Μαρ,Απρ,Μαΐ,Ιουν,Ιουλ,Αυγ,Σεπ,Οκτ,Νοε,Δεκ")
add("es", "{w}, {d} {m}", "dom,lun,mar,mié,jue,vie,sáb", "ene,feb,mar,abr,may,jun,jul,ago,sept,oct,nov,dic")
add("et", "{w}, {d}. {m}", "P,E,T,K,N,R,L", "jaan,veebr,märts,apr,mai,juuni,juuli,aug,sept,okt,nov,dets")
add("fi", "{w} {d}. {m}", "su,ma,ti,ke,to,pe,la", "tammik.,helmik.,maalisk.,huhtik.,toukok.,kesäk.,heinäk.,elok.,syysk.,lokak.,marrask.,jouluk.")
add("fr", "{w} {d} {m}", "dim.,lun.,mar.,mer.,jeu.,ven.,sam.", "janv.,févr.,mars,avr.,mai,juin,juil.,août,sept.,oct.,nov.,déc.")
add("ga", "{w} {d} {m}", "Domh,Luan,Máirt,Céad,Déar,Aoine,Sath", "Ean,Feabh,Márta,Aib,Beal,Meith,Iúil,Lún,MFómh,DFómh,Samh,Noll")
add("hr", "{w}, {d}. {m}", "ned,pon,uto,sri,čet,pet,sub", "sij,velj,ožu,tra,svi,lip,srp,kol,ruj,lis,stu,pro")
add("hu", "{m} {d}., {w}", "V,H,K,Sze,Cs,P,Szo", "jan.,febr.,márc.,ápr.,máj.,jún.,júl.,aug.,szept.,okt.,nov.,dec.")
add("is", "{w} {d}. {m}", "sun.,mán.,þri.,mið.,fim.,fös.,lau.", "jan.,feb.,mar.,apr.,maí,jún.,júl.,ágú.,sep.,okt.,nóv.,des.")
add("it", "{w} {d} {m}", "dom,lun,mar,mer,gio,ven,sab", "gen,feb,mar,apr,mag,giu,lug,ago,set,ott,nov,dic")
add("ja", "{m}{d}日({w})", "日,月,火,水,木,金,土", "1月,2月,3月,4月,5月,6月,7月,8月,9月,10月,11月,12月")
add("ko", "{m} {d}일 ({w})", "일,월,화,수,목,금,토", "1월,2월,3월,4월,5월,6월,7월,8월,9월,10월,11월,12월")
add("lt", "{w}, {m} {d} d.", "sk,pr,an,tr,kt,pn,št", "saus.,vas.,kov.,bal.,geg.,birž.,liep.,rugp.,rugs.,spal.,lapkr.,gruod.")
add("lv", "{w}, {d}. {m}", "svētd.,pirmd.,otrd.,trešd.,ceturtd.,piektd.,sestd.", "janv.,febr.,marts,apr.,maijs,jūn.,jūl.,aug.,sept.,okt.,nov.,dec.")
add("mk", "{w}, {d} {m}", "нед.,пон.,вто.,сре.,чет.,пет.,саб.", "јан.,фев.,мар.,апр.,мај,јун.,јул.,авг.,сеп.,окт.,ное.,дек.")
add("mt", "{w}, {d} {m}", "Ħad,Tne,Tli,Erb,Ħam,Ġim,Sib", "Jan,Fra,Mar,Apr,Mej,Ġun,Lul,Aww,Set,Ott,Nov,Diċ")
add("nb", "{w} {d}. {m}", "søn.,man.,tir.,ons.,tor.,fre.,lør.", "jan.,feb.,mars,apr.,mai,juni,juli,aug.,sep.,okt.,nov.,des.")
add("nl", "{w} {d} {m}", "zo,ma,di,wo,do,vr,za", "jan,feb,mrt,apr,mei,jun,jul,aug,sep,okt,nov,dec")
add("pl", "{w}, {d} {m}", "niedz.,pon.,wt.,śr.,czw.,pt.,sob.", "sty,lut,mar,kwi,maj,cze,lip,sie,wrz,paź,lis,gru")
add("pt", "{w}, {d} de {m}", "dom.,seg.,ter.,qua.,qui.,sex.,sáb.", "jan.,fev.,mar.,abr.,mai.,jun.,jul.,ago.,set.,out.,nov.,dez.")
add("ro", "{w}, {d} {m}", "dum.,lun.,mar.,mie.,joi,vin.,sâm.", "ian.,feb.,mar.,apr.,mai,iun.,iul.,aug.,sept.,oct.,nov.,dec.")
add("ru", "{w}, {d} {m}", "вс,пн,вт,ср,чт,пт,сб", "янв.,февр.,мар.,апр.,мая,июн.,июл.,авг.,сент.,окт.,нояб.,дек.")
add("sk", "{w} {d}. {m}", "ne,po,ut,st,št,pi,so", "jan.,feb.,mar.,apr.,máj,jún,júl,aug.,sep.,okt.,nov.,dec.")
add("sl", "{w}, {d}. {m}", "ned.,pon.,tor.,sre.,čet.,pet.,sob.", "jan.,feb.,mar.,apr.,maj,jun.,jul.,avg.,sep.,okt.,nov.,dec.")
add("sq", "{w}, {d} {m}", "Die,Hën,Mar,Mër,Enj,Pre,Sht", "jan,shk,mar,pri,maj,qer,korr,gush,sht,tet,nën,dhj")
add("sr", "{w} {d}. {m}", "нед,пон,уто,сре,чет,пет,суб", "јан,феб,мар,апр,мај,јун,јул,авг,сеп,окт,нов,дец")
add("tr", "{d} {m} {w}", "Paz,Pzt,Sal,Çar,Per,Cum,Cmt", "Oca,Şub,Mar,Nis,May,Haz,Tem,Ağu,Eyl,Eki,Kas,Ara")
add("uk", "{w}, {d} {m}", "нд,пн,вт,ср,чт,пт,сб", "січ.,лют.,бер.,квіт.,трав.,черв.,лип.,серп.,вер.,жовт.,лист.,груд.")
add("zh", "{m}{d}日{w}", "周日,周一,周二,周三,周四,周五,周六", "1月,2月,3月,4月,5月,6月,7月,8月,9月,10月,11月,12月")

# Added in 1.0.9 (CLDR "MMMEd" for each locale).
add("zh-Hant", "{m}{d}日 {w}", "週日,週一,週二,週三,週四,週五,週六", "1月,2月,3月,4月,5月,6月,7月,8月,9月,10月,11月,12月")
add("pt-BR", "{w}, {d} de {m}", "dom.,seg.,ter.,qua.,qui.,sex.,sáb.", "jan.,fev.,mar.,abr.,mai.,jun.,jul.,ago.,set.,out.,nov.,dez.")
add("hi", "{w}, {d} {m}", "रवि,सोम,मंगल,बुध,गुरु,शुक्र,शनि", "जन॰,फ़र॰,मार्च,अप्रैल,मई,जून,जुल॰,अग॰,सित॰,अक्तू॰,नव॰,दिस॰")
add("id", "{w}, {d} {m}", "Min,Sen,Sel,Rab,Kam,Jum,Sab", "Jan,Feb,Mar,Apr,Mei,Jun,Jul,Agu,Sep,Okt,Nov,Des")
add("th", "{w} {d} {m}", "อา.,จ.,อ.,พ.,พฤ.,ศ.,ส.", "ม.ค.,ก.พ.,มี.ค.,เม.ย.,พ.ค.,มิ.ย.,ก.ค.,ส.ค.,ก.ย.,ต.ค.,พ.ย.,ธ.ค.")
add("vi", "{w}, {d} {m}", "CN,Th 2,Th 3,Th 4,Th 5,Th 6,Th 7", "thg 1,thg 2,thg 3,thg 4,thg 5,thg 6,thg 7,thg 8,thg 9,thg 10,thg 11,thg 12")
add("he", "{w}, {d} ב{m}", "יום א׳,יום ב׳,יום ג׳,יום ד׳,יום ה׳,יום ו׳,שבת", "ינו׳,פבר׳,מרץ,אפר׳,מאי,יוני,יולי,אוג׳,ספט׳,אוק׳,נוב׳,דצמ׳")
add("ms", "{w}, {d} {m}", "Ahd,Isn,Sel,Rab,Kha,Jum,Sab", "Jan,Feb,Mac,Apr,Mei,Jun,Jul,Ogo,Sep,Okt,Nov,Dis")
