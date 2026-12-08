---
book: the-data-warehouse-toolkit
chapter: 9
title: "Human Resources Management"
pages: "263–279"
translated_title: "مدیریت منابع انسانی"
lang: fa
---

# فصل ۹: مدیریت منابع انسانی

[فصل ۸: مدیریت ارتباط با مشتری →](08-customer-relationship-management.md) · [کتاب](../README.md) · [فصل ۱۰: خدمات مالی ←](10-financial-services.md)

## خلاصه

فصل ۹ نشان می‌دهد employee dimension تاریخ‌دار خودش یک محصول تحلیلی است و همه‌ی رویدادهای منابع انسانی نباید به factless transaction تکراری یا ویژگی‌های بیشمار dimension تبدیل شوند. Snapshot ماهانه‌ی headcount، فرایندهای مستقل، سلسله‌مراتب manager، مهارت چندمقداری و questionnaire الگوهای مکمل‌اند. تصمیم کلیدی، تفکیک «وضعیت کارمند» از «رویداد کسب‌وکار» و کنترل اثر تغییر type 2 در سلسله‌مراتب است.

## نکته‌های کلیدی

- **یادآوری:** **Factless تکراری حذف می‌شود**: اگر هر تغییر profile هم‌زمان یک ردیف type 2 بسازد، transaction fact و employee dimension هم‌تعداد و تقریباً همیشه join می‌شوند؛ dimension غنی‌تر کافی است (pp. 263–265).
- **یادآوری:** **Timestamp دقیق تاریخ را قابل‌پرسش می‌کند**: effective و expiration و current indicator وضعیت کارمند را در هر لحظه مشخص می‌کنند و change reason علت نسخه را می‌گوید (pp. 265–267).
- **رویداد مستقل، fact مستقل می‌خواهد**: review و benefit و development تاریخ و reviewer و approver و دلایل خودشان را دارند و نباید employee dimension را overload کنند (p. 267).
- **یادآوری:** **Headcount ماهانه‌ی اتمی ساخته می‌شود**: یک ردیف برای هر employee در هر month، با profile و organization پایان همان ماه (pp. 267–268).
- **یادآوری:** **Manager key می‌تواند ripple بسازد**: تغییر ساده‌ی profile مدیر ارشد نباید ناخواسته ردیف تازه برای تمام زیردستان ایجاد کند (pp. 271–274).
- **یادآوری:** **Bridge ساختار مدیریت را باز می‌کند**: مسیر مستقیم و غیرمستقیم و self، drill down را با SQL معمولی ممکن می‌کند؛ durable key و تاریخ رشد را کنترل می‌کنند (pp. 273–274).
- **یادآوری:** **Survey در grain پاسخ به سؤال است**: نقش respondent از reviewed employee جداست و متن آزاد در comment یا transaction dimension می‌ماند، نه داخل fact (pp. 277–278).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش ردگیری profile کارمند — p. 263
  - بخش بازه‌ی دقیق effective و expiration — p. 265
  - بخش ردگیری علت تغییر dimension — p. 266
  - بخش تغییر profile به‌صورت type 2 یا fact event — p. 267
- بخش snapshot دوره‌ای headcount — p. 267
- بخش ماتریس bus فرایندهای منابع انسانی — p. 268
- بخش راه‌حل‌های تحلیلی و مدل داده‌ی بسته‌ای — p. 270
- بخش سلسله‌مراتب بازگشتی کارمند — p. 271
  - بخش ردگیری تغییر manager key درون dimension — p. 272
  - بخش drill بالا و پایین در سلسله‌مراتب مدیریت — p. 273
- بخش ویژگی چندمقداری کلیدواژه‌ی مهارت — p. 274
  - بخش bridge کلیدواژه‌ی مهارت — p. 275
  - بخش رشته‌ی متنی کلیدواژه‌ی مهارت — p. 276
- بخش داده‌ی questionnaire نظرسنجی — p. 277
  - بخش comment متنی — p. 278
- بخش جمع‌بندی — p. 279

## یادداشت‌ها

در بیشتر مثال‌های پیشین، fact منبع اصلی metric بود؛ در HR، employee dimension با تاریخ دقیق خودش به پرسش‌های جمعیت و profile پاسخ می‌دهد. این بدان معنا نیست که همه‌چیز dimension شود. Profile پایدارِ versionشده، snapshot منظم و event مستقل سه لایه‌ی متفاوت‌اند (pp. 263–267).

### ردگیری profile کارمند

در این بخش، Profile فرضی کتاب حداقل ۱۰۰ ویژگی مانند hire date و job grade و salary و review و vacation و organization و education و address و insurance دارد. طرح اولیه برای هر تغییر یک factless transaction می‌سازد، ولی چون همان تغییر ردیف type 2 هم می‌سازد، دو جدول هم‌تعداد می‌شوند. این تکرار زنگ خطر مدل‌سازی است (pp. 263–264).

![Employee dimension با ویژگی‌های profile و علت تغییر و timestamp اثر و انقضا و نشانگر ردیف جاری](../figures/09-02.png)

*Figure 9-2 (p. 265): هر ردیف profile پس از تغییر را نگه می‌دارد و surrogate key نسخه را از durable employee ID متمایز می‌کند.*

در این بخش، Transaction type به change reason در dimension تبدیل می‌شود. اگر ویژگی عددی صرفاً برای filter نباشد و واقعاً summarize شود، باید به fact برود؛ بودن در profile به‌تنهایی مجوز تبدیل هر عدد به dimension attribute نیست (p. 265).

#### بازه‌ی دقیق effective و expiration

با load بیشتر از یک‌بار در روز، date ساده کافی نیست؛ profile ساعت ۹ صبح و ۹ شب می‌تواند متفاوت باشد. ردیف جاری expiration آینده دارد و هنگام تغییر، نسخه‌ی قبلی درست پیش از نسخه‌ی تازه بسته می‌شود. Query لحظه‌ای از effective شامل و expiration غیرشامل استفاده می‌کند (pp. 265–266).

اگر کارمند به profile پیشین بازگردد، ردیف جدید ساخته می‌شود؛ بازکردن expiration ردیف قدیم می‌تواند چند ردیف هم‌زمان معتبر بسازد. Current indicator وضعیت جدید را سریع می‌دهد و باید در ردیف قبلی نیز اصلاح شود (p. 266).

#### ردگیری علت تغییر dimension

در این بخش، Change reason می‌تواند نام attribute تغییرکرده یا کد خوانا را نگه دارد. چون چند ویژگی هم‌زمان عوض می‌شوند، دلیل می‌تواند رشته‌ی چندمقداری با delimiter یا bridge باشد. Micro-transactionهای source برای یک promotion بهتر است به super transaction واحد تبدیل شوند تا چند نسخه‌ی مصنوعی پشت سر هم ساخته نشود (pp. 266–267).

#### تغییر profile به‌صورت type 2 یا fact event

در این بخش، Type 2 برای اتصال profile دقیق به factهای چند فرایند بسیار مفید است. اما ثبت هر review و benefit participation و development در employee dimension صدها ویژگی و میلیون‌ها نسخه می‌سازد. این رویدادها dimensionهای event date و organization و benefit و reviewer و approver و separation reason خودشان را دارند و بهتر است fact مستقل، حتی factless، داشته باشند (p. 267).

نتیجه‌ی رویداد، مانند job grade پس از promotion، می‌تواند در profile منعکس شود؛ اما FK به همه‌ی actor و reason در employee dimension آن را به موجودیت شلوغ و دشوار تبدیل می‌کند (p. 267).

### بررسی Snapshot دوره‌ای headcount

![Snapshot ماهانه‌ی کارمند با ماه و سازمان و شمارش‌ها و پرداخت‌ها و مانده‌ی مرخصی](../figures/09-03.png)

*Figure 9-3 (p. 268): grain یک ردیف برای هر کارمند در هر ماه است و کلید employee نسخه‌ی معتبر پایان ماه را نشان می‌دهد.*

در این بخش، Dimensionهای month و employee و organization وضعیت پایان دوره را توصیف می‌کنند. Employee count و new hire و transfer و promotion و salary و overtime و vacation accrued و taken در fact قرار می‌گیرند. Count و مبلغ دوره additive است، اما vacation days balance مانند هر balance روی زمان semi-additive است و پس از جمع در برش‌های دیگر روی ماه average می‌شود (pp. 267–268).

### ماتریس bus فرایندهای منابع انسانی

در این بخش، Bus matrix کتاب hiring و benefits و employee management را به periodic و accumulating و transaction نگاشت می‌کند: position snapshot، requisition pipeline، hiring و onboarding؛ eligibility و application و participation؛ و headcount، compensation، accrual، review، development، discipline و separation. نوع fact پیشنهادی است و source و requirement واقعی می‌تواند طرح مکمل بخواهد (pp. 268–269).

بسیاری از فرایندها factless‌اند، ولی قرار گرفتن در fact مستقل شمارش و trend با date و position و employee و organization و benefit را آسان می‌کند. Snapshot ماهانه فقط بخشی از نیاز HR است (p. 269).

### راه‌حل‌های تحلیلی و مدل داده‌ی بسته‌ای

در این بخش، Package می‌تواند فرایندهای هسته و dimension مشترک را سریع معرفی کند، ولی abstractionهایی مانند party و generic attribute برای انعطاف vendor، واژگان مدیران را مبهم می‌کند. مدل بسته‌ای باید به زبان کسب‌وکار ترجمه شود و با master data داخلی conform شود؛ وگرنه stovepipe تازه‌ای ساخته می‌شود (pp. 270–271).

قیمت بالا تضمین dimensional modeling درست نیست و طرح بهینه‌ی capture لزوماً برای BI مناسب نیست. چند هفته گفت‌وگو با business هم نیازها را روشن می‌کند و هم مالکیت کاربر را می‌سازد؛ مدل generic بهترین کاربردش نقطه‌ی شروع مطالعه است، نه پاسخ نهایی (pp. 270–271).

### سلسله‌مراتب بازگشتی کارمند

اگر فقط نام manager لازم باشد، یک attribute کافی است. برای profile کامل مدیر، manager key می‌تواند نقش دوم employee در هر fact باشد؛ دسترسی employee و manager متقارن است، ولی همه‌ی factها باید دو کلید داشته باشند. گزینه‌ی دیگر outrigger manager روی employee dimension است (pp. 271–272).

#### ردگیری تغییر manager key درون dimension

تغییر manager کارمند اگر history لازم باشد می‌تواند type 2 باشد. اما تغییر home address مدیر نباید منجر به نسخه‌ی تازه برای همه‌ی زیردستان شود. مثال کتاب تغییر profile CEO را مثال می‌زند که در طراحی ساده می‌تواند کل employee dimension را تکثیر کند (p. 272).

اگر business فقط manager فعلی می‌خواهد، type 1 کافی است با قبول از دست رفتن تاریخ. اگر تغییر profile مدیر نباید منتشر شود، durable natural key مدیر و role-playing view محدود به current row گزینه‌ی کنترل‌شده‌تری است (pp. 272–273).

#### بررسی Drill بالا و پایین در سلسله‌مراتب مدیریت

در این بخش، OLAP parent/child برای عمق متغیر مناسب است. در relational، CONNECT BY اختصاصی یا recursive CTE برای کاربر BI معمولی مناسب نیست. Bridge برای هر manager و هر زیردست مستقیم و غیرمستقیم و یک self row ساخته می‌شود؛ levels from top و top/bottom flag انتخاب زیردرخت را ساده می‌کنند (p. 273).

![Management hierarchy bridge میان manager و employee با عمق و نشانگر بالا و پایین](../figures/09-07.png)

*Figure 9-7 (p. 273): جهت join نمایش‌داده‌شده برای drill down از manager به همه‌ی ساختار گزارش‌دهی است؛ drill up مسیر معکوس می‌خواهد.*

در این بخش، Bridge با type 2 key می‌تواند با هر تغییر profile مدیریت سریع رشد کند. Durable key رشد را به تغییر واقعی reporting relationship محدود می‌کند. برای تاریخ rollup سازمانی، effective و expiration روی bridge لازم است و query باید ساختار معتبر در event date را انتخاب کند. ساخت و حجم و پیچیدگی navigation هزینه‌ی این قدرت است (pp. 273–274).

### ویژگی چندمقداری کلیدواژه‌ی مهارت

فهرست کوتاه و ثابت مهارت می‌تواند positional attribute با دامنه‌ی روشن باشد. فهرست باز و رو به رشد به multivalued dimension نیاز دارد. در skills group bridge، کارمندان با مجموعه‌ی یکسان group key مشترک دارند و هر مهارت یک ردیف رابطه است (pp. 274–275).

پرسش Unix یا Linux با OR روی description ساده است، اما Unix و Linux شرط روی دو ردیف است و به union یا intersection در رابط سفارشی نیاز دارد. UNION برای OR و INTERSECTION برای AND در مثال کتاب استفاده می‌شود (pp. 275–276).

رشته‌ی delimiterدار مانند `|Unix|C++|` می‌تواند در outrigger مشترک یا خود employee dimension باشد. تبدیل به uppercase و استفاده‌ی delimiter در LIKE از اشتباه case و substring جلوگیری می‌کند. این طرح AND/OR را در یک SELECT آسان می‌کند، ولی count per skill را پشتیبانی نمی‌کند (pp. 276–277).

### داده‌ی questionnaire نظرسنجی

![Fact ارزیابی با نقش تاریخ ارسال و دریافت و کارمند پاسخ‌دهنده و ارزیابی‌شده و سؤال و دسته‌ی پاسخ](../figures/09-10.png)

*Figure 9-10 (p. 277): grain یک ردیف برای پاسخ یک respondent به یک question در یک survey است.*

در این بخش، Survey و question و response category امکان جست‌وجوی موضوع و تحلیل در چند پرسشنامه را می‌دهند. Survey number degenerate است و response عددی fact است. نقش respondent و reviewed employee و تاریخ sent و received نباید با هم خلط شوند. همین الگو برای رضایت مشتری و بازخورد محصول نیز قابل استفاده است (p. 277).

### بررسی Comment متنی

در این بخش، Comment آزاد را ابتدا باید به دسته‌ی قابل‌فهم مانند compliment یا complaint تجزیه کرد، ولی متن کامل معمولاً هم لازم می‌ماند. متن آزاد degenerate dimension نیست و نباید داخل fact پهن و سنگین شود؛ وگرنه تحلیل عددی متداول هزینه‌ی حمل متن را می‌پردازد (p. 278).

اگر comment تکرارشونده و cardinality کمتر از transaction باشد، comments dimension با FK مناسب است. اگر هر رویداد متن یگانه دارد، attribute روی transaction-grained dimension انتخاب می‌شود. Join متن کندتر است، ولی کاربر معمولاً پیش از خواندن comment کوئری را بسیار محدود کرده است (p. 278).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Employee dimension نوع ۲ | وضعیت دقیق و اتصال profile به فرایندها | Timestamp و دلیل تغییر و جلوگیری از event overload (pp. 263–267) |
| Snapshot ماهانه‌ی headcount | Metric دوره‌ای و برش سازمانی ساده | Balance روی ماه semi-additive است (pp. 267–268) |
| Fact مستقل برای HR event | Trend و actor و reason قابل تحلیل | تعداد star بیشتر و نیاز به bus matrix (pp. 267–269) |
| Manager outrigger | Profile مدیر بدون دو FK در هر fact | Ripple تغییر type 2 و قاعده‌ی تاریخ (pp. 271–273) |
| Management bridge | Drill مستقیم و غیرمستقیم با SQL | حجم، ETL و navigation پیچیده (pp. 273–274) |
| Skill bridge | فهرست باز و شمارش بر اساس مهارت | AND بین ردیف‌ها دشوار است (pp. 274–276) |
| Skill text string | AND/OR ساده در یک SELECT | Count per skill و نرمال‌سازی ضعیف‌تر (pp. 276–277) |
| Comment بیرون از fact | تحلیل عددی سبک و حفظ متن | Join کندتر برای خواندن متن (p. 278) |

## فراتر از کتاب

- از نظر vault «profile» و «event» را می‌توان با جهت زمان تشخیص داد: profile تا تغییر بعدی معتبر می‌ماند، اما event در لحظه‌ای رخ می‌دهد و به actor و object و دلیل خودش وصل است. این معیار از قاعده‌ی صرفِ «عدد دارد یا نه» مفیدتر است.
- درباره‌ی Ripple مدیر نشان می‌دهد نوع ۲ فقط ویژگی یک ستون نیست؛ انتخاب key در رابطه می‌تواند دامنه‌ی تغییر را به کل شبکه تعمیم دهد.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۴](04-inventory.md) periodic snapshot و bus matrix، [فصل ۵](05-procurement.md) SCD، [فصل ۷](07-accounting.md) hierarchy bridge و [فصل ۸](08-customer-relationship-management.md) multivalued bridge و timespan را پوشش می‌دهند.

> **In practice:** در reference stack، employee dimension نوع ۲ و snapshot ماهانه در Gold از یک منبع HR هماهنگ ساخته می‌شوند. Review و benefit و survey جدول فرایند مستقل دارند و employee key معتبر هنگام رویداد را می‌گیرند. Management bridge با durable key و تاریخ ساخته می‌شود و مصرف آن در view آماده قرار دارد؛ متن comment از جدول metric جدا می‌ماند.
>
> **Your turn:** تغییر نشانی CEO باعث شده برای همه‌ی کارکنان ردیف employee تازه ساخته شود و حجم dimension چند برابر شود. کدام تصمیم مدل این اثر را ساخته و چه گزینه‌ای دارید؟
>
> *Answer:* manager key به surrogate نسخه‌ی type 2 مدیر وصل است و تغییر profile مدیر به زیردستان منتشر شده است. بسته به نیاز، می‌توان durable key مدیر با view جاری یا manager key نوع ۱ را انتخاب کرد؛ اگر تاریخ سلسله‌مراتب لازم است، bridge با durable key و effective/expiration مستقل ساخته می‌شود (pp. 272–274).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **چرا factless transaction برای هر تغییر profile در طرح اولیه حذف می‌شود؟**

   *Answer:* همان تغییر یک ردیف type 2 هم می‌سازد؛ بنابراین fact و dimension هم‌تعداد و تقریباً همیشه join می‌شوند. غنی‌سازی dimension با change reason و timestamp همان پرسش‌ها را ساده‌تر پاسخ می‌دهد (pp. 263–265).

2. **کدام تغییرها بهتر است به جای employee dimension، fact مستقل داشته باشند؟**

   *Answer:* review و benefit participation و professional development و رویدادهایی با date و reviewer و approver و reason مستقل؛ نتیجه‌ی مهم آن‌ها می‌تواند هم‌زمان در profile منعکس شود (p. 267).

3. پرسش: **Grain و قاعده‌ی زمانی headcount snapshot چیست؟**
   - [ ] یک ردیف برای هر تغییر profile و مانده‌ی additive روی ماه
   - [x] یک ردیف برای هر کارمند در هر ماه، با profile پایان ماه و مانده‌ی semi-additive
   - [ ] یک ردیف برای هر سازمان در کل تاریخ و همه‌ی measureهای additive

   *Answer:* Employee key معتبر پایان آخرین روز ماه انتخاب می‌شود و balance پس از جمع در برش‌های دیگر روی month average می‌شود (pp. 267–268).

4. **چرا تغییر profile CEO می‌تواند کل employee dimension را تکثیر کند؟**

   *Answer:* اگر manager key به نسخه‌ی type 2 مدیر وصل و خود نوع ۲ باشد، surrogate جدید مدیر به ردیف همه‌ی زیردستان مستقیم و غیرمستقیم سرایت می‌کند (p. 272).

5. پرسش: **Bridge سلسله‌مراتب با durable key چه مشکلی را کم می‌کند؟**

   *Answer:* ردیف رابطه فقط با تغییر reporting relationship تغییر می‌کند، نه با هر تغییر attribute در profile؛ effective و expiration تاریخ ساختار را حفظ می‌کنند (pp. 273–274).

6. **متن آزاد survey کجا ذخیره می‌شود؟**

   *Answer:* در comments dimension برای متن تکرارشونده یا transaction-grained dimension برای متن یگانه؛ داخل fact نمی‌رود تا کوئری متداول metric سنگین نشود (p. 278).
