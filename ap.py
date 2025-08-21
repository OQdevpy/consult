import json
from decimal import Decimal
import random
from apps.services.models import ServiceCategory, Service, ServiceItem


# Misol uchun Qishloq xo'jalik korxonalari
ServiceCategory.objects.create(
    name_uz="Qishloq xo‘jalik korxonalari",
    name_ru="Сельскохозяйственные предприятия",
    name_cry="Қишлоқ хўжалик корхоналари"
)

# Sanoat korxonalari
ServiceCategory.objects.create(
    name_uz="Sanoat korxonalari",
    name_ru="Промышленные предприятия",
    name_cry="Саноат корхоналари"
)

# Savdo korxonalari
ServiceCategory.objects.create(
    name_uz="Savdo korxonalari",
    name_ru="Торговые предприятия",
    name_cry="Савдо корхоналари"
)

# Xizmat ko'rsatuvchi korxonalar
ServiceCategory.objects.create(
    name_uz="Xizmat ko‘rsatuvchi korxonalar",
    name_ru="Предприятия сферы услуг",
    name_cry="Хизмат кўрсатувчи корхоналар"
)

# Qurilish korxonalari
ServiceCategory.objects.create(
    name_uz="Qurilish korxonalari",
    name_ru="Строительные предприятия",
    name_cry="Қурилиш корхоналари"
)

# Nodavlat va notijorat korxonalari, boshqalar
ServiceCategory.objects.create(
    name_uz="Nodavlat va notijorat korxonalari, boshqalar",
    name_ru="Негосударственные и некоммерческие предприятия, другие",
    name_cry="Нодавлат ва нотижорат корхоналари, бошқалар"
)


# JSON ma'lumotlarini yaratish
json_data = '''
{
  "categories": [
    {
      "id": 6,
      "name_uz": "Nodavlat va notijorat korxonalari, boshqalar",
      "name_ru": "Негосударственные и некоммерческие предприятия, прочее",
      "name_cry": "Нодавлат ва нотижорат корхоналари, бошқалар",
      "services": [
        {
          "name_uz": "Nodavlat tashkilotlar uchun hisobotlar tayyorlash",
          "name_ru": "Подготовка отчетов для негосударственных организаций",
          "name_cry": "Нодавлат ташкилотлар учун ҳисоботлар тайёрлаш",
          "description_uz": "<p>Nodavlat notijorat tashkilotlari (NNT) va jamoat fondlari uchun statistik hisobot shakllarini to'ldirish, ma'lumotlarni tartibga solish va rasmiy hisobotlarni shakllantirish bo'yicha professional xizmatlar.</p>",
          "description_ru": "<p>Профессиональные услуги по заполнению статистических форм отчетности, систематизации данных и формированию официальных отчетов для негосударственных некоммерческих организаций (ННО) и общественных фондов.</p>",
          "description_cry": "<p>Нодавлат нотижорат ташкилотлари (ННТ) ва жамоат фондлари учун статистик ҳисобот шаклларини тўлдириш, маълумотларни тартибга солиш ва расмий ҳисоботларни шакллантириш бўйича профессионал хизматлар.</p>",
          "price": 850000.00,
          "duration": "to_1_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Statistik ma'lumotlarni yig'ish", "name_ru": "Сбор статистических данных", "name_cry": "Статистик маълумотларни йиғиш"},
            {"name_uz": "Hisobot shakllarini rasmiylashtirish", "name_ru": "Оформление отчетных форм", "name_cry": "Ҳисобот шаклларини расмийлаштириш"}
          ]
        },
        {
          "name_uz": "Ijtimoiy tadqiqotlar o'tkazish",
          "name_ru": "Проведение социальных исследований",
          "name_cry": "Ижтимоий тадқиқотлар ўтказиш",
          "description_uz": "<p>Jamoat fikri, ijtimoiy muammolar va aholi ehtiyojlarini o'rganish bo'yicha maxsus so'rovnomalar va tadqiqotlar tashkil qilish. Olingan ma'lumotlar asosida tahliliy hisobotlar tayyorlash.</p>",
          "description_ru": "<p>Организация специальных опросов и исследований по изучению общественного мнения, социальных проблем и потребностей населения. Подготовка аналитических отчетов на основе полученных данных.</p>",
          "description_cry": "<p>Жамоат фикри, ижтимоий муаммолар ва аҳоли эҳтиёжларини ўрганиш бўйича махсус сўровномалар ва тадқиқотлар ташкил қилиш. Олинган маълумотлар асосида таҳлилий ҳисоботлар тайёрлаш.</p>",
          "price": 2500000.00,
          "duration": "to_week",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Tadqiqot metodologiyasini ishlab chiqish", "name_ru": "Разработка методологии исследования", "name_cry": "Тадқиқот методологиясини ишлаб чиқиш"},
            {"name_uz": "So'rov natijalarini tahlil qilish", "name_ru": "Анализ результатов опроса", "name_cry": "Сўров натижаларини таҳлил қилиш"}
          ]
        },
        {
          "name_uz": "Grantlar uchun loyihalarga ma'lumot yetkazish",
          "name_ru": "Предоставление данных для грантовых проектов",
          "name_cry": "Грантлар учун лойиҳаларга маълумот етказиш",
          "description_uz": "<p>Xalqaro va mahalliy grantlar uchun loyiha arizalarini tayyorlashda ishonchli statistik ma'lumotlar, demografik ko'rsatkichlar va ijtimoiy tahlillarni taqdim etish.</p>",
          "description_ru": "<p>Предоставление достоверных статистических данных, демографических показателей и социальных анализов при подготовке заявок на международные и местные гранты.</p>",
          "description_cry": "<p>Халқаро ва маҳаллий грантлар учун лойиҳа аризаларини тайёрлашда ишончли статистик маълумотлар, демографик кўрсаткичлар ва ижтимоий таҳлилларни тақдим этиш.</p>",
          "price": 1250000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": true,
          "items": [
            {"name_uz": "Demografik ma'lumotlar to'plami", "name_ru": "Набор демографических данных", "name_cry": "Демографик маълумотлар тўплами"},
            {"name_uz": "Ijtimoiy tahlil hisobotlari", "name_ru": "Отчеты по социальному анализу", "name_cry": "Ижтимоий таҳлил ҳисоботлари"}
          ]
        },
        {
          "name_uz": "Mahalliy hokimiyatlar uchun tahliliy hisobotlar",
          "name_ru": "Аналитические отчеты для местных органов власти",
          "name_cry": "Маҳаллий ҳокимиятлар учун таҳлилий ҳисоботлар",
          "description_uz": "<p>Tumanlar va mahallalar kesimida aholi demografiyasi, bandlik darajasi, tadbirkorlik va ijtimoiy infratuzilma bo'yicha batafsil statistik ma'lumotlar va tahliliy hisobotlar.</p>",
          "description_ru": "<p>Детальные статистические данные и аналитические отчеты по демографии населения, уровню занятости, предпринимательству и социальной инфраструктуре в разрезе районов и махаллей.</p>",
          "description_cry": "<p>Туманлар ва маҳаллалар кесимида аҳоли демографияси, бандлик даражаси, тадбиркорлик ва ижтимоий инфратузилма бўйича батафсил статистик маълумотлар ва таҳлилий ҳисоботлар.</p>",
          "price": 1800000.00,
          "duration": "to_2_3_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Hududiy iqtisodiy profil", "name_ru": "Региональный экономический профиль", "name_cry": "Ҳудудий иқтисодий профил"},
            {"name_uz": "Aholi bandligi statistikasi", "name_ru": "Статистика занятости населения", "name_cry": "Аҳоли бандлиги статистикаси"}
          ]
        },
        {
          "name_uz": "Jamoat tashkilotlari uchun biznes-reja tuzish",
          "name_ru": "Составление бизнес-плана для общественных организаций",
          "name_cry": "Жамоат ташкилотлари учун бизнес-режа тузиш",
          "description_uz": "<p>Notijorat faoliyatning iqtisodiy samaradorligini baholash va barqarorligini ta'minlash uchun loyiha biznes-rejasini ishlab chiqish bo'yicha maslahatlar.</p>",
          "description_ru": "<p>Консультации по разработке бизнес-плана проекта для оценки экономической эффективности некоммерческой деятельности и обеспечения ее устойчивости.</p>",
          "description_cry": "<p>Нотижорат фаолиятнинг иқтисодий самарадорлигини баҳолаш ва барқарорлигини таъминлаш учун лойиҳа бизнес-режасини ишлаб чиқиш бўйича маслаҳатлар.</p>",
          "price": 1150000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Loyiha moliyaviy prognozi", "name_ru": "Финансовый прогноз проекта", "name_cry": "Лойиҳа молиявий прогнози"},
            {"name_uz": "Iqtisodiy samaradorlik tahlili", "name_ru": "Анализ экономической эффективности", "name_cry": "Иқтисодий самарадорлик таҳлили"}
          ]
        }
      ]
    },
    {
      "id": 1,
      "name_uz": "Qishloq xo‘jalik korxonalari",
      "name_ru": "Сельскохозяйственные предприятия",
      "name_cry": "Қишлоқ хўжалик корхоналари",
      "services": [
        {
          "name_uz": "Qishloq xo'jaligi statistikasi va tahlili",
          "name_ru": "Статистика и анализ сельского хозяйства",
          "name_cry": "Қишлоқ хўжалиги статистикаси ва таҳлили",
          "description_uz": "<p>Qishloq xo'jalik korxonalari uchun ekin maydonlari, hosil, chorvachilik va boshqa ko'rsatkichlar bo'yicha batafsil statistik ma'lumotlar va tahliliy hisobotlar tayyorlash.</p>",
          "description_ru": "<p>Подготовка детальной статистической информации и аналитических отчетов по посевным площадям, урожайности, показателям животноводства для сельскохозяйственных предприятий.</p>",
          "description_cry": "<p>Қишлоқ хўжалик корхоналари учун экин майдонлари, ҳосил, чорвачилик ва бошқа кўрсаткичлар бўйича батафсил статистик маълумотлар ва таҳлилий ҳисоботлар тайёрлаш.</p>",
          "price": 1125000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Ekin maydonlari statistikasi", "name_ru": "Статистика посевных площадей", "name_cry": "Экин майдонлари статистикаси"},
            {"name_uz": "Chorvachilik ko'rsatkichlari tahlili", "name_ru": "Анализ показателей животноводства", "name_cry": "Чорвачилик кўрсаткичлари таҳлили"}
          ]
        },
        {
          "name_uz": "Oziq-ovqat eksport-import tahlili",
          "name_ru": "Анализ экспорта-импорта продовольствия",
          "name_cry": "Озиқ-овқат экспорт-импорт таҳлили",
          "description_uz": "<p>Oziq-ovqat mahsulotlarining eksport va import hajmlari, davlatlar kesimida taqsimoti, narxlar tahlili. Raqobatbardosh mahsulotlarni aniqlash va bozor imkoniyatlarini baholash.</p>",
          "description_ru": "<p>Анализ объемов экспорта и импорта продовольственной продукции, распределение по странам, анализ цен. Выявление конкурентоспособной продукции и оценка рыночных возможностей.</p>",
          "description_cry": "<p>Озиқ-овқат маҳсулотларининг экспорт ва импорт ҳажмлари, давлатлар кесимида тақсимоти, нархлар таҳлили. Рақобатбардош маҳсулотларни аниқлаш ва бозор имкониятларини баҳолаш.</p>",
          "price": 1875000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Eksport hajmlari tahlili", "name_ru": "Анализ объемов экспорта", "name_cry": "Экспорт ҳажмлари таҳлили"},
            {"name_uz": "Importyor korxonalar ro'yxati", "name_ru": "Список импортных предприятий", "name_cry": "Импортёр корхоналар рўйхати"}
          ]
        },
        {
          "name_uz": "Agro sanoat sohasida loyiha menejmenti",
          "name_ru": "Проектный менеджмент в агропромышленном секторе",
          "name_cry": "Агро саноат соҳасида лойиҳа менежменти",
          "description_uz": "<p>Qishloq xo'jaligida yangi loyihalarini rejalashtirish, amalga oshirish va monitoring qilish bo'yicha maslahatlar. Loyiha samaradorligini baholash.</p>",
          "description_ru": "<p>Консультации по планированию, реализации и мониторингу новых проектов в сельском хозяйстве. Оценка эффективности проекта.</p>",
          "description_cry": "<p>Қишлоқ хўжалигида янги лойиҳаларини режалаштириш, амалга ошириш ва мониторинг қилиш бўйича маслаҳатлар. Лойиҳа самарадорлигини баҳолаш.</p>",
          "price": 2500000.00,
          "duration": "to_week",
          "is_active": true,
          "is_popular": true,
          "items": [
            {"name_uz": "Loyiha rejasi", "name_ru": "План проекта", "name_cry": "Лойиҳа режаси"},
            {"name_uz": "Samaradorlik ko'rsatkichlari tahlili", "name_ru": "Анализ показателей эффективности", "name_cry": "Самардорлик кўрсаткичлари таҳлили"}
          ]
        },
        {
          "name_uz": "Hisobot shakllarini to'ldirish bo'yicha konsalting",
          "name_ru": "Консалтинг по заполнению отчетных форм",
          "name_cry": "Ҳисобот шаклларини тўлдириш бўйича консалтинг",
          "description_uz": "<p>Qishloq xo'jalik korxonalari uchun statistik hisobot shakllarini to'g'ri to'ldirish, muddatlarini eslatish va telefon orqali maslahat berish. Yillik hisobotlar bo'yicha qo'llab-quvvatlash.</p>",
          "description_ru": "<p>Консультации по правильному заполнению статистических отчетных форм для сельскохозяйственных предприятий, напоминание о сроках и консультации по телефону. Поддержка по всем отчетам в течение 1 года.</p>",
          "description_cry": "<p>Қишлоқ хўжалик корхоналари учун статистик ҳисобот шаклларини тўғри тўлдириш, муддатларини эслатиш ва телефон орқали маслаҳат бериш. Йиллик ҳисоботлар бўйича қўллаб-қувватлаш.</p>",
          "price": 2250000.00,
          "duration": "to_week",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Yillik hisobotlar bo'yicha qo'llab-quvvatlash", "name_ru": "Поддержка по годовым отчетам", "name_cry": "Йиллик ҳисоботлар бўйича қўллаб-қувватлаш"},
            {"name_uz": "Hisobot topshirish muddatlarini eslatish", "name_ru": "Напоминание о сроках сдачи отчетов", "name_cry": "Ҳисобот топшириш муддатларини эслатиш"}
          ]
        },
        {
          "name_uz": "Qishloq xo'jaligi korxonalari ro'yxati",
          "name_ru": "Список сельскохозяйственных предприятий",
          "name_cry": "Қишлоқ хўжалиги корхоналари рўйхати",
          "description_uz": "<p>Korxonalar va tashkilotlarning yagona davlat registri asosida qishloq xo'jalik faoliyati bilan shug'ullanuvchi korxonalar ro'yxatini tayyorlash. OKEDlar, joylashuv, faoliyat turi bo'yicha filtrlash imkoniyati.</p>",
          "description_ru": "<p>Подготовка списка предприятий, занимающихся сельскохозяйственной деятельностью, на основе единого государственного реестра предприятий и организаций. Возможность фильтрации по ОКЭД, местоположению, виду деятельности.</p>",
          "description_cry": "<p>Корхоналар ва ташкилотларнинг ягона давлат регистри асосида қишлоқ хўжалик фаолияти билан шуғулланувчи корхоналар рўйхатини тайёрлаш. ОКЭДлар, жойлашув, фаолият тури бўйича фильтрлаш имконияти.</p>",
          "price": 750000.00,
          "duration": "to_1_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "OKED bo'yicha filtrlangan ro'yxat", "name_ru": "Отфильтрованный список по ОКЭД", "name_cry": "ОКЭД бўйича фильтрланган рўйхат"},
            {"name_uz": "Hududiy ro'yxat", "name_ru": "Региональный список", "name_cry": "Ҳудудий рўйхат"}
          ]
        }
      ]
    },
    {
      "id": 5,
      "name_uz": "Qurilish korxonalari",
      "name_ru": "Строительные предприятия",
      "name_cry": "Қурилиш корхоналари",
      "services": [
        {
          "name_uz": "Qurilish sohasidagi loyihalar statistikasi",
          "name_ru": "Статистика строительных проектов",
          "name_cry": "Қурилиш соҳасидаги лойиҳалар статистикаси",
          "description_uz": "<p>Respublika bo'yicha amalga oshirilgan qurilish loyihalari, qurilish materiallari ishlab chiqarish hajmi va qurilish korxonalarining iqtisodiy faoliyati bo'yicha ma'lumotlar.</p>",
          "description_ru": "<p>Данные по строительным проектам, реализованным по республике, объему производства строительных материалов и экономической деятельности строительных предприятий.</p>",
          "description_cry": "<p>Республика бўйича амалга оширилган қурилиш лойиҳалари, қурилиш материаллари ишлаб чиқариш ҳажми ва қурилиш корхоналарининг иқтисодий фаолияти бўйича маълумотлар.</p>",
          "price": 1750000.00,
          "duration": "to_1_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Qurilish materiallari ishlab chiqarish hajmi", "name_ru": "Объем производства стройматериалов", "name_cry": "Қурилиш материаллари ишлаб чиқариш ҳажми"},
            {"name_uz": "Qurilish loyihalari ro'yxati", "name_ru": "Список строительных проектов", "name_cry": "Қурилиш лойиҳалари рўйхати"}
          ]
        },
        {
          "name_uz": "Uy-joy qurilishi statistikasi",
          "name_ru": "Статистика жилищного строительства",
          "name_cry": "Уй-жой қурилиши статистикаси",
          "description_uz": "<p>Hududlar kesimida qurilgan uy-joylar soni, maydoni, foydalanishga topshirilgan ko'p qavatli uylar va shaxsiy turar-joylar haqida tahliliy hisobot.</p>",
          "description_ru": "<p>Аналитический отчет по количеству и площади построенного жилья, сданных в эксплуатацию многоэтажных домов и индивидуального жилья в разрезе регионов.</p>",
          "description_cry": "<p>Ҳудудлар кесимида қурилган уй-жойлар сони, майдони, фойдаланишга топширилган кўп қаватли уйлар ва шахсий турар-жойлар ҳақида таҳлилий ҳисобот.</p>",
          "price": 1450000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Viloyatlar bo'yicha uy-joy qurilishi", "name_ru": "Строительство жилья по областям", "name_cry": "Вилоятлар бўйича уй-жой қурилиши"},
            {"name_uz": "Foydalanishga topshirilgan uylar ro'yxati", "name_ru": "Список сданных в эксплуатацию домов", "name_cry": "Фойдаланишга топширилган уйлар рўйхати"}
          ]
        },
        {
          "name_uz": "Qurilish bozorini tahlil qilish",
          "name_ru": "Анализ строительного рынка",
          "name_cry": "Қурилиш бозорини таҳлил қилиш",
          "description_uz": "<p>Qurilish sohasidagi narxlar, talab va taklif dinamikasi, yangi texnologiyalar va bozor trendlari bo'yicha keng qamrovli tahlil.</p>",
          "description_ru": "<p>Комплексный анализ цен, динамики спроса и предложения, новых технологий и рыночных трендов в строительной отрасли.</p>",
          "description_cry": "<p>Қурилиш соҳасидаги нархлар, талаб ва таклиф динамикаси, янги технологиялар ва бозор трендлари бўйича кенг қамровли таҳлил.</p>",
          "price": 2800000.00,
          "duration": "to_week",
          "is_active": true,
          "is_popular": true,
          "items": [
            {"name_uz": "Narxlar tahlili", "name_ru": "Анализ цен", "name_cry": "Нархлар таҳлили"},
            {"name_uz": "Bozor trendlari", "name_ru": "Рыночные тренды", "name_cry": "Бозор трендлари"}
          ]
        },
        {
          "name_uz": "Qurilish korxonalari ro'yxati",
          "name_ru": "Список строительных предприятий",
          "name_cry": "Қурилиш корхоналари рўйхати",
          "description_uz": "<p>Korxonalar va tashkilotlarning yagona davlat registri asosida qurilish faoliyati bilan shug'ullanuvchi korxonalar ro'yxatini tayyorlash. OKEDlar, joylashuv, faoliyat turi bo'yicha filtrlash imkoniyati.</p>",
          "description_ru": "<p>Подготовка списка предприятий, занимающихся строительной деятельностью, на основе единого государственного реестра предприятий и организаций. Возможность фильтрации по ОКЭД, местоположению, виду деятельности.</p>",
          "description_cry": "<p>Корхоналар ва ташкилотларнинг ягона давлат регистри асосида қурилиш фаолияти билан шуғулланувчи корхоналар рўйхатини тайёрлаш. ОКЭДлар, жойлашув, фаолият тури бўйича фильтрлаш имконияти.</p>",
          "price": 750000.00,
          "duration": "to_1_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "OKED bo'yicha ro'yxat", "name_ru": "Список по ОКЭД", "name_cry": "ОКЭД бўйича рўйхат"},
            {"name_uz": "Faoliyat turi bo'yicha ro'yxat", "name_ru": "Список по виду деятельности", "name_cry": "Фаолият тури бўйича рўйхат"}
          ]
        },
        {
          "name_uz": "Qurilishdagi investitsiyalar tahlili",
          "name_ru": "Анализ инвестиций в строительстве",
          "name_cry": "Қурилишдаги инвестициялар таҳлили",
          "description_uz": "<p>Mahalliy va xorijiy investitsiyalarning qurilish sohasidagi taqsimoti, ularning samaradorligi va yangi investitsiya imkoniyatlari bo'yicha tahliliy hisobot.</p>",
          "description_ru": "<p>Аналитический отчет по распределению местных и иностранных инвестиций в строительной отрасли, их эффективности и новым инвестиционным возможностям.</p>",
          "description_cry": "<p>Маҳаллий ва хорижий инвестицияларнинг қурилиш соҳасидаги тақсимоти, уларнинг самарадорлиги ва янги инвестиция имкониятлари бўйича таҳлилий ҳисобот.</p>",
          "price": 2000000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Investitsiya hajmlari tahlili", "name_ru": "Анализ объемов инвестиций", "name_cry": "Инвестиция ҳажмлари таҳлили"},
            {"name_uz": "Xorijiy investitsiyalar tahlili", "name_ru": "Анализ иностранных инвестиций", "name_cry": "Хорижий инвестициялар таҳлили"}
          ]
        }
      ]
    },
    {
      "id": 2,
      "name_uz": "Sanoat korxonalari",
      "name_ru": "Промышленные предприятия",
      "name_cry": "Саноат корхоналари",
      "services": [
        {
          "name_uz": "Sanoat mahsulotlari ishlab chiqarish tahlili",
          "name_ru": "Анализ производства промышленной продукции",
          "name_cry": "Саноат маҳсулотлари ишлаб чиқариш таҳлили",
          "description_uz": "<p>Ma'lum sanoat tarmog'idagi ishlab chiqarish hajmlari, o'sish sur'atlari, mahsulot turlari bo'yicha batafsil ma'lumotlar va tahliliy hisobotlar. Raqobat muhitini baholash.</p>",
          "description_ru": "<p>Детальные данные и аналитические отчеты по объемам производства, темпам роста, видам продукции в определенной отрасли промышленности. Оценка конкурентной среды.</p>",
          "description_cry": "<p>Маълум саноат тармоғидаги ишлаб чиқариш ҳажмлари, ўсиш суръатлари, маҳсулот турлари бўйича батафсил маълумотлар ва таҳлилий ҳисоботлар. Рақобат муҳитини баҳолаш.</p>",
          "price": 1875000.00,
          "duration": "to_2_3_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Ishlab chiqarish hajmlari tahlili", "name_ru": "Анализ объемов производства", "name_cry": "Ишлаб чиқариш ҳажмлари таҳлили"},
            {"name_uz": "Raqobatbardoshlik tahlili", "name_ru": "Анализ конкурентоспособности", "name_cry": "Рақобатбардошлик таҳлили"}
          ]
        },
        {
          "name_uz": "Sanoat korxonalari ro'yxati",
          "name_ru": "Список промышленных предприятий",
          "name_cry": "Саноат корхоналари рўйхати",
          "description_uz": "<p>Korxonalar va tashkilotlarning yagona davlat registri asosida sanoat faoliyati bilan shug'ullanuvchi korxonalar ro'yxatini tayyorlash. OKEDlar, joylashgan joy, faoliyat turi bo'yicha filtrlash imkoniyati.</p>",
          "description_ru": "<p>Подготовка списка предприятий, занимающихся промышленной деятельностью, на основе единого государственного реестра предприятий и организаций. Возможность фильтрации по ОКЭД, местоположению, виду деятельности.</p>",
          "description_cry": "<p>Корхоналар ва ташкилотларнинг ягона давлат регистри асосида саноат фаолияти билан шуғулланувчи корхоналар рўйхатини тайёрлаш. ОКЭДлар, жойлашув, фаолият тури бўйича фильтрлаш имконияти.</p>",
          "price": 750000.00,
          "duration": "to_1_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Joylashuv bo'yicha ro'yxat", "name_ru": "Список по местоположению", "name_cry": "Жойлашув бўйича рўйхат"},
            {"name_uz": "OKED bo'yicha sanoat korxonalari", "name_ru": "Промышленные предприятия по ОКЭД", "name_cry": "ОКЭД бўйича саноат корхоналари"}
          ]
        },
        {
          "name_uz": "Investitsion loyihalarni baholash",
          "name_ru": "Оценка инвестиционных проектов",
          "name_cry": "Инвестицион лойиҳаларни баҳолаш",
          "description_uz": "<p>Sanoat sohasidagi yangi investitsion loyihalar uchun iqtisodiy asoslashni tayyorlash, loyiha samaradorligini tahlil qilish va prognozlar berish.</p>",
          "description_ru": "<p>Подготовка экономического обоснования для новых инвестиционных проектов в промышленности, анализ эффективности проекта и предоставление прогнозов.</p>",
          "description_cry": "<p>Саноат соҳасидаги янги инвестицион лойиҳалар учун иқтисодий асослашни тайёрлаш, лойиҳа самарадорлигини таҳлил қилиш ва прогнозлар бериш.</p>",
          "price": 3200000.00,
          "duration": "to_week",
          "is_active": true,
          "is_popular": true,
          "items": [
            {"name_uz": "Iqtisodiy asoslash hisob-kitobi", "name_ru": "Расчет экономического обоснования", "name_cry": "Иқтисодий асослаш ҳисоб-китоби"},
            {"name_uz": "Loyiha risklarini baholash", "name_ru": "Оценка рисков проекта", "name_cry": "Лойиҳа рискларини баҳолаш"}
          ]
        },
        {
          "name_uz": "Mahsulot eksporti tahlili",
          "name_ru": "Анализ экспорта продукции",
          "name_cry": "Маҳсулот экспорти таҳлили",
          "description_uz": "<p>Sanoat korxonalari uchun eksport hajmlari, asosiy bozorlar, raqobatbardoshlik va narx siyosati bo'yicha tahliliy ma'lumotlar.</p>",
          "description_ru": "<p>Аналитические данные для промышленных предприятий по объемам экспорта, основным рынкам, конкурентоспособности и ценовой политике.</p>",
          "description_cry": "<p>Саноат корхоналари учун экспорт ҳажмлари, асосий бозорлар, рақобатбардошлик ва нарх сиёсати бўйича таҳлилий маълумотлар.</p>",
          "price": 1875000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Asosiy eksport bozorlari tahlili", "name_ru": "Анализ основных рынков экспорта", "name_cry": "Асосий экспорт бозорлари таҳлили"},
            {"name_uz": "Eksport hujjatlarini tayyorlash", "name_ru": "Подготовка экспортных документов", "name_cry": "Экспорт ҳужжатларини тайёрлаш"}
          ]
        },
        {
          "name_uz": "Texnik-iqtisodiy asoslash",
          "name_ru": "Технико-экономическое обоснование",
          "name_cry": "Техник-иқтисодий асослаш",
          "description_uz": "<p>Yangi sanoat korxonasi yoki loyiha uchun texnik-iqtisodiy asoslash (TIA) hujjatlarini tayyorlash bo'yicha konsalting. Investitsion xarajatlar va daromadlar prognozi.</p>",
          "description_ru": "<p>Консалтинг по подготовке документов технико-экономического обоснования (ТЭО) для нового промышленного предприятия или проекта. Прогноз инвестиционных расходов и доходов.</p>",
          "description_cry": "<p>Янги саноат корхонаси ёки лойиҳа учун техник-иқтисодий асослаш (ТИА) ҳужжатларини тайёрлаш бўйича консалтинг. Инвестицион харажатлар ва даромадлар прогнози.</p>",
          "price": 4000000.00,
          "duration": "to_week",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "TIA hujjatlari to'plami", "name_ru": "Пакет документов ТЭО", "name_cry": "ТИА ҳужжатлари тўплами"},
            {"name_uz": "Xarajatlar prognozi", "name_ru": "Прогноз расходов", "name_cry": "Харажатлар прогнози"}
          ]
        }
      ]
    },
    {
      "id": 3,
      "name_uz": "Savdo korxonalari",
      "name_ru": "Торговые предприятия",
      "name_cry": "Савдо корхоналари",
      "services": [
        {
          "name_uz": "Chakana savdo aylanmasi tahlili",
          "name_ru": "Анализ оборота розничной торговли",
          "name_cry": "Чакана савдо айланмаси таҳлили",
          "description_uz": "<p>Savdo korxonalari uchun chakana savdo aylanmasining hajmi, dinamikasi, mahsulot guruhlari bo'yicha taqsimoti va hududiy farqlari bo'yicha batafsil statistik hisobot.</p>",
          "description_ru": "<p>Детальный статистический отчет для торговых предприятий по объему, динамике, распределению по товарным группам и региональным различиям оборота розничной торговли.</p>",
          "description_cry": "<p>Савдо корхоналари учун чакана савдо айланмасининг ҳажми, динамикаси, маҳсулот гуруҳлари бўйича тақсимоти ва ҳудудий фарқлари бўйича батафсил статистик ҳисобот.</p>",
          "price": 1200000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Mahsulot guruhlari bo'yicha tahlil", "name_ru": "Анализ по товарным группам", "name_cry": "Маҳсулот гуруҳлари бўйича таҳлил"},
            {"name_uz": "Hududiy savdo aylanmasi tahlili", "name_ru": "Анализ регионального торгового оборота", "name_cry": "Ҳудудий савдо айланмаси таҳлили"}
          ]
        },
        {
          "name_uz": "Bozorga chiqish strategiyasini ishlab chiqish",
          "name_ru": "Разработка стратегии выхода на рынок",
          "name_cry": "Бозорга чиқиш стратегиясини ишлаб чиқиш",
          "description_uz": "<p>Yangi mahsulot yoki xizmat bilan bozorga kirish uchun statistika asosida bozor hajmi, raqobat muhiti va iste'molchilar xulq-atvori tahlili.</p>",
          "description_ru": "<p>Анализ объема рынка, конкурентной среды и поведения потребителей на основе статистики для выхода на рынок с новым товаром или услугой.</p>",
          "description_cry": "<p>Янги маҳсулот ёки хизмат билан бозорга кириш учун статистика асосида бозор ҳажми, рақобат муҳити ва истеъмолчилар хулқ-атвори таҳлили.</p>",
          "price": 2500000.00,
          "duration": "to_week",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Iste'molchilar xulq-atvori tahlili", "name_ru": "Анализ поведения потребителей", "name_cry": "Истеъмолчилар хулқ-атвори таҳлили"},
            {"name_uz": "Raqobat tahlili", "name_ru": "Анализ конкуренции", "name_cry": "Рақобат таҳлили"}
          ]
        },
        {
          "name_uz": "Elektron tijorat statistikasi",
          "name_ru": "Статистика электронной коммерции",
          "name_cry": "Электрон тижорат статистикаси",
          "description_uz": "<p>Onlayn savdo platformalaridagi savdo hajmi, mijozlar soni, eng ommabop mahsulotlar va elektron tijorat bozorining o'sish dinamikasi bo'yicha tahlil.</p>",
          "description_ru": "<p>Анализ объема продаж, количества клиентов, самых популярных товаров и динамики роста рынка электронной коммерции на онлайн-платформах.</p>",
          "description_cry": "<p>Онлайн савдо платформаларидаги савдо ҳажми, мижозлар сони, энг оммабоп маҳсулотлар ва электрон тижорат бозорининг ўсиш динамикаси бўйича таҳлил.</p>",
          "price": 1800000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": true,
          "items": [
            {"name_uz": "Onlayn savdo hajmi", "name_ru": "Объем онлайн-продаж", "name_cry": "Онлайн савдо ҳажми"},
            {"name_uz": "Ommabop mahsulotlar ro'yxati", "name_ru": "Список популярных товаров", "name_cry": "Оммабоп маҳсулотлар рўйхати"}
          ]
        },
        {
          "name_uz": "Import mahsulotlari bozori tahlili",
          "name_ru": "Анализ рынка импортной продукции",
          "name_cry": "Импорт маҳсулотлари бозори таҳлили",
          "description_uz": "<p>Ma'lum mahsulotlar guruhi bo'yicha import hajmi, kelib chiqish mamlakatlari, narxlar va bozor talabi bo'yicha statistik ma'lumotlar.</p>",
          "description_ru": "<p>Статистические данные по объему импорта, странам происхождения, ценам и рыночному спросу на определенную группу товаров.</p>",
          "description_cry": "<p>Маълум маҳсулотлар гуруҳи бўйича импорт ҳажми, келиб чиқиш мамлакатлари, нархлар ва бозор талаби бўйича статистик маълумотлар.</p>",
          "price": 2000000.00,
          "duration": "to_2_3_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Import hajmlari", "name_ru": "Объемы импорта", "name_cry": "Импорт ҳажмлари"},
            {"name_uz": "Kelib chiqish mamlakatlari", "name_ru": "Страны происхождения", "name_cry": "Келиб чиқиш мамлакатлари"}
          ]
        },
        {
          "name_uz": "Ulgurji savdo statistikasi",
          "name_ru": "Статистика оптовой торговли",
          "name_cry": "Улгуржи савдо статистикаси",
          "description_uz": "<p>Korxonalararo ulgurji savdo aylanmasining hajmi, dinamikasi va tuzilishi bo'yicha ma'lumotlar. Turli sohalardagi ulgurji savdo faoliyati tahlili.</p>",
          "description_ru": "<p>Данные по объему, динамике и структуре оптового торгового оборота между предприятиями. Анализ оптовой торговой деятельности в различных отраслях.</p>",
          "description_cry": "<p>Корхоналарaro улгуржи савдо айланмасининг ҳажми, динамикаси ва тузилиши бўйича маълумотлар. Турли соҳалардаги улгуржи савдо фаолияти таҳлили.</p>",
          "price": 1500000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Ulgurji savdo aylanmasi hajmi", "name_ru": "Объем оборота оптовой торговли", "name_cry": "Улгуржи савдо айланмаси ҳажми"},
            {"name_uz": "Sektorlar bo'yicha taqsimot", "name_ru": "Распределение по секторам", "name_cry": "Секторлар бўйича тақсимот"}
          ]
        }
      ]
    },
    {
      "id": 4,
      "name_uz": "Xizmat ko‘rsatuvchi korxonalar",
      "name_ru": "Предприятия сферы услуг",
      "name_cry": "Хизмат кўрсатувчи корхоналар",
      "services": [
        {
          "name_uz": "Transport va logistika statistikasi",
          "name_ru": "Статистика транспорта и логистики",
          "name_cry": "Транспорт ва логистика статистикаси",
          "description_uz": "<p>Yuk tashish, yo'lovchi tashish hajmlari, transport turlari bo'yicha tahliliy ma'lumotlar. Logistika xizmatlari bozorining rivojlanishi va investitsiyalar tahlili.</p>",
          "description_ru": "<p>Аналитические данные по объемам грузовых и пассажирских перевозок, в разрезе видов транспорта. Анализ развития рынка логистических услуг и инвестиций.</p>",
          "description_cry": "<p>Юк ташиш, йўловчи ташиш ҳажмлари, транспорт турлари бўйича таҳлилий маълумотлар. Логистика хизматлари бозорининг ривожланиши ва инвестициялар таҳлили.</p>",
          "price": 1750000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Yuk tashish hajmlari", "name_ru": "Объемы грузоперевозок", "name_cry": "Юк ташиш ҳажмлари"},
            {"name_uz": "Yo'lovchi tashish statistikasi", "name_ru": "Статистика пассажирских перевозок", "name_cry": "Йўловчи ташиш статистикаси"}
          ]
        },
        {
          "name_uz": "Axborot texnologiyalari xizmatlari bozori",
          "name_ru": "Рынок услуг информационных технологий",
          "name_cry": "Ахборот технологиялари хизматлари бозори",
          "description_uz": "<p>IT-sohadagi korxonalar soni, xizmat ko'rsatish hajmi, eksport hajmi va yangi texnologiyalar bo'yicha tahliliy ma'lumotlar. IT-bozorining o'sish prognozi.</p>",
          "description_ru": "<p>Аналитические данные по количеству IT-предприятий, объему предоставляемых услуг, объему экспорта и новым технологиям. Прогноз роста IT-рынка.</p>",
          "description_cry": "<p>ИТ-соҳадаги корхоналар сони, хизмат кўрсатиш ҳажми, экспорт ҳажми ва янги технологиялар бўйича таҳлилий маълумотлар. ИТ-бозорининг ўсиш прогнози.</p>",
          "price": 2500000.00,
          "duration": "to_week",
          "is_active": true,
          "is_popular": true,
          "items": [
            {"name_uz": "IT-xizmatlar eksporti tahlili", "name_ru": "Анализ экспорта IT-услуг", "name_cry": "ИТ-хизматлар экспорти таҳлили"},
            {"name_uz": "IT-bozorining o'sish prognozi", "name_ru": "Прогноз роста IT-рынка", "name_cry": "ИТ-бозорининг ўсиш прогнози"}
          ]
        },
        {
          "name_uz": "Turizm xizmatlari statistikasi",
          "name_ru": "Статистика туристических услуг",
          "name_cry": "Туризм хизматлари статистикаси",
          "description_uz": "<p>O'zbekistonga kelgan va O'zbekistondan ketgan sayyohlar soni, sayyohlik xizmatlari narxlari, turoperatorlar faoliyati bo'yicha ma'lumotlar.</p>",
          "description_ru": "<p>Данные по количеству туристов, прибывших и убывших из Узбекистана, ценам на туристические услуги, деятельности туроператоров.</p>",
          "description_cry": "<p>Ўзбекистонга келган ва Ўзбекистондан кетган сайёҳлар сони, сайёҳлик хизматлари нархлари, туроператорлар фаолияти бўйича маълумотлар.</p>",
          "price": 1600000.00,
          "duration": "to_1_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Sayyohlar soni statistikasi", "name_ru": "Статистика количества туристов", "name_cry": "Сайёҳлар сони статистикаси"},
            {"name_uz": "Turistik narxlar tahlili", "name_ru": "Анализ цен на туристические услуги", "name_cry": "Туристик нархлар таҳлили"}
          ]
        },
        {
          "name_uz": "Ta'lim xizmatlari bozori",
          "name_ru": "Рынок образовательных услуг",
          "name_cry": "Таълим хизматлари бозори",
          "description_uz": "<p>Oliy va o'rta maxsus ta'lim muassasalari soni, talabalar kontingenti, ta'lim sohasidagi xususiy sektor rivojlanishi bo'yicha ma'lumotlar.</p>",
          "description_ru": "<p>Данные по количеству высших и средних специальных учебных заведений, контингенту студентов, развитию частного сектора в сфере образования.</p>",
          "description_cry": "<p>Олий ва ўрта махсус таълим муассасалари сони, талабалар контингенти, таълим соҳасидаги хусусий сектор ривожланиши бўйича маълумотлар.</p>",
          "price": 1800000.00,
          "duration": "to_1_2_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Xususiy ta'lim muassasalari ro'yxati", "name_ru": "Список частных образовательных учреждений", "name_cry": "Хусусий таълим муассасалари рўйхати"},
            {"name_uz": "Talabalar kontingenti tahlili", "name_ru": "Анализ контингента студентов", "name_cry": "Талабалар контингенти таҳлили"}
          ]
        },
        {
          "name_uz": "Tibbiyot xizmatlari bozori tahlili",
          "name_ru": "Анализ рынка медицинских услуг",
          "name_cry": "Тиббиёт хизматлари бозори таҳлили",
          "description_uz": "<p>Tibbiyot muassasalarining soni, xizmat turlari, narxlar va aholining tibbiyot xizmatlaridan foydalanish darajasi bo'yicha tahliliy ma'lumotlar.</p>",
          "description_ru": "<p>Аналитические данные по количеству медицинских учреждений, видам услуг, ценам и уровню доступности медицинских услуг для населения.</p>",
          "description_cry": "<p>Тиббиёт муассасаларининг сони, хизмат турлари, нархлар ва аҳолининг тиббиёт хизматларидан фойдаланиш даражаси бўйича таҳлилий маълумотлар.</p>",
          "price": 2100000.00,
          "duration": "to_2_3_day",
          "is_active": true,
          "is_popular": false,
          "items": [
            {"name_uz": "Sektorlar bo'yicha tibbiy xizmatlar", "name_ru": "Медицинские услуги по секторам", "name_cry": "Секторлар бўйича тиббий хизматлар"},
            {"name_uz": "Narxlar tahlili", "name_ru": "Анализ цен", "name_cry": "Нархлар таҳлили"}
          ]
        }
      ]
    }
  ]
}
'''

# Ma'lumotlarni parse qilish
data = json.loads(json_data)

print("Ma'lumotlarni import qilish boshlandi...")

# Services jadvalini to'ldirish
for category_data in data['categories']:
    try:
        # Kategoriyani get_or_create qilish
        category, created = ServiceCategory.objects.get_or_create(
            id=category_data['id'],
            defaults={
                'name_uz': category_data['name_uz'],
                'name_ru': category_data['name_ru'],
                'name_cry': category_data['name_cry']
            }
        )
        if created:
            print(f"✓ ServiceCategory yaratildi: {category.name_uz}")
        else:
            print(f"✓ ServiceCategory topildi: {category.name_uz}")
        
        # Bitta "mashhur" xizmatni tanlash uchun random index
        popular_index = random.randint(0, len(category_data['services']) - 1)
        
        for index, service_data in enumerate(category_data['services']):
            # "Mashhur" xizmatni tanlash
            is_popular = (index == popular_index)
            
            # Serviceni yaratish
            service = Service.objects.create(
                category=category,
                name_uz=service_data['name_uz'],
                name_ru=service_data['name_ru'],
                name_cry=service_data['name_cry'],
                description_uz=service_data['description_uz'],
                description_ru=service_data['description_ru'],
                description_cry=service_data['description_cry'],
                price=Decimal(str(service_data['price'])),
                duration=service_data['duration'],
                is_active=service_data['is_active'],
                is_popular=is_popular
            )
            print(f"  ✓ Service yaratildi: {service.name_uz} (Popular: {service.is_popular})")
            
            # ServiceItems jadvalini to'ldirish
            for item_data in service_data['items']:
                service_item = ServiceItem.objects.create(
                    service=service,
                    name_uz=item_data['name_uz'],
                    name_ru=item_data['name_ru'],
                    name_cry=item_data['name_cry']
                )
                print(f"    ✓ ServiceItem yaratildi: {service_item.name_uz}")

    except Exception as e:
        print(f"✗ Xato: {category_data['name_uz']} kategoriyasini yaratishda xato: {str(e)}")

print(f"\nImport yakunlandi!")
print(f"Jami yaratilgan serviceler: {Service.objects.count()}")
print(f"Jami service items: {ServiceItem.objects.count()}")
print(f"Mashhur serviceler: {Service.objects.filter(is_popular=True).count()}")








import json
from apps.common.models import QuestionAnswer

# JSON ma'lumotlarini yuklash
json_data = '''
{
  "question_answers": [
    {
      "question_uz": "Konsalting xizmatlari qanday tarzda ko'rsatiladi?",
      "question_ru": "Как предоставляются консалтинговые услуги?",
      "question_cry": "Консалтинг хизматлари қандай тарзда кўрсатилади?",
      "answer_uz": "<p>Konsalting xizmatlari turli usullarda ko'rsatiladi:</p><ul><li><strong>Telefon orqali maslahat</strong> - statistik hisobotlar to'ldirish bo'yicha</li><li><strong>Zoom orqali seminar va treninglar</strong> - guruhlarga mo'ljallangan</li><li><strong>Elektron pochta orqali</strong> - hisobotlar va ma'lumotlar yuborish</li><li><strong>SMS va ovozli qo'ng'iroqlar</strong> - eslatmalar uchun</li><li><strong>Shaxsiy tashrif</strong> - zarurat bo'lganda mutaxassislar tashrifi</li></ul><p>Barcha xizmatlar professional darajada va belgilangan muddatlarda amalga oshiriladi.</p>",
      "answer_ru": "<p>Консалтинговые услуги предоставляются различными способами:</p><ul><li><strong>Консультации по телефону</strong> - по заполнению статистических отчетов</li><li><strong>Семинары и тренинги через Zoom</strong> - для групп</li><li><strong>По электронной почте</strong> - отправка отчетов и информации</li><li><strong>SMS и голосовые звонки</strong> - для напоминаний</li><li><strong>Личные визиты</strong> - визиты специалистов при необходимости</li></ul><p>Все услуги выполняются на профессиональном уровне и в установленные сроки.</p>",
      "answer_cry": "<p>Консалтинг хизматлари турли усулларда кўрсатилади:</p><ul><li><strong>Телефон орқали маслаҳат</strong> - статистик ҳисоботлар тўлдириш бўйича</li><li><strong>Zoom орқали семинар ва тренинглар</strong> - гуруҳларга мўлжалланган</li><li><strong>Электрон почта орқали</strong> - ҳисоботлар ва маълумотлар юбориш</li><li><strong>SMS ва овозли қўнғироқлар</strong> - эслатмалар учун</li><li><strong>Шахсий ташриф</strong> - зарурат бўлганда мутахассислар ташрифи</li></ul><p>Барча хизматлар профессионал даражада ва белгиланган муддатларда амалга оширилади.</p>"
    },
    {
      "question_uz": "Xizmat narxlari qanday belgilanadi?",
      "question_ru": "Как определяются цены на услуги?",
      "question_cry": "Хизмат нарҳлари қандай белгиланади?",
      "answer_uz": "<p>Xizmat narxlari BXM (Bazaviy Xisobot Miqdori) asosida belgilanadi:</p><ul><li><strong>1 BXM = 375,000 so'm</strong></li><li><strong>1-tarif:</strong> 1 BXM - oddiy xizmatlar uchun</li><li><strong>2-tarif:</strong> 3-20 BXM - o'rta murakkablikdagi tahlillar</li><li><strong>3-tarif:</strong> 15-35 BXM - keng qamrovli tadqiqotlar</li><li><strong>4-tarif:</strong> 20-40 BXM - to'liq konsalting paketlari</li></ul><p>Narxlar korxona hajmi va faoliyat sohasiga qarab farqlanadi. Yirik korxonalar uchun yuqori tariflar qo'llaniladi.</p>",
      "answer_ru": "<p>Цены на услуги определяются на основе БОО (Базовый Объем Отчета):</p><ul><li><strong>1 БОО = 375,000 сум</strong></li><li><strong>1-тариф:</strong> 1 БОО - для простых услуг</li><li><strong>2-тариф:</strong> 3-20 БОО - для анализов средней сложности</li><li><strong>3-тариф:</strong> 15-35 БОО - для комплексных исследований</li><li><strong>4-тариф:</strong> 20-40 БОО - для полных консалтинговых пакетов</li></ul><p>Цены различаются в зависимости от размера предприятия и сферы деятельности. Для крупных предприятий применяются более высокие тарифы.</p>",
      "answer_cry": "<p>Хизмат нарҳлари БХМ (Базавий Ҳисобот Миқдори) асосида белгиланади:</p><ul><li><strong>1 БХМ = 375,000 сўм</strong></li><li><strong>1-тариф:</strong> 1 БХМ - оддий хизматлар учун</li><li><strong>2-тариф:</strong> 3-20 БХМ - ўрта мураккаблигидаги таҳлиллар</li><li><strong>3-тариф:</strong> 15-35 БХМ - кенг қамровли тадқиқотлар</li><li><strong>4-тариф:</strong> 20-40 БХМ - тўлиқ консалтинг пакетлари</li></ul><p>Нарҳлар корхона ҳажми ва фаолият соҳасига қараб фарқланади. Йирик корхоналар учун юқори тарифлар қўлланилади.</p>"
    },
    {
      "question_uz": "Shartnomalarda qanday to'lov tartibi mavjud?",
      "question_ru": "Какой порядок оплаты предусмотрен в договорах?",
      "question_cry": "Шартномаларда қандай тўлов тартиби мавжуд?",
      "answer_uz": "<p>Shartnomalarda ikki bosqichli to'lov tizimi qo'llaniladi:</p><ol><li><strong>Oldindan to'lov (Avans):</strong><ul><li>Shartnooma imzolangandan keyin 3 bank ish kuni ichida</li><li>Umumiy summaning 30% miqdorida</li></ul></li><li><strong>Asosiy to'lov:</strong><ul><li>Ish bajarilgandan keyin 5 bank ish kuni ichida</li><li>Qolgan 70% miqdorida</li><li>Dalollamona va hisob-faktura asosida</li></ul></li></ol><p>To'lovlar Click, Payme, bank o'tkazmasi orqali amalga oshiriladi. 1C buxgalteriya tizimi bilan integratsiya mavjud.</p>",
      "answer_ru": "<p>В договорах применяется двухэтапная система оплаты:</p><ol><li><strong>Предварительная оплата (Аванс):</strong><ul><li>В течение 3 банковских дней после подписания договора</li><li>В размере 30% от общей суммы</li></ul></li><li><strong>Основная оплата:</strong><ul><li>В течение 5 банковских дней после выполнения работы</li><li>В размере оставшихся 70%</li><li>На основании акта и счета-фактуры</li></ul></li></ol><p>Платежи осуществляются через Click, Payme, банковский перевод. Имеется интеграция с системой бухгалтерии 1С.</p>",
      "answer_cry": "<p>Шартномаларда икки босқичли тўлов тизими қўлланилади:</p><ol><li><strong>Олдиндан тўлов (Аванс):</strong><ul><li>Шартнома имзолангандан кейин 3 банк иш кuni ичида</li><li>Умумий сумманинг 30% миқдорида</li></ul></li><li><strong>Асосий тўлов:</strong><ul><li>Иш бажарилгандан кейин 5 банк иш кuni ичида</li><li>Қолган 70% миқдорида</li><li>Далолнома ва ҳисоб-фактура асосида</li></ul></li></ol><p>Тўловлар Click, Payme, банк ўтказмаси орқали амалга оширилади. 1C бухгалтерия тизими билан интеграция мавжуд.</p>"
    },
    {
      "question_uz": "KTYADR ma'lumotlari qanday tarzda taqdim etiladi?",
      "question_ru": "Как предоставляются данные ГРРПО?",
      "question_cry": "КТЯДР маълумотлари қандай тарзда тақдим етилади?",
      "answer_uz": "<p>KTYADR ma'lumotlari keng qamrovli va tizimli tarzda taqdim etiladi:</p><ul><li><strong>16 xil ma'lumot turi:</strong> nomi, STIR, faoliyat turi, manzil, telefon, email va boshqalar</li><li><strong>Filtrlanagan ro'yxatlar:</strong> OKED, hudud, faoliyat bo'yicha</li><li><strong>Turli formatlar:</strong> Excel, PDF, XML</li><li><strong>Hajm bo'yicha paketlar:</strong><ul><li>10 ta korxona tug'risida - 1-tarif</li><li>100 ta korxona - 2-tarif</li><li>1000 ta korxona - 3-tarif</li><li>10000 ta korxona - 4-tarif</li></ul></li></ul><p>Barcha ma'lumotlar rasmiy manba va yangilangan holatda taqdim etiladi.</p>",
      "answer_ru": "<p>Данные ГРРПО предоставляются в комплексном и систематизированном виде:</p><ul><li><strong>16 видов информации:</strong> название, НДС, вид деятельности, адрес, телефон, email и другие</li><li><strong>Фильтрованные списки:</strong> по ОКЭД, регионам, деятельности</li><li><strong>Различные форматы:</strong> Excel, PDF, XML</li><li><strong>Пакеты по объему:</strong><ul><li>О 10 предприятиях - 1-тариф</li><li>100 предприятий - 2-тариф</li><li>1000 предприятий - 3-тариф</li><li>10000 предприятий - 4-тариф</li></ul></li></ul><p>Вся информация предоставляется из официального источника в актуальном состоянии.</p>",
      "answer_cry": "<p>КТЯДР маълумотлари кенг қамровли ва тизимли тарзда тақдим етилади:</p><ul><li><strong>16 хил маълумот тури:</strong> номи, СТИР, фаолият тури, манзил, телефон, email ва бошқалар</li><li><strong>Фильтрланган рўйхатлар:</strong> ОКЭД, ҳудуд, фаолият бўйича</li><li><strong>Турли форматлар:</strong> Excel, PDF, XML</li><li><strong>Ҳажм бўйича пакетлар:</strong><ul><li>10 та корхона тўғрисида - 1-тариф</li><li>100 та корхона - 2-тариф</li><li>1000 та корхона - 3-тариф</li><li>10000 та корхона - 4-тариф</li></ul></li></ul><p>Барча маълумотлар расмий манба ва янгиланган ҳолатда тақдим етилади.</p>"
    },
    {
      "question_uz": "Statistik hisobotlar muddatlari haqida qanday eslatmalar yuboriladi?",
      "question_ru": "Какие напоминания отправляются о сроках статистических отчетов?",
      "question_cry": "Статистик ҳисоботлар муддатлари ҳақида қандай эслатмалар юборилади?",
      "answer_uz": "<p>Hisobotlar muddatlari haqida uch xil eslatma yuboriladi:</p><ol><li><strong>Email eslatma:</strong><ul><li>Elektron pochta manziliga xat yuborish</li><li>1-5 ta email manziliga yuborish imkoniyati</li><li>Hisobotning to'liq ma'lumotlari kiritilgan</li></ul></li><li><strong>SMS eslatma:</strong><ul><li>Mobil telefon raqamiga qisqa matn</li><li>1-5 ta raqamga yuborish</li><li>Hisobotning nomi va muddati ko'rsatilgan</li></ul></li><li><strong>Ovozli qo'ng'iroq:</strong><ul><li>Avtomatik ovozli xabar</li><li>Aniq muddatlar va hisobotlar haqida</li></ul></li></ol><p>Barcha eslatmalar hisobot muddatiga 3 kun qolganda yuboriladi.</p>",
      "answer_ru": "<p>О сроках отчетов отправляются три вида напоминаний:</p><ol><li><strong>Email напоминание:</strong><ul><li>Отправка письма на электронную почту</li><li>Возможность отправки на 1-5 адресов</li><li>Включена полная информация об отчете</li></ul></li><li><strong>SMS напоминание:</strong><ul><li>Короткое сообщение на мобильный телефон</li><li>Отправка на 1-5 номеров</li><li>Указаны название отчета и срок</li></ul></li><li><strong>Голосовой звонок:</strong><ul><li>Автоматическое голосовое сообщение</li><li>О конкретных сроках и отчетах</li></ul></li></ol><p>Все напоминания отправляются за 3 дня до срока сдачи отчета.</p>",
      "answer_cry": "<p>Ҳисоботлар муддатлари ҳақида уч хил эслатма юборилади:</p><ol><li><strong>Email эслатма:</strong><ul><li>Электрон почта манзилига хат юбориш</li><li>1-5 та email манзилига юбориш имконияти</li><li>Ҳисоботнинг тўлиқ маълумотлари киритилган</li></ul></li><li><strong>SMS эслатма:</strong><ul><li>Мобил телефон рақамига қисқа матн</li><li>1-5 та рақамга юбориш</li><li>Ҳисоботнинг номи ва муддати кўрсатилган</li></ul></li><li><strong>Овозли қўнғироқ:</strong><ul><li>Автоматик овозли хабар</li><li>Аниқ муддатлар ва ҳисоботлар ҳақида</li></ul></li></ol><p>Барча эслатмалар ҳисобот муддатига 3 кун қолганда юборилади.</p>"
    },
    {
      "question_uz": "Elektron imzo (ERI) bilan ishlash tartibi qanday?",
      "question_ru": "Какой порядок работы с электронной подписью (ЭЦП)?",
      "question_cry": "Электрон имзо (ЭРИ) билан ишлаш тартиби қандай?",
      "answer_uz": "<p>Elektron raqamli imzo bilan ishlar quyidagi tartibda amalga oshiriladi:</p><ol><li><strong>Shartnomalarda:</strong><ul><li>PKCS#7 yoki PAdES formatida imzolash</li><li>Yuridik kuchga ega hujjatlar yaratish</li><li>DIDOX tizimi orqali yuborish</li></ul></li><li><strong>Talablar:</strong><ul><li>SSL sertifikat bilan himoyalangan</li><li>Taymshtamp qo'shilgan</li><li>Barcha harakatlar loglanadi</li></ul></li><li><strong>Qo'llab-quvvatlanuvchi provayderlar:</strong><ul><li>UZINFOCOM</li><li>Boshqa litsenziyalangan provayderlar</li></ul></li></ol><p>ERI orqali imzolangan hujjatlar avtomatik DIDOX tizimiga yuboriladi.</p>",
      "answer_ru": "<p>Работа с электронной цифровой подписью осуществляется в следующем порядке:</p><ol><li><strong>В договорах:</strong><ul><li>Подписание в формате PKCS#7 или PAdES</li><li>Создание юридически значимых документов</li><li>Отправка через систему DIDOX</li></ul></li><li><strong>Требования:</strong><ul><li>Защищено SSL сертификатом</li><li>Добавлена временная метка</li><li>Все действия логируются</li></ul></li><li><strong>Поддерживаемые провайдеры:</strong><ul><li>UZINFOCOM</li><li>Другие лицензированные провайдеры</li></ul></li></ol><p>Документы, подписанные ЭЦП, автоматически отправляются в систему DIDOX.</p>",
      "answer_cry": "<p>Электрон рақамли имзо билан ишлар қуйидаги тартибда амалга оширилади:</p><ol><li><strong>Шартномаларда:</strong><ul><li>PKCS#7 ёки PAdES форматида имзолаш</li><li>Юридик кучга эга ҳужжатлар яратиш</li><li>DIDOX тизими орқали юбориш</li></ul></li><li><strong>Талаблар:</strong><ul><li>SSL сертификат билан ҳимояланган</li><li>Таймштамп қўшилган</li><li>Барча ҳаракатлар логланади</li></ul></li><li><strong>Қўллаб-қувватланувчи провайдерлар:</strong><ul><li>UZINFOCOM</li><li>Бошқа лицензияланган провайдерлар</li></ul></li></ol><p>ЭРИ орқали имзоланган ҳужжатлар автоматик DIDOX тизимига юборилади.</p>"
    },
    {
      "question_uz": "Monitoring va nazoratsiz qanday amalga oshiriladi?",
      "question_ru": "Как осуществляется мониторинг и контроль?",
      "question_cry": "Мониторинг ва назорат қандай амалга оширилади?",
      "answer_uz": "<p>Monitoring va nazoratsiz 'StatConsult' korporativ tizimi orqali amalga oshiriladi:</p><ul><li><strong>Real vaqt monitoring:</strong><ul><li>Shartnomanar soni va holati</li><li>Reja-fakt tahlili</li><li>Ijro holati kuzatuvi</li></ul></li><li><strong>Hududiy kesim:</strong><ul><li>Viloyat va tumanlar bo'yicha</li><li>Grafik va diagrammalar</li><li>Vizualizatsiya ko'rinishida</li></ul></li><li><strong>Dashboard imkoniyatlari:</strong><ul><li>Excel/PDF export</li><li>Avtomatik hisobotlar</li><li>Ogohlantirishlar tizimi</li></ul></li></ul><p>Barcha ma'lumotlar real vaqt rejimida yangilanadi va nazoratchilarga avtomatik yuboriladi.</p>",
      "answer_ru": "<p>Мониторинг и контроль осуществляется через корпоративную систему 'StatConsult':</p><ul><li><strong>Мониторинг в реальном времени:</strong><ul><li>Количество и статус договоров</li><li>План-факт анализ</li><li>Отслеживание хода выполнения</li></ul></li><li><strong>Региональный разрез:</strong><ul><li>По областям и районам</li><li>Графики и диаграммы</li><li>В виде визуализации</li></ul></li><li><strong>Возможности Dashboard:</strong><ul><li>Export в Excel/PDF</li><li>Автоматические отчеты</li><li>Система оповещений</li></ul></li></ul><p>Вся информация обновляется в режиме реального времени и автоматически отправляется контролерам.</p>",
      "answer_cry": "<p>Мониторинг ва назорат 'StatConsult' корпоратив тизими орқали амалга оширилади:</p><ul><li><strong>Реал вақт мониторинг:</strong><ul><li>Шартномалар сони ва ҳолати</li><li>Режа-факт таҳлили</li><li>Ижро ҳолати кузатуви</li></ul></li><li><strong>Ҳудудий кесим:</strong><ul><li>Вилоят ва туманлар бўйича</li><li>График ва диаграммалар</li><li>Визуализация кўринишида</li></ul></li><li><strong>Dashboard имкониятлари:</strong><ul><li>Excel/PDF export</li><li>Автоматик ҳисоботлар</li><li>Огоҳлантиришлар тизими</li></ul></li></ul><p>Барча маълумотлар реал вақт режимида янгиланади ва назоратчиларга автоматик юборилади.</p>"
    },
    {
      "question_uz": "Xizmat ko'rsatish muddatlari qanday belgilanadi?",
      "question_ru": "Как определяются сроки предоставления услуг?",
      "question_cry": "Хизмат кўрсатиш муддатлари қандай белгиланади?",
      "answer_uz": "<p>Xizmat ko'rsatish muddatlari xizmat turiga qarab belgilanadi:</p><ul><li><strong>'Hoziroq' (now):</strong><ul><li>SMS/Email eslatmalari</li><li>Oddiy ma'lumotlar taqdimi</li><li>KTYADR dan qidirish</li></ul></li><li><strong>'1 kun ichida' (to_1_day):</strong><ul><li>Statistik ma'lumotlar taqdimi</li><li>Oddiy ro'yxatlar tayyorlash</li><li>Narx monitoring ma'lumotlari</li></ul></li><li><strong>'1-2 kun ichida' (to_1_2_day):</strong><ul><li>Tahliliy hisobotlar</li><li>Eksport-import tahlillari</li><li>Kengaytirilgan statistika</li></ul></li><li><strong>'1 hafta ichida' (to_week):</strong><ul><li>Chuqur tadqiqotlar</li><li>Keng qamrovli tahlillar</li><li>Maslahat paketlari</li></ul></li></ul>",
      "answer_ru": "<p>Сроки предоставления услуг определяются в зависимости от типа услуги:</p><ul><li><strong>'Немедленно' (now):</strong><ul><li>SMS/Email напоминания</li><li>Предоставление простых данных</li><li>Поиск в ГРРПО</li></ul></li><li><strong>'В течение 1 дня' (to_1_day):</strong><ul><li>Предоставление статистических данных</li><li>Подготовка простых списков</li><li>Данные мониторинга цен</li></ul></li><li><strong>'В течение 1-2 дней' (to_1_2_day):</strong><ul><li>Аналитические отчеты</li><li>Анализ экспорта-импорта</li><li>Расширенная статистика</li></ul></li><li><strong>'В течение недели' (to_week):</strong><ul><li>Глубокие исследования</li><li>Комплексные анализы</li><li>Консультационные пакеты</li></ul></li></ul>",
      "answer_cry": "<p>Хизмат кўрсатиш муддатлари хизмат турига қараб белгиланади:</p><ul><li><strong>'Ҳозироқ' (now):</strong><ul><li>SMS/Email эслатмалари</li><li>Оддий маълумотлар тақдими</li><li>КТЯДР дан қидириш</li></ul></li><li><strong>'1 кун ичида' (to_1_day):</strong><ul><li>Статистик маълумотлар тақдими</li><li>Оддий рўйхатлар тайёрлаш</li><li>Нарҳ мониторинг маълумотлари</li></ul></li><li><strong>'1-2 кун ичида' (to_1_2_day):</strong><ul><li>Таҳлилий ҳисоботлар</li><li>Экспорт-импорт таҳлиллари</li><li>Кенгайтирилган статистика</li></ul></li><li><strong>'1 ҳафта ичида' (to_week):</strong><ul><li>Чуқур тадқиқотлар</li><li>Кенг қамровли таҳлиллар</li><li>Маслаҳат пакетлари</li></ul></li></ul>"
    },
    {
      "question_uz": "Konsalting tushumi qanday taqsimlanadi?",
      "question_ru": "Как распределяются доходы от консалтинга?",
      "question_cry": "Консалтинг тушуми қандай тақсимланади?",
      "answer_uz": "<p>Konsalting xizmatlaridan tushgan mablag'lar quyidagicha taqsimlanadi:</p><ul><li><strong>QQS soligi:</strong> 12%</li><li><strong>Xizmat ko'rsatuvchi bo'limni ragbatlantirish:</strong> 30% (kasaba uyushma badali va daromad soligi qo'shilgan holda)</li><li><strong>Boshqarmaning boshqa bo'limlarini ragbatlantirish:</strong> 30%</li><li><strong>Milliy statistika qo'mitasiga:</strong> 10% (raqamli texnologiyalar uchun)</li><li><strong>Ijtimoiy solik:</strong> 15%</li><li><strong>Taqsimlanmagan:</strong> 3%</li></ul><p>Daromaddan barcha soliqlar chegirib olingandan keyin qolgan summa foyda solig'i bilan soliqlanadi (15%).</p>",
      "answer_ru": "<p>Средства от консалтинговых услуг распределяются следующим образом:</p><ul><li><strong>НДС:</strong> 12%</li><li><strong>Поощрение подразделения, оказывающего услуги:</strong> 30% (с добавлением взноса профсоюза и подоходного налога)</li><li><strong>Поощрение других подразделений управления:</strong> 30%</li><li><strong>Национальному комитету статистики:</strong> 10% (для цифровых технологий)</li><li><strong>Социальный налог:</strong> 15%</li><li><strong>Нераспределенные:</strong> 3%</li></ul><p>После вычета всех налогов из дохода, оставшаяся сумма облагается налогом на прибыль (15%).</p>",
      "answer_cry": "<p>Консалтинг хизматларидан тушган маблағлар қуйидагича тақсимланади:</p><ul><li><strong>ҚҚС солиғи:</strong> 12%</li><li><strong>Хизмат кўрсатувчи бўлимни рағбатлантириш:</strong> 30% (касаба уюшма бадали ва даромад солиғи қўшилган ҳолда)</li><li><strong>Бошқарманинг бошқа бўлимларини рағбатлантириш:</strong> 30%</li><li><strong>Миллий статистика қўмитасига:</strong> 10% (рақамли технологиялар учун)</li><li><strong>Ижтимоий солиқ:</strong> 15%</li><li><strong>Тақсимланмаган:</strong> 3%</li></ul><p>Даромаддан барча солиқлар чегириб олингандан кейин қолган сумма фойда солиғи билан солиқланади (15%).</p>"
    },
    {
      "question_uz": "Xalqaro integratsiya qanday tashkil etiladi?",
      "question_ru": "Как организована международная интеграция?",
      "question_cry": "Халқаро интеграция қандай ташкил етилади?",
      "answer_uz": "<p>Tashqi tizimlar bilan integratsiya quyidagi yo'nalishlar bo'yicha tashkil etiladi:</p><ul><li><strong>DIDOX tizimi:</strong><ul><li>Elektron hujjatlar yuborish va qabul qilish</li><li>PDF va XML formatda tayyorlash</li><li>Hujjat holati avtomatik yangilanadi</li></ul></li><li><strong>Click/Payme to'lov tizimlari:</strong><ul><li>Real-time to'lov holati tekshiruvi</li><li>QR-kod va havola orqali to'lov</li><li>Avtomatik xizmat faollashtirish</li></ul></li><li><strong>1C Buxgalteriya:</strong><ul><li>Excel/XML/CSV formatda ma'lumot almashinuvi</li><li>Avtomatik sinxronizatsiya</li></ul></li><li><strong>SMS/Email gateway:</strong><ul><li>UZINFOCOM va boshqa provayderlar</li><li>Avtomatik xabar yuborish</li></ul></li></ul>",
      "answer_ru": "<p>Интеграция с внешними системами организована по следующим направлениям:</p><ul><li><strong>Система DIDOX:</strong><ul><li>Отправка и получение электронных документов</li><li>Подготовка в форматах PDF и XML</li><li>Автоматическое обновление статуса документов</li></ul></li><li><strong>Платежные системы Click/Payme:</strong><ul><li>Проверка статуса платежа в реальном времени</li><li>Оплата через QR-код и ссылку</li><li>Автоматическая активация услуг</li></ul></li><li><strong>1С Бухгалтерия:</strong><ul><li>Обмен данными в форматах Excel/XML/CSV</li><li>Автоматическая синхронизация</li></ul></li><li><strong>SMS/Email шлюз:</strong><ul><li>UZINFOCOM и другие провайдеры</li><li>Автоматическая отправка сообщений</li></ul></li></ul>",
      "answer_cry": "<p>Ташқи тизимлар билан интеграция қуйидаги йўналишлар бўйича ташкил етилади:</p><ul><li><strong>DIDOX тизими:</strong><ul><li>Электрон ҳужжатлар юбориш ва қабул қилиш</li><li>PDF ва XML форматда тайёрлаш</li><li>Ҳужжат ҳолати автоматик янгиланади</li></ul></li><li><strong>Click/Payme тўлов тизимлари:</strong><ul><li>Реал-time тўлов ҳолати текшируви</li><li>QR-код ва ҳавола орқали тўлов</li><li>Автоматик хизмат фаоллаштириш</li></ul></li><li><strong>1C Бухгалтерия:</strong><ul><li>Excel/XML/CSV форматда маълумот алмашинуви</li><li>Автоматик синхронизация</li></ul></li><li><strong>SMS/Email gateway:</strong><ul><li>UZINFOCOM ва бошқа провайдерлар</li><li>Автоматик хабар юбориш</li></ul></li></ul>"
    }
  ]
}
'''

# Ma'lumotlarni parse qilish
data = json.loads(json_data)

print("QuestionAnswer ma'lumotlarini import qilish boshlandi...")

created_qas = []

# QuestionAnswer modelini to'ldirish
for qa_data in data['question_answers']:
    try:
        qa = QuestionAnswer.objects.create(
            question_uz=qa_data['question_uz'],
            question_ru=qa_data['question_ru'],
            question_cry=qa_data['question_cry'],
            answer_uz=qa_data['answer_uz'],
            answer_ru=qa_data['answer_ru'],
            answer_cry=qa_data['answer_cry']
        )
        
        created_qas.append(qa)
        print(f"✓ Q&A yaratildi: {qa.question_uz}")
        
    except Exception as e:
        print(f"✗ Q&A yaratishda xato: {str(e)}")

print(f"\nImport yakunlandi!")
print(f"Jami yaratilgan Q&A: {len(created_qas)}")

# Statistika
print("\n=== STATISTIKA ===")
total_qas = QuestionAnswer.objects.count()
print(f"Jami QuestionAnswer yozuvlari: {total_qas}")

# Mavzular bo'yicha taqsimot
print("\n=== MAVZULAR BO'YICHA ===")
topics = [
    "Xizmat ko'rsatish usullari",
    "Narxlar va tariflar", 
    "To'lov tartibi",
    "KTYADR ma'lumotlari",
    "Eslatma xizmatlari",
    "Elektron imzo",
    "Monitoring tizimi",
    "Xizmat muddatlari",
    "Mablag'lar taqsimoti",
    "Xalqaro integratsiya"
]

for i, topic in enumerate(topics):
    if i < len(created_qas):
        print(f"{topic}: {created_qas[i].question_uz}")

print("\n🎉 Barcha QuestionAnswer ma'lumotlari muvaffaqiyatli qo'shildi!")
print("📝 Har bir javob HTML formatda saqlandi")
print("🌐 Uch tilda (O'zbek, Rus, Kirill) ma'lumotlar mavjud")