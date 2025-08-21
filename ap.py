import json
from decimal import Decimal
import random
from apps.services.models import ServiceCategory, Service, ServiceItem

# JSON ma'lumotlarini yaratish
json_data = '''
{
  "categories": [
    {
      "id": 14,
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
      "id": 9,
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
      "id": 13,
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
      "id": 10,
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
      "id": 11,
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
      "id": 12,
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