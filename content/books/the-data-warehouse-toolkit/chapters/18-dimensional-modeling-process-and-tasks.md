---
book: the-data-warehouse-toolkit
chapter: 18
title: "Dimensional Modeling Process and Tasks"
pages: "429–442"
translated_title: "فرایند و کارهای مدل‌سازی ابعادی"
lang: fa
---

# فصل ۱۸: فرایند و کارهای مدل‌سازی ابعادی

[فصل ۱۷: مرور چرخه‌ی حیات Kimball →](17-kimball-dw-bi-lifecycle-overview.md) · [کتاب](../README.md) · [فصل ۱۹: زیرسیستم‌ها و تکنیک‌های ETL ←](19-etl-subsystems-and-techniques.md)

## خلاصه

فصل ۱۸ الگوهای مدل‌سازی را به روش کار مشارکتی تبدیل می‌کند. مدل از bus matrix و business requirements شروع می‌شود، با bubble chart در سطح grain و dimension توافق می‌سازد، سپس جدول‌به‌جدول و ستون‌به‌ستون با data profiling تکمیل می‌شود. Review با IT و business و worksheet تفصیلی و issues log، مدل را هم برابر نیاز و هم برابر واقعیت source اعتبارسنجی می‌کنند.

## نکته‌های کلیدی

- **نماینده‌ی کسب‌وکار عضو تیم طراحی است**: مشارکت فعال و data stewardship احتمال پاسخ مدل به نیاز واقعی و اجماع روی conformed dimension را افزایش می‌دهد (pp. 429–432).
- **فرایند iterative است، نه خطی**: high-level model، detailed development، review و documentation در چند pass اصلاح و با نیاز و source آزموده می‌شوند (pp. 429–430).
- **نمودار bubble chart قرارداد grain است**: هر fact با grain و dimension اصلی برای مخاطب غیرفنی روشن می‌شود و dimension ناسازگار باعث حذف، تغییر grain یا طرح چندمقداری می‌شود (pp. 435–436).
- **جزئیات dimension پیش از fact نوشته می‌شود**: attribute و source و definition و business rule و SCD type پیش از نهایی‌شدن metric و key مشخص می‌شود (pp. 436–439).
- **کار profiling به‌جای مستند قدیمی خود source را آزمایش می‌کند**: structure و content و relationship واقعی، امکان populate و هزینه‌ی cleaning را آشکار می‌سازد (p. 433).
- **دو خروجی اصلی worksheet و issues log‌اند**: مدل باید برای ETL قابل‌ساخت و برای business قابل‌فهم باشد و مسئله‌ی حل‌نشده نباید در جلسه گم شود (pp. 437–439).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش مرور فرایند مدل‌سازی — p. 429
- بخش سازماندهی — p. 431
  - بخش شناسایی شرکت‌کننده‌ها به‌ویژه نمایندگان business — p. 431
  - بخش مرور business requirements — p. 432
  - بخش استفاده از modeling tool — p. 432
  - بخش استفاده از data profiling tool — p. 433
  - بخش استفاده یا ایجاد naming convention — p. 433
  - بخش هماهنگی calendar و facility — p. 433
- بخش طراحی مدل ابعادی — p. 434
  - بخش اجماع روی bubble chart سطح بالا — p. 435
  - بخش توسعه‌ی مدل ابعادی تفصیلی — p. 436
  - بخش review و اعتبارسنجی مدل — p. 439
  - بخش نهایی‌سازی مستند طراحی — p. 441
- بخش جمع‌بندی — p. 441

## یادداشت‌ها

مدل‌سازی خوب حاصل همکاری business و data steward و source expert و مدل‌ساز است. هدف فقط diagram زیبا نیست: مدل باید requirement را پاسخ دهد، داده‌ی لازم برای populate موجود باشد و ETL source-to-target mapping روشن دریافت کند. برای یک business process، کتاب زمان معمول سه تا چهار هفته را با وابستگی به تجربه و requirement و source و conformed dimension موجود ذکر می‌کند (pp. 429–430).

### مرور فرایند مدل‌سازی

![جریان آماده‌سازی و مدل سطح بالا و توسعه‌ی تفصیلی و اعتبارسنجی و مستند نهایی](../figures/18-01.png)

*Figure 18-1 (p. 430): چرخه‌ی iterate and test بین توسعه و review، ماهیت غیرخطی فرایند را نشان می‌دهد.*

آماده‌سازی از ماتریس bus به یک مدل سطح بالا می‌رسد. بعد اول برای dimensionها و سپس برای factها جزئیات نوشته می‌شود: ویژگی، تعریف، مقدارهای مجاز، منبع، رابطه، کیفیت و تبدیل. خروجی‌های اصلی مدل سطح بالا، طراحی تفصیلی هر dimension و fact، و فهرست مسئله‌های باز هستند (pp. 429–430).

هر pass شکاف را پر و جزئیات را بیشتر می‌کند. Expert بیرونی باید تیم را facilitate کند، نه اینکه چند هفته غایب شود و طرح تمام‌شده تحویل دهد؛ تیم باید trade-off را بفهمد و مدل بعدی را مستقل پیش ببرد (pp. 430–431).

### سازماندهی

آماده‌سازی هم منابع و هم logistics را شامل می‌شود. بدون مشارکت و زمان و ابزار مناسب، جلسه‌ی طراحی به بحث پراکنده تبدیل می‌شود (p. 431).

#### شناسایی شرکت‌کننده‌ها به‌ویژه نمایندگان business

هیچ فردی هم requirement کامل و هم ویژگی source را به‌تنهایی نمی‌داند. Modeler فرایند و deliverable را هدایت می‌کند، ولی SME کسب‌وکار همکاری فعال دارد؛ بسیاری از او همان کسانی‌اند که پیش‌تر source را به تحلیل ارزشمند تبدیل کرده‌اند. هزینه‌ی مشارکت بیشتر با غنای طرح توجیه می‌شود (p. 431).

کارشناس منبع و نماینده‌ی DBA و ETL هم باید در جلسه باشند. هدف این نیست که ETL ساده شود و پیچیدگی به BI برسد؛ برعکس، پیچیدگی را back room می‌پذیرد تا لایه‌ی presentation ساده و قابل‌پیش‌بینی بماند (p. 431).

هر conformed dimension به governance و stewardship فعال نیاز دارد. مشکل اصلی تعریف مشترک، سازمانی و سیاسی است تا فنی. Data steward نام و definition و value مشترک را با گروه‌ها توافق می‌کند؛ بدون آن، label اختصاصی هر گروه integrated truth را ناممکن می‌سازد (pp. 431–432).

#### مرور business requirements

مدل‌ساز باید requirement را به مدل منعطف برای طیف وسیعی از تحلیل تبدیل کند، نه فقط report جاری. حذف مرور، طراحی را صرفاً source-driven می‌کند و ارزش افزوده‌ای را که source فعلاً ندارد نادیده می‌گیرد (p. 432).

#### استفاده از modeling tool

صفحه‌ی spreadsheet در آغاز به‌سبب تغییر سریع مناسب است. پس از پایداری مدل، ابزار سازمانی می‌تواند forward engineer و ساخت table و index و partition و view را کمک کند؛ ابزار جای اجماع معنایی را نمی‌گیرد (pp. 432–433).

#### استفاده از data profiling tool

کار profiling با query، محتوای واقعی و relationship و derivation را بررسی می‌کند و به documentation ناقص یا قدیمی تکیه نمی‌کند. هدف اثبات وجود داده‌ی قابل‌استفاده یا حداقل شناخت flaw قابل‌مدیریت و کار لازم برای تبدیل است. SQL ساده یا ابزار تخصصی هر دو می‌توانند این نقش را داشته باشند (p. 433).

#### استفاده یا ایجاد naming convention

نام table و column رابط BI است. Description در مدل شاید روشن باشد، اما در report چیزی نمی‌گوید. نام باید descriptive و consistent و برای business معنادار باشد، چون گروه‌ها ممکن است برای یک نام معنای متفاوت و برای یک معنا نام متفاوت داشته باشند (p. 433).

استاندارد سه‌بخشی prime word و qualifier و class word نمونه‌ی کتاب است. Convention موجود باید در صورت نیاز برای نام business-friendly توسعه یابد و در نبود آن هنگام modeling ایجاد شود (p. 433).

#### هماهنگی calendar و facility

جلسه‌ی دو تا سه ساعته صبح و عصر برای سه یا چهار روز هفته واقع‌بینانه‌تر از رزرو تمام‌روز است. زمان بین جلسات برای profiling و clarification و به‌روزرسانی documentation استفاده می‌شود. Conformed dimension موجود زمان را کم می‌کند چون تیم بیشتر روی metric تمرکز می‌کند (pp. 433–434).

اتاق اختصاصی و whiteboard و flip chart و projector امکان کار پیوسته و review مؤثر می‌دهد. این logistics بخشی از طراحی است، نه کار اداری جدا از کیفیت مدل (p. 434).

### طراحی مدل ابعادی

چهار تصمیم اصلی همان‌ها هستند: process، grain، dimension و fact. اولویت‌بندی فصل ۱۷ ردیف ماتریس bus را انتخاب می‌کند. بعد مدل سطح بالا، طراحی تفصیلی، بازبینی و مستندسازی می‌آید. تیم مدام میان نیاز کسب‌وکار و جزئیات منبع رفت‌وبرگشت دارد؛ شاید لازم باشد پیش از شروع، واژه‌های مشترک را به همه آموزش دهید (pp. 434–435).

#### اجماع روی bubble chart سطح بالا

![Bubble chart سفارش با grain یک ردیف برای هر line و نقش‌های customer و date](../figures/18-02.png)

*Figure 18-2 (p. 435): مدل entity-level، grain و dimension اصلی orders را پیش از ورود به ستون‌ها روشن می‌کند.*

پیش‌نویس از bus matrix ساخته می‌شود و بهتر است همه‌ی تیم در ساخت آن مشارکت داشته باشند. Grain هم نیاز و هم امکان source را در نظر می‌گیرد؛ یک ردیف matrix ممکن است چند bubble chart با fact و grain متفاوت بسازد (pp. 435–436).

پس از grain، dimension اصلی آشکار می‌شود و dimension نامتناسب سه انتخاب دارد: حذف، تغییر grain یا راه‌حل multivalued. Bubble chart برای توافق پیش از جزئیات و ارتباط با stakeholder مفید است و ترتیب dimension در chartهای مرتبط بهتر است سازگار بماند (p. 436).

#### توسعه‌ی مدل ابعادی تفصیلی

تیم منظم جدول‌به‌جدول و column-by-column پیش می‌رود و business درباره‌ی attribute و filter و grouping و label و metric بازخورد می‌دهد. شروع با dimension ساده مانند date موفقیت اولیه و همکاری می‌سازد؛ سپس fact طراحی می‌شود (p. 436).

هر conformed dimension باید در کل سازمان پذیرفته شود. data steward و تحلیلگر کسب‌وکار سر نام و تعریف توافق می‌کنند و گاهی کمیته‌ی governance اختلاف را حل می‌کند. نیاز به junk یا mini-dimension شاید فقط وقتی معلوم شود که به جزئیات طراحی رسیده‌اید (p. 437).

هر fact باید با grain خودش بخواند. profiling تعداد و مبلغ‌های پایه را پیدا می‌کند، ولی متریک‌های محاسبه‌شده‌ای را هم که کسب‌وکار می‌خواهد اضافه کنید. برای هر ویژگی dimension، نوع SCD را با steward تعیین کنید و با کمک کارشناس منبع، اصلاح خطا را از تغییر واقعی جدا کنید (p. 437).

هر dimension و هر fact یک worksheet جدا می‌گیرد که دست‌کم نام، توضیح، نمونه‌ی مقدار و نوع SCD را دارد. برای fact، کلیدهای خارجی، degenerate dimensionها، و additive یا semi-additive یا non-additive بودن هر اندازه هم نوشته می‌شود. نمونه‌ی کتاب سیستم و جدول و فیلد منبع، نوع داده و قاعده‌ی ETL را هم کنار مقصد می‌آورد؛ پس همین worksheet اولین نگاشت منبع به مقصد است. تیم فیزیکی بعداً نام و نوع داده و کلید فیزیکی را کامل می‌کند (pp. 437–439).

مسئله‌ها و تعریف‌ها و تبدیل‌ها و مشکل‌های کیفیت داده در issues log با مالک ثبت و در پایان هر session مرور می‌شود. Bus matrix با fact و dimension تازه یا split/combine به‌روز می‌ماند و می‌تواند grain و metric را نیز نشان دهد (p. 439).

#### بررسی Review و اعتبارسنجی مدل

بازبینی سه گروه مخاطب دارد: IT همراه کارشناس منبع و DBA، کاربران حرفه‌ای تحلیل که در تیم نیستند، و کاربران بیشتری از کسب‌وکار. هدف این است که مدل هم با دانش فنی و هم با نیاز واقعی آزموده شود (pp. 439–440).

بازبینی IT با آموزش مفهوم‌های dimensional شروع می‌شود تا کسی مدل را فقط با معیار 3NF نسنجد. جلسه از ماتریس bus به bubble chart می‌رود و بیشتر وقتش صرف worksheetها و مسئله‌های باز می‌شود. تغییرها و پیشنهادها را بنویسید (p. 440).

بازبینی کاربران اصلی شبیه بازبینی IT است؛ اگر این کاربران عضو تیم باشند، شاید لازم نباشد یا با آن یکی شود. بازبینی گسترده‌تر کسب‌وکار هم آموزش است و هم آزمون: ماتریس bus، bubble chart، dimensionهای مهمی مثل مشتری و محصول، و چند نمونه از پرسش‌هایی که مدل پاسخ می‌دهد مرور می‌شود (pp. 440–441).

![Hierarchy محصول برای توضیح مسیر drill از department و category و brand تا SKU](../figures/18-04.png)

*Figure 18-4 (p. 441): رابطه‌ی سلسله‌مراتبی attribute برای کاربر business مسیر drill را بدون جزئیات فیزیکی نشان می‌دهد.*

#### نهایی‌سازی مستند طراحی

مستند نهایی از working paper تیم شامل description کوتاه پروژه، high-level diagram، worksheet تفصیلی هر fact و dimension و open issue است. مستند، وضعیت واقعی توافق و مسئله‌ی باقی‌مانده را منتقل می‌کند، نه تصویر ایده‌آل بدون بده‌بستان (p. 441).

### جمع‌بندی

مدل‌سازی کاری مشارکتی و تکرارشونده است: از ماتریس bus به مدل موجودیت‌ها و بعد به تعریف، منبع، رابطه، کیفیت و تبدیل می‌رسد. توافق سر نام و فرمول بیشتر کار سیاسی است تا فنی. بازبینی نهایی مدل را هم با نیاز کسب‌وکار می‌سنجد و هم با واقعیت داده (pp. 441–442).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| مشارکت business در همه‌ی جلسات | مدل کامل‌تر و acceptance بیشتر | زمان و هماهنگی بیشتر (pp. 429–432) |
| پیچیدگی در ETL به‌جای BI | Presentation ساده و قابل‌پیش‌بینی | Back room پیچیده‌تر (p. 431) |
| Spreadsheet در آغاز | تغییر سریع در iteration | انتقال بعدی به modeling tool (pp. 432–433) |
| Bubble chart پیش از جزئیات | اجماع روشن بر grain و scope | هنوز attribute و mapping را پوشش نمی‌دهد (pp. 435–436) |
| Dimension-first | تعریف context پیش از metric | نیاز به governance و profiling مداوم (pp. 436–439) |
| Review چندمخاطبی | آزمون IT و power user و business | آموزش و ثبت تغییر بیشتر (pp. 439–441) |

## فراتر از کتاب

- از نظر vault bubble chart نوع سبک و مؤثر interface contract است: پیش از آنکه SQL نوشته شود، مشخص می‌کند یک ردیف چه معنایی دارد و چه contextای می‌تواند داشته باشد. Worksheet سپس این قرارداد را تا source و SCD و additive behavior گسترش می‌دهد و review نشان می‌دهد قرارداد برای مصرف‌کننده واقعی قابل‌فهم است یا نه.
- درباره‌ی Open issue بخشی از مدل است، نه حاشیه‌ی مدیریت پروژه. تعریف نامشخص یا key غیرقابل‌اعتماد می‌تواند همان‌قدر روی معنای dashboard اثر بگذارد که datatype یا join؛ پنهان‌کردن آن در پایان جلسه، ریسک را حذف نمی‌کند.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۳](03-retail-sales.md) چهار تصمیم مدل‌سازی، [فصل ۴](04-inventory.md) conformed dimension و bus matrix، [فصل ۱۶](16-insurance.md) detailed implementation matrix، [فصل ۱۷](17-kimball-dw-bi-lifecycle-overview.md) جای این کار در Lifecycle و [فصل ۲۰](20-etl-system-design-and-development-process-and-tasks.md) ادامه‌ی mapping به ETL را پیوند می‌دهند.

> **In practice:** در reference stack، worksheet به issue و مدل dbt نسخه‌دار در GitLab تبدیل می‌شود و نام و grain و source-to-target mapping در merge request بررسی می‌گیرد. Profiling روی replica و sample واقعی، uniqueness و freshness و schema drift را آشکار می‌کند؛ conformed dimension در Silver و fact اتمی در Gold با dbt ساخته و با dbt test سنجیده می‌شوند. Stakeholderهای product و finance و risk در review معنای metric مشارکت دارند و open issue صاحب مشخص دارد.
>
> **Your turn:** مدل‌ساز از روی schema منبع یک fact ساخته، اما stakeholder می‌گوید metric موردنیازش در source نیست. کدام مرحله جا افتاده است؟
>
> *Answer:* مرور business requirements پیش از طراحی؛ مدل نباید فقط source-driven باشد و باید ارزش افزوده‌ی لازم business را نیز مشخص کند، سپس امکان derive یا تأمین داده بررسی شود (p. 432).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **سه خروجی اصلی فرایند مدل‌سازی چیست؟**

   *Answer:* High-level dimensional model، detailed dimension و fact table design و issues log؛ requirement و bus matrix ورودی اصلی‌اند (p. 430).

2. **اگر dimension پیشنهادی با grain fact هم‌خوان نباشد چه انتخاب‌هایی وجود دارد؟**
   - [ ] همیشه dimension را به fact اضافه می‌کنیم
   - [x] حذف dimension، تغییر grain یا راه‌حل multivalued
   - [ ] همیشه fact را normalize می‌کنیم

   *Answer:* اعلام grain معیار سازگاری است و سه راه طراحی دارد، نه افزودن بی‌قید کلید (p. 436).

3. **چرا detailed design با dimension ساده شروع می‌شود؟**

   *Answer:* موفقیت اولیه و آموزش فرایند و همکاری تیم را آسان می‌کند؛ سپس attribute و metric پیچیده‌تر بررسی می‌شود (p. 436).

4. **صفحه‌ی worksheet تفصیلی برای fact چه چیزی فراتر از نام و description دارد؟**

   *Answer:* Foreign key و degenerate dimension و additive یا semi-additive یا non-additive بودن fact و mapping منبع و قاعده‌ی لازم را مشخص می‌کند (pp. 437–439).

5. **چرا IT review با bus matrix و آموزش شروع می‌شود؟**

   *Answer:* Scope و conformed dimension و architecture را روشن می‌کند و از اعمال ناخودآگاه قاعده‌ی 3NF به presentation ابعادی جلوگیری می‌کند (p. 440).

6. **چرا conformed dimension مسئله‌ای بیشتر سیاسی است تا فنی؟**

   *Answer:* گروه‌ها باید از label و rule اختصاصی به نام و تعریف و مقدار مشترک برسند؛ اجماع سازمانی پیش‌شرط integrated data است (pp. 431–432).

7. **مدل را دو نفر از IT در یک هفته کشیده‌اند و در اولین نمایش، کاربر می‌گوید «ما به این نمی‌گوییم مشتری». کدام گام جا افتاده است؟**

   *Answer:* نماینده‌ی کسب‌وکار باید عضو تیم طراحی باشد (pp. 429–432). با bubble chart شروع کنید تا grain و dimensionها پیش از جزئیات برای مخاطب غیرفنی روشن شود (pp. 435–436).
