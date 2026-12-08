---
book: the-data-warehouse-toolkit
chapter: 12
title: "Transportation"
pages: "311–324"
translated_title: "حمل‌ونقل"
lang: fa
---

# فصل ۱۲: حمل‌ونقل

[فصل ۱۱: مخابرات →](11-telecommunications.md) · [کتاب](../README.md) · [فصل ۱۳: آموزش ←](13-education.md)

## خلاصه

فصل ۱۲ سفر را در چند grain متفاوت می‌بیند: leg برای عملیات هواپیما، segment برای revenue مسافر، trip برای مقصد واقعی و itinerary برای کل بلیت. مدل segment اتمی با نقش‌های تاریخ و فرودگاه ساخته می‌شود و مبدأ و مقصد trip در ETL به آن اضافه می‌شود. ترکیب dimensionهای همبسته فقط در حجم بسیار کوچک یا برای descriptor وابسته به ترکیب توصیه می‌شود؛ تاریخ و زمان محلی و استاندارد نیز هر دو نگه داشته می‌شوند.

## نکته‌های کلیدی

- **یادآوری:** **Grain سفر چندسطحی است**: leg و segment و trip و itinerary پاسخ متفاوت و metric متفاوت دارند و نباید در یک ردیف مخلوط شوند (pp. 312–314).
- **یادآوری:** **Segment نقطه‌ی شروع revenue است**: یک ردیف برای هر boarding pass در segment، چون پایین‌ترین سطح دارای revenue معنادار مسافر است (pp. 313–315).
- **یادآوری:** **Trip origin و destination در ETL ساخته می‌شوند**: قاعده‌ی stopover بیشتر از چهار ساعت به جای استنباط مکرر در BI روی segment اعمال می‌شود (pp. 315–316).
- **یادآوری:** **Profile مسافر mini-dimension دارد**: tier و home airport و club و lifetime mileage در زمان پرواز ثبت می‌شوند، بدون نوع ۲ روی صدها میلیون مسافر (pp. 314–315).
- **ترکیب dimension استثناست**: purchased/flown class فقط ۱۶ ترکیب دارد و upgrade descriptor مشترک می‌سازد؛ فرودگاه‌ها بزرگ‌تر و بهتر جدا می‌مانند (pp. 318–321).
- **یادآوری:** **Route label داده است**: نام directional و nondirectional و distance و نوع route در city-pair dimension، برچسب ناسازگار application را حذف می‌کند (pp. 320–321).
- **زمان محلی و استاندارد هر دو لازم‌اند**: offset ثابت به‌تنهایی برای مکان و تاریخ و daylight saving کافی نیست (pp. 323–324).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش مطالعه‌ی موردی هواپیمایی و ماتریس bus — p. 311
  - بخش چند grain برای fact — p. 312
  - بخش اتصال segmentها به trip — p. 315
  - بخش factهای مرتبط — p. 316
- بخش تعمیم به صنایع دیگر — p. 317
  - بخش حمل بار — p. 317
  - بخش خدمات سفر — p. 317
- بخش ترکیب dimensionهای همبسته — p. 318
  - بخش class of service — p. 319
  - بخش مبدأ و مقصد — p. 320
- بخش ملاحظات بیشتر تاریخ و زمان — p. 321
  - بخش تقویم کشورمحور به‌صورت outrigger — p. 321
  - بخش تاریخ و زمان در چند time zone — p. 323
- بخش مرور localization — p. 324
- بخش جمع‌بندی — p. 324

## یادداشت‌ها

در این بخش، Voyage حرکت شخص یا شیء بین مبدأ و مقصد با توقف میانی است و علاوه‌ی airline برای cargo و rental و logistics و حتی مسیر تماس شبکه کاربرد دارد. فروش بلیت unearned revenue است و revenue زمانی earned می‌شود که مسافر پرواز کند؛ بنابراین reservation و ticket و flight activity فرایندهای جدا دارند (pp. 311–312).

### مطالعه‌ی موردی هواپیمایی و ماتریس bus

در این بخش، Matrix شامل reservation و issued ticket و unearned revenue و flight activity و frequent flyer credit و customer care و maintenance و crew scheduling است. ستون degenerate transaction ID نیز در matrix دیده می‌شود. پروژه‌ی اول فقط پروازهای واقعاً انجام‌شده‌ی frequent flyer را هدف می‌گیرد و رزرو یا بلیت بدون boarding را به مرحله‌ی بعد می‌سپارد (p. 312).

#### چند grain برای fact

در این بخش، Leg یک takeoff و landing بدون توقف است و capacity و schedule و delay و duration دارد. Segment یک flight number با یک aircraft است و می‌تواند چند leg داشته باشد؛ coupon بلیت و revenue و mileage credit در segment معنا می‌گیرند. Trip تقاضای واقعی مسافر از مبدأ به مقصد است و itinerary کل ticket یا confirmation (pp. 312–313).

مثال کتاب مسیر San Francisco به Minneapolis با توقف Denver را توضیح می‌دهد: بدون تغییر flight number یک segment و دو leg، و با تغییر aircraft دو segment و یک trip است. Grain آغازین segment انتخاب می‌شود؛ تخصیص revenue به leg بر اساس mileage ممکن است، ولی leg operational بهتر است fact جدا و بعداً ساخته شود (p. 313).

![Fact فعالیت پرواز در grain segment با نقش‌های تاریخ و ساعت و فرودگاه و مسافر و هواپیما و درآمد](../figures/12-02.png)

*Figure 12-2 (p. 314): هر ردیف یک boarding pass در segment است و confirmation و ticket و segment sequence و flight number degenerate‌اند.*

در این بخش، Passenger dimension بسیار بزرگ است. Frequent flyer tier و home airport و club membership و lifetime mileage tier در mini-dimension نوع ۴ ترکیب می‌شوند تا در هر پرواز profile دقیق ثبت شود و تحلیل متداول به passenger غول‌پیکر وصل نشود. Aircraft و fare basis و booking channel نیز مستقل‌اند و channel کل بلیت به segment به ارث می‌رسد (pp. 314–315).

در این بخش، Metricها base fare و facility charge و airport/government tax و baggage و upgrade و transaction fee و miles flown و miles earned‌اند. این فهرست در grain segment است و delay یا fuel leg نباید ناگهان به آن اضافه شود (p. 315).

#### اتصال segmentها به trip

مرتب‌سازی segmentها به‌تنهایی مبدأ و مقصد واقعی را مشخص نمی‌کند، مخصوصاً وقتی itinerary به فرودگاه آغاز بازگردد. Extract با قاعده‌ی رسمی stopover بیشتر از چهار ساعت trip origin و destination را تعیین و دو نقش airport دیگر روی همان ردیف segment قرار می‌دهد (pp. 315–316).

در این بخش، Fare basis و class در trip کلی یک مقدار ندارند؛ گزارش trip باید به segment constraint توجه کند. اگر مصرف trip مکرر و performance یا usability مشکل باشد، aggregate trip با total fare و tax و segment count ساخته می‌شود. اگر trip معمولی سه segment دارد، مزیت احتمالاً فقط حدود سه برابر است و ممکن است نگهداری aggregate را توجیه نکند (p. 316).

#### بررسی Factهای مرتبط

در این بخش، Leg fact برای actual/blocked duration و departure/arrival delay و fuel ساخته می‌شود. Reservation و issued ticket نیز fact مستقل‌اند. Revenue/availability snapshot می‌تواند ۹۰ روز پیش از departure، unearned revenue و seat availability هر class را در milestoneهایی مانند ۶۰ روز قبل ثبت کند (p. 316).

### تعمیم به صنایع دیگر

#### حمل بار

در این بخش، Grain مثال container روی bill-of-lading در leg مشخص است. Voyage و leg مبدأ و مقصد جدا دارند و mode و container و commodity و هفت نقش business entity به fact وصل می‌شوند. Harmonized commodity code نقش master conformed dimension دارد و bill-of-lading degenerate است؛ fee و tariff و mile در leg معنا می‌گیرند (pp. 317–318).

#### خدمات سفر

در این بخش، Hotel stay در grain کل اقامت و car rental در grain کل episode می‌توانند با customer و date مشترک به flight وصل شوند. Reservation و arrival و departure نقش جدا‌اند. زنجیره‌ی هتل خودش جزئیات property و service و charge بیشتری از travel intermediary می‌شناسد و به schema غنی‌تری نیاز دارد (pp. 317–318).

### ترکیب dimensionهای همبسته

قاعده‌ی پایه جدا بودن گروه‌های many-to-many است، ولی ترکیب زمانی مطرح می‌شود که row count بسیار کوچک باشد یا descriptor به هر دو نقش وابسته باشد. این استثنا نباید به dimension ترکیبی بزرگ تبدیل شود (p. 318).

#### Class of service

![ترکیب شانزده‌ردیفی class خریداری‌شده و پروازکرده با گروه و نشانگر تغییر کلاس](../figures/12-06.png)

*Figure 12-6 (p. 319): چهار purchased در چهار flown شانزده ترکیب می‌سازد و upgrade یا downgrade روی ترکیب تعریف می‌شود.*

با سه dimension جدا، BI باید همه‌ی مسیرهای upgrade را تشخیص دهد. Dimension ترکیبی شبیه junk، purchased-flown group و class change را یک‌بار تعریف می‌کند. Inventory یا ticket purchase همچنان از conformed class چهارردیفی استفاده می‌کند، چون class flown برای همه‌ی فرایندها معنا ندارد (pp. 319–320).

#### مبدأ و مقصد

در این بخش، Airport roleها معمولاً جدا می‌مانند، ولی distance و domestic/transatlantic و نام nondirectional به ترکیب وابسته‌اند. City-pair route dimension به‌عنوان FK سوم علاوه بر origin و destination این descriptorها را نگه می‌دارد؛ جایگزین، ترکیب همه‌ی airport attributeهاست که جدول بسیار پهن و بالقوه بزرگ می‌سازد (pp. 320–321).

![نمونه route با نام جهت‌دار و بدون جهت و مسافت و band و نوع داخلی یا بین‌المللی](../figures/12-07.png)

*Figure 12-7 (p. 321): دو جهت نام یکسان nondirectional دارند و route واقعی در fact قابل‌نمایش است؛ bridge لازم نیست.*

### ملاحظات بیشتر تاریخ و زمان

#### تقویم کشورمحور به‌صورت outrigger

در این بخش، Primary date dimension ویژگی generic و مجموعه‌های calendar لازم را دارد. Supplement با date key و country code، نام holiday و season و civil/religious indicator کشور را نگه می‌دارد. Join به date یا fact ممکن است و رابط باید کشور را انتخاب کند تا یک دید منسجم بسازد؛ تعطیلات محلی متفاوت درون کشور پیچیدگی بیشتری دارند (pp. 321–323).

#### تاریخ و زمان در چند time zone

در این بخش، UTC یا GMT ترتیب هم‌زمانی رویدادهای سراسری را و local time زمینه‌ی ساعت روز و shift را می‌دهد. Time zoneها فقط ۲۴ افست ساعت کامل نیستند و نیم‌ساعت و ربع‌ساعت و daylight saving دارند. Offset به مکان و تاریخ وابسته است و یک عدد در fact یا airport کافی نیست (p. 323).

![چهار کلید تاریخ و ساعت محلی و استاندارد در fact فعالیت پرواز](../figures/12-09.png)

*Figure 12-9 (p. 323): ETL تاریخ و time-of-day محلی و equivalized را جدا تولید می‌کند و هر یک به نقش خودش وصل می‌شود.*

### مرور localization

در این بخش، Localization علاوه‌ی time zone و calendar، currency و زبان و متن prompt و label ابزار BI را دربر می‌گیرد. ترجمه ممکن است رشته طولانی‌تر و چیدمان تازه بخواهد و Arabic راست‌به‌چپ است. سامانه‌ی بین‌المللی باید دامنه‌ی انتخاب‌شده‌ی این نیازها را از ابتدا طراحی کند (p. 324).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Fact جدا برای leg و segment | Metric هر فرایند در grain درست | Conformed airport و date و چند star (pp. 312–316) |
| Trip role روی segment | مقصد واقعی بدون از دست دادن جزئیات | قاعده‌ی stopover و محدودیت dimension در trip (pp. 315–316) |
| Aggregate trip | مصرف مکرر ساده‌تر | شاید فایده‌ی محدود و حذف fare/class (p. 316) |
| Passenger mini-dimension | Profile تاریخی و تحلیل سبک | Band و مدیریت ترکیب‌ها (pp. 314–315) |
| Combined class dimension | Upgrade و downgrade آماده | فقط برای دامنه‌ی بسیار کوچک (pp. 319–320) |
| City-pair route dimension | Label و distance استاندارد | FK سوم و نگهداری route واقعی (pp. 320–321) |
| Local و standard date/time | هم‌زمانی و زمینه‌ی محلی | چهار نقش و ETL پیچیده‌ی timezone (p. 323) |

## فراتر از کتاب

- از نظر vault تفاوت segment و trip نمونه‌ی روشن «grain اندازه‌گیری» در برابر «grain پرسش» است. افزودن trip role به segment جزئیات را حفظ می‌کند؛ aggregate trip فقط وقتی ساخته می‌شود که هزینه‌ی مکرر rollup واقعاً دیده شده باشد.
- درباره‌ی Descriptor وابسته به ترکیب معیار بهتری برای ساخت dimension جدید است از تعداد کلیدها: upgrade و nondirectional route معنای تازه‌ای دارند که هیچ‌کدام از نقش‌های جدا به‌تنهایی ندارند.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۴](04-inventory.md) انواع fact، [فصل ۵](05-procurement.md) mini-dimension، [فصل ۶](06-order-management.md) role playing و junk، [فصل ۷](07-accounting.md) چند تقویم و [فصل ۸](08-customer-relationship-management.md) localization را تکمیل می‌کنند.

> **In practice:** در reference stack، رویداد segment اتمی و snapshot ظرفیت پرواز جداول Gold جدا دارند. ETL مبدأ و مقصد trip و دو نمای local/UTC را پیش از انتشار محاسبه می‌کند. Route label و class change در dimension مشترک است و aggregate trip تنها پس از اندازه‌گیری هزینه‌ی کوئری مکرر ساخته می‌شود.
>
> **Your turn:** گزارش مسیر بدون توجه به جهت، یک بار SFO-DEN و بار دیگر DEN-SFO را جدا نشان می‌دهد و applicationها نام‌های متفاوت می‌سازند. اصلاح چیست؟
>
> *Answer:* City-pair route dimension با نام directional و nondirectional و distance و نوع مسیر ساخته و به fact وصل می‌شود؛ label در داده استاندارد می‌شود، نه در کد هر گزارش (pp. 320–321).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **تفاوت leg و segment چیست؟**

   *Answer:* Leg یک takeoff و landing بدون توقف است؛ segment یک flight number با یک aircraft و ممکن است چند leg داشته باشد. Delay عملیاتی در leg و passenger revenue در segment معنا دارد (pp. 312–313).

2. **چرا trip origin و destination در ETL تعیین می‌شوند؟**
   - [ ] چون airport dimension حذف می‌شود
   - [x] چون قاعده‌ی stopover و توالی itinerary یک‌بار و سازگار اعمال می‌شود و BI مجبور به استنباط مکرر نیست
   - [ ] چون grain به itinerary تغییر می‌کند

   *Answer:* دو نقش airport روی grain segment اضافه می‌شوند و قاعده‌ی کتاب stopover بیش از چهار ساعت است (pp. 315–316).

3. **چرا passenger profile جدا از passenger dimension است؟**

   *Answer:* ترکیب tier و airport و club و mileage باید در لحظه‌ی پرواز حفظ شود و تغییر آن نباید passenger ده‌ها یا صدها میلیون‌ردیفی را type 2 کند (pp. 314–315).

4. **چه شرطی ترکیب role-playing dimension را توجیه می‌کند؟**

   *Answer:* حجم بسیار کوچک یا descriptor وابسته به ترکیب، مانند upgrade برای purchased/flown class؛ در حالت معمول نقش‌ها view جدا روی یک جدول فیزیکی‌اند (pp. 318–320).

5. **چرا UTC offset ثابت برای زمان چندمنطقه‌ای کافی نیست؟**

   *Answer:* Offset به location و date و daylight saving وابسته است و افست‌های نیم و ربع‌ساعت نیز وجود دارد؛ local و equivalized date/time جدا لازم‌اند (p. 323).

6. **چرا aggregate trip همیشه ساخته نمی‌شود؟**

   *Answer:* برخی dimensionها در trip معنا ندارند و اگر trip فقط چند segment دارد، بهبود performance محدود است؛ ساخت آن به مشکل واقعی usability یا performance مشروط است (p. 316).
