---
book: the-data-warehouse-toolkit
chapter: 13
title: "Education"
pages: "325–337"
translated_title: "آموزش"
lang: fa
---

# فصل ۱۳: آموزش

[فصل ۱۲: حمل‌ونقل →](12-transportation.md) · [کتاب](../README.md) · [فصل ۱۴: سلامت ←](14-healthcare.md)

## خلاصه

فصل ۱۳ دو الگوی مهم را در دانشگاه نشان می‌دهد: accumulating snapshot برای مسیر applicant و grant proposal، و factless fact برای رخداد و coverage. Registration و event attendance رابطه‌ی dimensionها را بدون measure متغیر ثبت می‌کنند، facility utilization همه‌ی بازه‌های قابل‌استفاده و استفاده‌شده را پوشش می‌دهد و attendance می‌تواند با ردیف ۰، غیبت را نیز صریح کند. Snapshot و transaction مکمل pipeline به‌روزشونده‌اند.

## نکته‌های کلیدی

- **یادآوری:** **Applicant یک ردیف در کل pipeline دارد**: تاریخ‌های inquiry تا enroll/withdraw و status count روی همان ردیف به‌روز می‌شوند (pp. 326–329).
- **یادآوری:** **Snapshot تاریخ برش را حفظ نمی‌کند**: وضعیت جاری و نهایی خوب دیده می‌شود، ولی count در cutoff تاریخی به periodic snapshot یا admission transaction نیاز دارد (p. 329).
- **یادآوری:** **Factless رخداد را با کلید ثبت می‌کند**: registration در grain student-course-term بدون metric واقعی هم قابل شمارش و برش است (pp. 329–332).
- **یادآوری:** **Count مصنوعی فقط خوانایی می‌دهد**: ستون همیشه ۱ اطلاعات تازه نمی‌سازد، ولی sum و aggregate و cube را روشن‌تر می‌کند (p. 332).
- **یادآوری:** **Grain برای co-teaching تغییر نمی‌کند**: instructor group bridge یا primary instructor یا متن delimiterدار انتخاب‌اند؛ تکثیر registration شمارش را بیش‌نمایش می‌دهد (p. 333).
- **یادآوری:** **Coverage باید ردیف برای availability داشته باشد**: facility در هر term و day-of-week و hourly block، چه utilized و چه available، ردیف دارد (pp. 334–335).
- **یادآوری:** **Nonevent فقط با dimensionality یکسان صریح می‌شود**: غیبت student ثبت‌شده با attendance هم‌بعد و محدود است، ولی ردیف برای همه‌ی محصولات خریداری‌نشده پوچ است (p. 335).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش مطالعه‌ی موردی دانشگاه و ماتریس bus — p. 325
- بخش accumulating snapshot — p. 326
  - بخش pipeline متقاضی — p. 326
  - بخش pipeline پیشنهاد grant پژوهشی — p. 329
- بخش factless fact — p. 329
  - بخش رویداد admission — p. 330
  - بخش ثبت‌نام course — p. 330
  - بخش utilization امکانات — p. 334
  - بخش attendance دانشجو — p. 335
- بخش فرصت‌های تحلیلی بیشتر آموزش — p. 336
- بخش جمع‌بندی — p. 336

## یادداشت‌ها

دانشگاه علاوه‌ی teaching، housing و dining و retail و event و security و aid و research و facility و HR دارد؛ bus matrix همین فرایندهای متنوع را با date و term و applicant/student و employee و course و facility و account مرتبط می‌کند. فصل روی applicant pipeline و factless event/coverage تمرکز دارد، نه مدل کامل دانشگاه (pp. 325–327).

### مطالعه‌ی موردی دانشگاه و ماتریس bus

ردیف‌های student lifecycle از admission و financial aid تا registration و housing و evaluation و career و alumni gift را پوشش می‌دهند. Financial و employee و administrative process نیز در matrix می‌آیند. Dimension مشترک باعث می‌شود دانشگاه به جای جزیره‌های دانشکده و مسکن و پژوهش، یک معماری قابل‌گسترش داشته باشد (pp. 326–327).

### Accumulating snapshot

یک ردیف تاریخ کامل یک workflow کوتاه‌عمر با آغاز و پایان و milestone استاندارد را نشان می‌دهد. چند نقش date، count برای milestone و duration روی آن قرار می‌گیرد و ردیف با پیشرفت instance دوباره update می‌شود؛ FK و fact هر دو می‌توانند تغییر کنند (p. 326).

#### بررسی Pipeline متقاضی

در این بخش، Milestoneها initial inquiry و campus visit و submitted و file completed و decision notification و enroll/withdraw‌اند. Grain یک ردیف برای هر prospective student از زمان ورود به pipeline است و با جمع‌شدن اطلاعات بیشتر همان ردیف اصلاح می‌شود. قیف admission از inquiry زیاد به enrollment کمتر می‌رسد و bottleneck و lag قابل مشاهده است (pp. 326–328).

![Applicant pipeline با شش نقش تاریخ و وضعیت application و ویژگی‌های متقاضی و count هر milestone](../figures/13-02.png)

*Figure 13-2 (p. 328): تاریخ ناشناخته‌ی milestone با surrogate key پیش‌فرض و status جاری روی ردیف در حال update ثبت می‌شود.*

در این بخش، Applicant dimension شامل geography و high school و credential و score و major و source و ویژگی جمعیتی است. Countها وضعیت early/regular و waitlist و deny و enroll و withdraw را قابل‌جمع می‌کنند و probability تخمینی apply/enroll نیز در صورت دسترسی می‌تواند برای yield forecast اضافه شود (pp. 328–329).

در این بخش، Accumulating snapshot count و status در cutoff تاریخی مانند early decision notification را حفظ نمی‌کند، چون ردیف قبلی overwrite می‌شود. Snapshot در تاریخ‌های مهم یا admission transaction با grain یک transaction برای هر applicant این خلأ را پر می‌کند (p. 329).

#### بررسی Pipeline پیشنهاد grant پژوهشی

در این بخش، Grant proposal از preliminary تا approval و award receipt با همان الگو دنبال می‌شود. Outstanding proposal و success rate بر اساس faculty و department و topic و funding source قابل تحلیل است و repository مشترک دید فراسازمانی می‌دهد (p. 329).

### Factless fact

رخداد برخورد dimensionها در زمان و مکان است؛ گاهی measure پیوسته وجود ندارد، ولی خود رابطه ارزش تحلیلی دارد. Factless هم star با کلیدهای شرکت‌کننده است و نبود number دلیل حذف فرایند نیست (pp. 329–330).

#### رویداد admission

در این بخش، Attendance در high school visit و college fair و alumni interview و campus overnight با date و planned term و applicant و status و officer و event ثبت می‌شود. شکل کتاب attendance count برابر ۱ را برای مصرف صریح نشان می‌دهد (p. 330).

#### ثبت‌نام course

![Registration در grain دانشجو و درس و ترم با مدرس و count مصنوعی برابر یک](../figures/13-04.png)

*Figure 13-4 (p. 331): term و student و course و instructor رخداد ثبت‌نام را تعریف می‌کنند؛ metric واقعی لازم نیست.*

در این بخش، Term dimension باید با calendar date conform باشد: هر روز term و academic year-term و academic year را با نام و مقدار یکسان دارد. Student dimension اطلاعات applicant را با residence و full/part-time و athletics و major و class level تکمیل می‌کند (pp. 330–331).

برای major و class و graduation می‌توان mini-dimension نوع ۴ یا type 7 با دو student key انتخاب کرد تا profile هنگام registration و profile جاری هر دو در دسترس باشند. Durable identifier به current view و surrogate key به تاریخ type 2 وصل می‌شود (p. 331).

شمارش ردیف با COUNT هر کلید ممکن است، ولی COUNT DISTINCT برای نمونه‌ی یگانه لازم است. Registration count همیشه ۱، SQL را با sum خواناتر و aggregate و OLAP را ساده‌تر می‌کند. اگر tuition و earned credit و grade در همان grain واقعی باشند، factless به fact اندازه‌گیری‌شده تبدیل می‌شود (p. 332).

برای co-teaching، تغییر grain به instructor-registration شمارش ثبت‌نام را بیش‌نمایش می‌دهد. Bridge instructor group با وزن اختیاری، رشته‌ی نام delimiterدار یا primary instructor گزینه‌اند. رشته فقط label می‌دهد و bridge تحلیل بر اساس instructor characteristic را با خطر overcount ممکن می‌کند (p. 333).

در این بخش، Snapshot ثبت‌نام در preregistration و start و drop/add deadline و end می‌تواند grain student-course-term-snapshot date داشته باشد تا وضعیت تاریخی و روند تغییر ثبت‌نام حفظ شود (p. 333).

#### بررسی Utilization امکانات

![Coverage امکانات با ترم و روز هفته و ساعت و مالک و استفاده‌کننده و وضعیت utilization](../figures/13-05.png)

*Figure 13-5 (p. 334): برای هر facility در هر block استاندارد، ردیف Available یا Utilized وجود دارد، حتی اگر استفاده نشده باشد.*

این coverage denominator میانگین occupancy را ممکن می‌کند. Facility dimension نوع classroom/lab/office و square footage و capacity و amenity را دارد. Owner department و assigned department نقش جدا دارند و day-of-week و hour و term امکان مقایسه‌ی الگوی استفاده را می‌دهند (pp. 334–335).

#### بررسی Attendance دانشجو

![Fact حضور روزانه با دانشجو و درس و مدرس و محل و attendance count](../figures/13-06.png)

*Figure 13-6 (p. 335): grain حضور یک student در یک course در یک calendar date است، نه فقط term.*

برای شناسایی غایب ثبت‌نام‌شده می‌توان ردیف nonevent با count صفر افزود. این روش فقط چون dimensionality دقیقاً یکسان و حجم no-show محدود است منطقی است؛ ردیف برای همه‌ی promoted product خریداری‌نشده‌ی هر مشتری حجم پوچ و بی‌معنا می‌سازد (p. 335).

در این بخش، Multidimensional OLAP sparsity را بدون ذخیره‌ی همه‌ی صفرها مدیریت و تحلیل رخداد و nonevent را در cube نه‌چندان sparse ساده‌تر می‌کند (pp. 335–336).

### فرصت‌های تحلیلی بیشتر آموزش

در این بخش، Research grant مانند subledger مالی با funding source و topic و duration و investigator جزئی‌تر از GL است و actual/budget باید برای جلوگیری از surplus/deficit کنترل شود. Alumni مانند customer با تاریخ تحصیلی و geographic و employment و interest و behavior غنی می‌شود و CRM تمام touch point را برای recruitment و gift و career و research ثبت می‌کند (p. 336).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Applicant accumulating snapshot | وضعیت جاری و funnel و lag یک applicant | تاریخ cutoff overwrite می‌شود (pp. 326–329) |
| Admission transaction یا cutoff snapshot | مقایسه‌ی دوره‌ای و وضعیت تاریخی | Fact مکمل و حجم بیشتر (p. 329) |
| Factless registration | برش رخداد بدون measure مصنوعی پیچیده | Count و distinct باید دقیق تعریف شود (pp. 330–332) |
| Count ثابت ۱ | SQL و aggregate و cube ساده‌تر | اطلاعات تازه‌ای اضافه نمی‌کند (p. 332) |
| Instructor bridge | Co-teaching بدون تغییر grain | Overcount و وزن‌دهی مدیریت می‌شود (p. 333) |
| Facility coverage | Occupancy با denominator کامل | ردیف برای همه‌ی blockها لازم است (pp. 334–335) |
| Explicit nonevent attendance | غیبت مستقیم قابل شمارش | فقط با بعد یکسان و حجم کنترل‌شده (p. 335) |

## فراتر از کتاب

- از نظر vault تفاوت factless رخداد و coverage در سؤال «چه چیزی ممکن بود رخ دهد» است. Registration فقط رخدادهای واقعی را ثبت می‌کند؛ facility coverage شبکه‌ی کامل فرصت استفاده را می‌سازد تا مخرج utilization از هوا نیاید.
- صفر در attendance یک measurement واقعی درباره‌ی رخداد موردانتظار است، نه تکمیل کورکورانه‌ی همه‌ی ترکیب‌های dimension. همین شرط، مرز مدل مفید و انفجار ترکیبی را مشخص می‌کند.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۳](03-retail-sales.md) coverage فروش و promotion، [فصل ۴](04-inventory.md) accumulating snapshot، [فصل ۵](05-procurement.md) SCD نوع ۴ و ۷، [فصل ۹](09-human-resources-management.md) survey و [فصل ۱۰](10-financial-services.md) bridge با وزن را مرور می‌کنند.

> **In practice:** در reference stack، applicant pipeline و registration و facility coverage جداول Gold مستقل با term و student و course مشترک دارند. Cutoffهای admission به‌صورت snapshot نگه داشته می‌شوند. Count رخداد صریح است و instructor bridge در view کنترل‌شده مصرف می‌شود؛ nonevent فقط از فهرست coverage موردانتظار ساخته می‌شود.
>
> **Your turn:** برای درس با دو مدرس، هر registration به دو ردیف instructor تبدیل شده و total ثبت‌نام دو برابر شده است. چه اصلاحی مناسب است؟
>
> *Answer:* Grain student-course-term نباید با instructor تکثیر شود. Instructor group bridge با group key و در صورت تعریف workload وزن اضافه می‌شود؛ برای مصرف ساده‌تر primary instructor یا label delimiterدار نیز ممکن است (p. 333).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **چرا applicant pipeline به‌تنهایی برای cutoff تاریخی کافی نیست؟**

   *Answer:* ردیف با هر milestone update و وضعیت قبلی overwrite می‌شود. Snapshot در cutoff یا admission transaction برای count و status تاریخی لازم است (p. 329).

2. پرسش: **Grain registration چیست؟**
   - [ ] یک ردیف برای هر student در کل تحصیل
   - [x] یک ردیف برای هر course ثبت‌نام‌شده‌ی student در هر term
   - [ ] یک ردیف برای هر instructor در هر روز

   *Answer:* Term و student و course کلیدهای پایه‌اند و instructor در صورت تک‌مدرس اضافه می‌شود (pp. 330–331).

3. پرسش: **Registration count همیشه ۱ چه فایده‌ای دارد؟**

   *Answer:* اطلاعات تازه نمی‌دهد، اما sum خواناتر و aggregate معنادار و شمارش OLAP ساده‌تر می‌شود (p. 332).

4. **چرا term dimension باید با date conform باشد؟**

   *Answer:* ستون و مقدار term و academic year در date و term یکسان می‌شود و تحلیل روزانه و ترمی بدون ناسازگاری label قابل اتصال است (p. 330).

5. پرسش: **Coverage facility چه چیزی را فراتر از رخداد استفاده ثبت می‌کند؟**

   *Answer:* ردیف برای هر facility و block استاندارد حتی در وضعیت Available، تا کل فرصت و مخرج utilization مشخص باشد (p. 334).

6. **چه زمانی ردیف صریح برای nonevent مجاز است؟**

   *Answer:* وقتی nonevent دقیقاً dimensionality رخداد را دارد و تعدادش کنترل‌شده است، مانند غیبت student ثبت‌نام‌شده؛ ساخت همه‌ی ترکیب‌های محصول-مشتری مجاز نیست (p. 335).
