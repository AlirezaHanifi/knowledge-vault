---
book: the-data-warehouse-toolkit
chapter: 11
title: "Telecommunications"
pages: "297–310"
translated_title: "مخابرات"
lang: fa
---

# فصل ۱۱: مخابرات

[فصل ۱۰: خدمات مالی →](10-financial-services.md) · [کتاب](../README.md) · [فصل ۱۲: حمل‌ونقل ←](12-transportation.md)

## خلاصه

فصل ۱۱ به‌جای طراحی از صفر، یک schema صورتحساب مخابراتی را بازبینی می‌کند. Grain باید از «هر bill» به «هر service line روی هر bill» اصلاح شود، bill dimension تقریباً هم‌اندازه‌ی fact به degenerate تبدیل شود و snowflake و کد و YTD از مسیر مصرف حذف شوند. چک‌لیست فصل برای بازبینی هر مدل ابعادی قابل‌استفاده است و بخش پایانی هزینه‌ی واقعی remodel و خطر abstraction جغرافیایی را نشان می‌دهد.

## نکته‌های کلیدی

- **طرح از ترکیب نیاز و واقعیت source ساخته می‌شود**: requirement بدون profiling داده‌ی غیرقابل‌تأمین و source بدون business حذف نیاز مهم را نتیجه می‌دهد (p. 300).
- **یادآوری:** **Grain اولین پرسش بازبینی است**: پاسخ ناسازگار تیم به معنای یک ردیف، هر تصمیم بعدی را بی‌پایه می‌کند (pp. 300–301).
- **یادآوری:** **Factها grain یکسان دارند**: YTD و aggregate مخلوط با رویداد، double count می‌سازد و text قابل‌فیلتر به dimension می‌رود (p. 301).
- **یادآوری:** **Dimension سلسله‌مراتب را denormalize می‌کند**: snowflake و rollup row با level و centipede، فهم و اجرا را خراب می‌کنند (pp. 301–302).
- **یادآوری:** **Bill number degenerate است**: شماره‌ی operational در fact و bill date در date dimension می‌آید، نه در dimension هم‌تعداد fact (pp. 303 و 307).
- **یادآوری:** **Decode داده است، نه منطق پراکنده BI**: surrogate key و description مشترک و conformed dimension بین فرایندها لازم‌اند (pp. 303–304).
- **یادآوری:** **Remodel تصمیم هزینه–فایده است**: بازسازی تاریخ type 2 و recast کلید fact و تغییر BI می‌تواند گران‌تر از نگه‌داشتن موقت طرح ناقص باشد (p. 309).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش مطالعه‌ی موردی مخابرات و ماتریس bus — p. 297
- بخش ملاحظات عمومی بازبینی طراحی — p. 299
  - بخش توازن نیاز کسب‌وکار و واقعیت source — p. 300
  - بخش تمرکز بر فرایند کسب‌وکار — p. 300
  - بخش granularity — p. 300
  - بخش grain واحد برای factها — p. 301
  - بخش grain و سلسله‌مراتب dimension — p. 301
  - بخش date dimension — p. 302
  - بخش degenerate dimension — p. 303
  - بخش surrogate key — p. 303
  - بخش decode و description در dimension — p. 303
  - بخش تعهد به conformity — p. 304
- بخش راهنمای بازبینی طراحی — p. 304
- بخش بحث تمرین طرح پیش‌نویس — p. 306
- بخش remodel ساختار داده‌ی موجود — p. 309
- بخش dimension موقعیت جغرافیایی — p. 310
- بخش جمع‌بندی — p. 310

## یادداشت‌ها

پروژه‌ی مخابراتی از business requirement و sponsorship مناسب شروع شده و bus matrix دارد؛ با این حال schema اولیه ایراد دارد. این تفکیک مهم است: فرایند درست، تضمین مدل درست نیست و design review باید بی‌طرف و دقیق انجام شود (pp. 297–299).

### مطالعه‌ی موردی مخابرات و ماتریس bus

در این بخش، Matrix شامل purchasing و inventory و activation و sales و promotion و call detail و billing و support و repair است. Billing برای ارزش کوتاه‌مدت و feasibility بهتر از call/message detail انتخاب شده است. هر service line در هر ماه usage و charge خودش را دارد، هر مشتری می‌تواند چند line داشته باشد و rate plan و sales organization برای هر line روی bill مشخص است (pp. 297–299).

![طرح اولیه‌ی billing با bill dimension و service line پنهان و snowflake کانال و کد متنی و YTD](../figures/11-02.png)

*Figure 11-2 (p. 299): پیش‌نویس پیش از بازبینی؛ grain اعلام‌شده یک ردیف برای هر bill در ماه است، ولی metricها در سطح service line‌اند.*

### ملاحظات عمومی بازبینی طراحی

#### توازن نیاز کسب‌وکار و واقعیت source

در این بخش، Requirement و profiling باید هم‌زمان انجام شوند. مدل صرفاً requirementمحور ستون غیرقابل‌استخراج و مدل صرفاً sourceمحور تحلیل ناقص می‌سازد. هدف نه کپی source و نه فهرست خواسته‌ها، بلکه مدل شدنی و مفید است (p. 300).

#### تمرکز بر فرایند کسب‌وکار

در این بخش، Fact اتمی باید رویداد فرایند اصلی را توصیف کند، نه قالب یک گزارش امروزی. Aggregate و accumulating snapshot و consolidated و subset برای security مکمل‌اند و پس از پایه‌ی process-centric ساخته می‌شوند؛ مدل گزارش‌محور با تغییر کوچک پرسش شکننده می‌شود (p. 300).

#### Granularity

در این بخش، Grain باید دقیق و توافق‌شده باشد. اتمی‌ترین سطح در فرایند انتخاب‌شده انعطاف filter و rollup را می‌دهد، حتی اگر کاربر معمولاً خلاصه می‌بیند. معنای اتمی نسبت به همان process سنجیده می‌شود، نه اتمی‌ترین داده‌ی کل سازمان (pp. 300–301).

#### بررسی Grain واحد برای factها

در این بخش، YTD یا total از grain دیگر روی ردیف اتمی perfectly additive نیست و با چند تاریخ double count می‌شود. Text و flag رمزگذاری‌شده هم در fact فضا و مصرف را خراب می‌کند؛ surrogate key به dimension با description و rollup جایگزین می‌شود (p. 301).

#### بررسی Grain و سلسله‌مراتب dimension

هر dimension در هر fact یک مقدار و هر attribute در ردیف dimension یک مقدار دارد. Many-to-one داخل dimension denormalize می‌شود. Normalization برای integrity در ETL مجاز است، ولی در presentation فهم و performance را کم می‌کند (p. 301).

در این بخش، FK جدا برای brand و category در fact به centipede می‌انجامد و حدود بیش از ۲۰ FK باید بازبینی ترکیب dimension را تحریک کند. Snowflake صرفاً برای صرفه‌جویی دیسک معمولاً توجیه ندارد. Outrigger استثناست، نه قاعده (pp. 301–302).

ردیف product و brand در یک dimension با level attribute نیز توصیه نمی‌شود؛ فراموش‌کردن فیلتر level در هر dimension، rollup و atomic را با هم جمع و overcount می‌سازد (p. 302).

#### Date dimension

هر fact حداقل یک FK به date dimension صریح با نقش معنادار دارد. دوازده bucket ماهانه روی یک ردیف، ظرفیت ثابت، null و منطق calendar در application می‌سازد؛ هر دوره باید ردیف جدا باشد (pp. 302–303).

#### Degenerate dimension

در این بخش، Order و invoice و bill number معمولاً degenerate‌اند و date و customer به FK مستقیم fact می‌روند. Dimension با تعداد ردیف نزدیک fact هشدار degenerate پنهان است (p. 303).

#### Surrogate key

در این بخش، Surrogate key برای PK همه‌ی dimensionها توصیه می‌شود و date باثبات استثناست. Operational identifier به‌عنوان natural key باقی می‌ماند و مسئولیت نگاشت تاریخ و ادغام را به source نمی‌سپارد (p. 303).

#### بررسی Decode و description در dimension

در این بخش، Identifier با نام خوانا و decode همراه می‌شود. کاربر معمولاً کد را حفظ نمی‌کند و semantic layer تنها محل decode نباید باشد؛ decode در database بین چند BI tool مشترک است و تغییر آن data-driven می‌شود. اگر source توصیف ندارد، data steward باید نگهداری مستمر را بپذیرد (pp. 303–304).

#### تعهد به conformity

در این بخش، Conformed dimension صرف‌نظر از معماری DW، شرط یکپارچگی و consistency است. بدون تعهد مشترک، مدل‌های process-centric نیز stovepipe ناسازگار تولید می‌کنند. MDM عملیاتی می‌تواند ساخت و انتشار dimension مشترک را آسان کند (p. 304).

### راهنمای بازبینی طراحی

بازبینی مؤثر به modeler و BI developer و نماینده‌ی آگاه business با تعداد کنترل‌شده نیاز دارد. Facilitator، scope مشخص، زمان پیوسته‌ی دو روزه، فضای ثابت و whiteboard و تکلیف پیشینی‌ی پنج نگرانی با جمله‌ی کامل، مشارکت را آماده می‌کند (pp. 304–305).

در جلسه، دفاع از تصمیم قبلی و حواس‌پرتی کنار می‌رود. ابتدا مدل فعلی برای همه روشن می‌شود، scribe تصمیم‌ها را ثبت می‌کند و بازبینی از bus matrix به process و grain و fact و dimension پیش می‌رود. Sample row با مقدار واقعی اختلاف برداشت را آشکار می‌کند و پایان جلسه assignment و due date دارد (pp. 305–306).

پس از جلسه، مسئول مسئله‌ی باز تعیین و cost/benefit اقدام‌ها ارزیابی می‌شود. کتاب بازبینی مجدد هر ۱۲ تا ۲۴ ماه را پیشنهاد می‌کند؛ تغییر مدل با بلوغ نیاز نشانه‌ی شکست نیست (p. 306).

### بحث تمرین طرح پیش‌نویس

در این بخش، Grain واقعی یک ردیف برای هر service line روی هر bill است، چون minutes و messages و data و charge برای هر line متفاوت است. Service line key از bill dimension به fact منتقل می‌شود. Bill dimension حتی پس از این اصلاح تقریباً هم‌تعداد fact می‌ماند؛ bill number degenerate و bill date نقش date dimension می‌شود (p. 307).

در این بخش، Sales channel در sales organization denormalize و FK اضافی حذف می‌شود. Rate plan type code و description به rollup rate plan dimension منتقل می‌شوند. Customer و sales organization و rate plan با وجود many-to-one به line جدا می‌مانند تا service line dimension میلیون‌ردیفی بیشتر باد نکند (p. 307).

در این بخش، Surrogate key یکسان‌سازی، operational code با description همراه و YTD حذف می‌شود. YTD با constraint روی year در date یا توان BI محاسبه می‌شود (p. 308).

![طرح اصلاح‌شده با grain خط سرویس و bill degenerate و تاریخ صریح و surrogate key و channel تخت](../figures/11-03.png)

*Figure 11-3 (p. 308): prior month و YTD دیگر روی ردیف نیستند و service line و customer و plan و سازمان فروش کلید مستقل دارند.*

### بررسی Remodel ساختار داده‌ی موجود

افزودن attribute نوع ۱ بدون backfill نسبتاً ساده است، ولی Not Available تاریخی می‌تواند تحلیل را محدود کند. Type 2 تاریخ‌دار به ردیف dimension تاریخی و recast ردیف fact برای کلید درست در زمان رویداد نیاز دارد و کار بسیار بیشتری است (p. 309).

در این بخش، Conformed dimension تازه نیز حداقل reprocess کل fact برای نگاشت کلید می‌خواهد. View می‌تواند بخشی از ضربه‌ی BI را جذب کند، ولی همیشه کافی نیست. اصلاح، decommission و بازسازی یا حتی نگه‌داشتن موقت ساختار ناقص سه نتیجه‌ی ممکن cost/benefit‌اند. Migration source یا BI catalyst مناسبی برای remodel است (p. 309).

### بررسی Dimension موقعیت جغرافیایی

استانداردسازی street و city و postal و latitude/longitude در back room ارزشمند و geo-coding برای نقشه مفید است. اما یک master location dimension که به line و equipment و network و real estate و customer وصل شود لزوماً presentation خوبی نیست (p. 310).

موقعیت معمولاً attribute داخل dimension معنادار خودش است؛ overlap آدرس بین موجودیت‌ها کم است و جدول انتزاعی مشترک join و حجم اضافه می‌کند. Abstraction در ETL قابل‌قبول‌تر از BI presentation است (p. 310).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Grain اتمی service line | Filter و rollup دلخواه و metric درست | حجم بیشتر از bill header (pp. 300–301 و 307) |
| Denormalized dimension | فهم و join ساده | تکرار توصیفی کنترل‌شده (pp. 301–302) |
| Decode در database | Label مشترک بین ابزارها | نگهداری steward برای description بدون source (pp. 303–304) |
| Conformed dimension | Drill across و معنای مشترک | Governance و reprocess مدل موجود (pp. 304 و 309) |
| بازبینی دومرحله‌ای | اصلاح با پذیرش business | زمان متمرکز و پیگیری action (pp. 304–306) |
| Remodel تاریخی | Profile و کلید دقیق در زمان رویداد | Backfill و recast fact و تغییر BI (p. 309) |
| Location درون dimension معنادار | Presentation قابل‌فهم و مسیر کوتاه | استانداردسازی جدا در ETL همچنان لازم است (p. 310) |

## فراتر از کتاب

- از نظر vault design review باید ادعای grain را با چند sample row آزمون کند، نه فقط با جمله‌ی مستند. اگر دو service line روی یک bill مقدار minutes متفاوت دارند، grain bill header دیگر قابل‌دفاع نیست.
- درباره‌ی Dimension هم‌اندازه‌ی fact یک heuristic بسیار قوی است: لزوماً همیشه اشتباه نیست، ولی باید بپرسد آیا شماره‌ی operational با چند descriptor واقعاً موجودیت مستقل است یا degenerate dimension.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۳](03-retail-sales.md) grain و surrogate و snowflake، [فصل ۶](06-order-management.md) degenerate و junk و audit، [فصل ۷](07-accounting.md) YTD و [فصل ۱۸](18-dimensional-modeling-process-and-tasks.md) فرایند طراحی و بازبینی را تکمیل می‌کنند.

> **In practice:** در reference stack، بازبینی مدل Gold با sample row و profiling منبع انجام می‌شود. Grain هر fact در مستند و آزمون داده ثابت می‌شود، decode در dimension قرار می‌گیرد و YTD در query محاسبه می‌شود. Remodel تاریخی پیش از اجرا با هزینه‌ی backfill و recast کلید و اثر بر dashboard ارزیابی می‌شود و view برای کاهش شکست مصرف استفاده می‌شود.
>
> **Your turn:** جدول billing یک ردیف برای هر bill دارد، اما دو service line روی یک bill minutes و charge متفاوت دارند. سه اصلاح اول چیست؟
>
> *Answer:* Grain به یک ردیف برای هر service line روی هر bill تغییر می‌کند، service line key به fact می‌آید و bill number به degenerate dimension تبدیل می‌شود؛ bill date نیز FK به نقش date dimension است (p. 307).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **اولین پرسش design review چیست و چرا؟**

   *Answer:* Grain یک ردیف fact چیست؛ بدون توافق دقیق، انتخاب measure و dimension و کلید و additivity مبنا ندارد (pp. 300–301).

2. **چرا YTD از fact اصلاح‌شده حذف شد؟**
   - [ ] چون مبلغ سرویس دیگر لازم نیست
   - [x] چون grain متفاوت و خطای double count دارد و از date یا BI محاسبه می‌شود
   - [ ] چون باید به bill dimension برود

   *Answer:* فیلتر year روی date یا قابلیت BI مقدار to-date را بدون ستون خطرناک اتمی می‌سازد (pp. 301 و 308).

3. **چرا bill dimension به bill number degenerate تبدیل شد؟**

   *Answer:* تعداد ردیف آن تقریباً برابر fact بود و date و line جای درست مستقل داشتند؛ شماره‌ی operational برای گروه‌بندی خطوط همان bill در fact کافی است (pp. 303 و 307).

4. **چرا decode بهتر است در dimension باشد تا فقط semantic layer؟**

   *Answer:* بین چند BI tool مشترک و data-driven است و label گزارش‌ها سازگار می‌ماند؛ operational code نیز می‌تواند در کنار description باقی بماند (pp. 303–304).

5. **چرا location abstraction در presentation توصیه نمی‌شود؟**

   *Answer:* موقعیت به‌طور طبیعی attribute dimension معنادار خودش است و یک جدول عمومی برای همه‌ی آدرس‌ها join و حجم اضافه و فهم کمتر می‌سازد؛ استانداردسازی در ETL باقی می‌ماند (p. 310).

6. **چه زمانی نگه‌داشتن موقت ساختار ناقص می‌تواند منطقی باشد؟**

   *Answer:* وقتی هزینه‌ی remodel و recast و تغییر BI نسبت به فایده توجیه ندارد؛ migration source یا تغییر BI می‌تواند زمان مناسب‌تری برای اصلاح فراهم کند (p. 309).
