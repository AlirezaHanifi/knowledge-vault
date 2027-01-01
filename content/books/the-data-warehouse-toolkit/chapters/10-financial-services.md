---
book: the-data-warehouse-toolkit
chapter: 10
title: "Financial Services"
pages: "281–296"
translated_title: "خدمات مالی"
lang: fa
---

# فصل ۱۰: خدمات مالی

[فصل ۹: مدیریت منابع انسانی →](09-human-resources-management.md) · [کتاب](../README.md) · [فصل ۱۱: مخابرات ←](11-telecommunications.md)

## خلاصه

فصل ۱۰ با snapshot ماهانه‌ی حساب بانکی نشان می‌دهد چگونه dimensionهای طبیعی کسب‌وکار را از account dimension بزرگ جدا کنیم و حساب، مشتری و household را بدون تغییر grain به هم وصل کنیم. Bridge با weighting factor گزارش تخصیص‌یافته و impact را ممکن می‌کند؛ mini-dimension تغییرهای رفتاری را کنترل می‌کند و supertype/subtype دید سراسری و جزئیات محصول ناهمگن را هم‌زمان حفظ می‌کند.

## نکته‌های کلیدی

- **سطح grain ماهانه روشن است**: یک ردیف برای هر account در هر month و primary balance در پایان ماه؛ مانده روی زمان additive نیست و باید average شود (pp. 282–285).
- **تعداد کم dimension هشدار طراحی است**: product و branch و status و household حتی اگر many-to-one به account باشند، ورودی مستقل و کوچک‌تر برای تحلیل‌اند (pp. 283–286).
- **رابطه‌ی household در fact ثبت می‌شود**: این کار از رشد type 2 در account dimension ده‌میلیون‌ردیفی با هر تغییر ترکیب خانوار جلوگیری می‌کند (pp. 286–287).
- **جدول bridge مالکان مشترک را حفظ می‌کند**: مجموع weighting factor برای هر حساب دقیقاً ۱ است تا گزارش weighted در grand total بیش‌شماری نداشته باشد (pp. 287–289).
- **ویژگی‌های همبسته mini-dimension خودشان را می‌گیرند**: demographic و risk در ریتم متفاوت تغییر می‌کنند و کلید ماهانه‌شان در fact تاریخ رفتار را ثبت می‌کند (pp. 289–291).
- **دسته‌بندی پویا با join بازه انجام می‌شود**: lower و upper و نام و sort order در جدول band، مرزهای گزارش را در زمان کوئری قابل‌تغییر می‌کنند (pp. 291–292).
- **دو جدول supertype و subtype مکمل‌اند**: اندازه‌های مشترک برای کل portfolio و schema اختصاصی برای metric و descriptor یک خط کسب‌وکار (pp. 293–295).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش مطالعه‌ی موردی بانک و ماتریس bus — p. 282
- بخش triage برای پرهیز از dimension بسیار کم — p. 283
  - بخش household dimension — p. 286
  - بخش dimension چندمقداری و وزن — p. 287
  - بخش مرور دوباره‌ی mini-dimension — p. 289
  - بخش افزودن mini-dimension به bridge — p. 290
  - بخش banding پویای مقدار fact — p. 291
- بخش schema سوپرتایپ و ساب‌تایپ برای محصول ناهمگن — p. 293
  - بخش محصول سوپرتایپ و ساب‌تایپ با fact مشترک — p. 295
- بخش dimension قابل تعویض آنی — p. 296
- بخش جمع‌بندی — p. 296

## یادداشت‌ها

فصل بر retail bank تمرکز دارد، ولی تکنیک‌ها صنعت‌محور نیستند. مدل کامل بانک ارائه نمی‌شود؛ هدف حل تعارض بین دید مشتری‌محور مشترک و تفاوت ذاتی checking و savings و mortgage و credit card است (p. 281).

### مطالعه‌ی موردی بانک و ماتریس bus

ماتریس bus بانک این فرایندها را دارد: پیشنهاد به مشتری، پیگیری سرنخ، مسیر درخواست، افتتاح حساب، تراکنش، snapshot ماهانه و خدمات پس از فروش. تاریخ، مشتری، حساب، محصول، خانوار و شعبه میان فرایندهای مربوط مشترک‌اند. نیازهای کسب‌وکار هم روشن است: پنج سال snapshot ماهانه، مقایسه‌ی مانده‌ی اصلی در همه‌ی انواع حساب، ویژگی و متریک خاص هر محصول، و رابطه‌ی حساب و خانوار که در زمان عوض می‌شود (p. 282).

### بررسی Triage برای پرهیز از dimension بسیار کم

طرح نخست با month و account از نظر رابطه‌ی relational ممکن است درست باشد، ولی تمام product و branch و customer و status و household را در account بزرگ پنهان می‌کند. Dimensionهای مستقل نحوه‌ی تفکر business را منعکس و مسیر ورود کوچک‌تر به fact می‌سازند و رشد type 2 را در میلیون‌ها حساب کاهش می‌دهند (p. 283).

کتاب دامنه‌ی رایج ۵ تا ۲۰ dimension را مطرح می‌کند و نزدیک حد پایین را دلیلی برای بازبینی می‌داند، نه قانون مکانیکی. کاندیداها causal و تاریخ چندنقشه و degenerate و role-playing و status و audit و junk‌اند. افزودن dimension تک‌مقداری در grain معمولاً کلیدها و measure موجود را تغییر نمی‌دهد و application قدیمی سالم می‌ماند (p. 284).

![Snapshot ماهانه‌ی حساب با هفت dimension و مانده و تراکنش و بهره و کارمزد](../figures/10-03.png)

*Figure 10-3 (p. 285): fact سوپرتایپ فقط metric مشترک تمام محصول‌ها را نگه می‌دارد و balance روی زمان average می‌شود.*

دو dimension محصول و شعبه ریتم تغییر متفاوت و رابطه‌ی many-to-many با هم دارند. Status پایان ماه با description و group و reason در dimension مستقل قرار می‌گیرد؛ کد رمزی مستقیم در fact یا نسخه‌سازی account برای هر وضعیت انتخاب ضعیف‌تری است (pp. 283–286).

#### Household dimension

خانوار یک واحد اقتصادی چند account و چند holder است و برای ارزیابی کل رابطه و پیشنهاد محصول تازه استفاده می‌شود. تخصیص حساب به household به قاعده‌ی matching و الگوریتم و منابع تخصصی نیاز دارد، چون نام و نشانی operational ممکن است ناسازگار باشند (p. 286).

دو dimension حساب و خانوار با وجود همبستگی جدا می‌مانند: account میلیون‌ها ردیف دارد و ترکیب household با تغییر وضعیت زندگی تغییر می‌کند. قرار دادن household key در snapshot ماهانه رابطه‌ی تاریخی را در fact ثبت می‌کند و نیاز به type 2 مکرر در account dimension را حذف می‌کند (p. 287).

#### بررسی Dimension چندمقداری و وزن

یک حساب می‌تواند چند صاحب داشته باشد. آن‌ها را نه می‌شود چند ستون در dimension حساب کرد و نه چند ردیف در fact ماهانه؛ هر دو کار grain را می‌شکند. یک bridge با کلید حساب، کلید مشتری و در صورت نیاز تاریخ شروع و پایان این رابطه را نگه می‌دارد (p. 287).

![Bridge حساب به مشتری با وزن برای تخصیص اندازه‌های snapshot ماهانه](../figures/10-04.png)

*Figure 10-4 (p. 287): وزن‌های هر حساب در مجموع ۱٫۰۰ هستند و fact عددی additive بین holderها تخصیص می‌یابد.*

گزارش correctly weighted هر fact را در وزن ضرب می‌کند تا جمع همه‌ی holderها برابر total اصلی شود. گزارش impact بدون وزن کل حساب را به هر holder نسبت می‌دهد و آگاهانه ممکن است overcount داشته باشد؛ نام گزارش باید این تفاوت را روشن کند (p. 288).

تغییر فیزیکی grain به account-holder و ضرب پیشینی measureها معمولاً توصیه نمی‌شود: حجم با تعداد holder و چند bridge چندمقداری منفجر می‌شود و total تخصیص‌نیافته دشوار بازسازی می‌شود. View جدا برای weighted و impact می‌تواند مصرف را ساده کند. اگر transaction کارت شماره‌ی یگانه‌ی holder دارد، customer مستقیم در fact اتمی می‌آید؛ برای billing در grain account هنوز bridge لازم است (pp. 288–289).

> **Try it:** [حساب مشترک و weighting factor در bridge](../widgets/10-bridge-weighting.html) — موجودی حساب‌های خانوار Smith را با وزن ۰٫۵، ۰٫۷ و بدون وزن بین John و Mary تقسیم کنید و جمع گزارش را با total حساب‌ها مقایسه کنید (pp. 286–288).

#### مرور دوباره‌ی mini-dimension

داده‌ی credit bureau و demographic و score رفتاری و retention و delinquency در ریتم‌های متفاوت تغییر می‌کنند. Mini-dimension نوع ۴ این خوشه‌ها را از account و customer پایدار جدا و در هر snapshot ماهانه به fact وصل می‌کند. Snapshot بلندمدت برای هر حساب در هر ماه جای قطعی این کلیدها را تضمین می‌کند (p. 289).

هر attribute نباید mini-dimension جدا شود؛ خوشه‌ی همبسته لازم است. Band کردن income یا score تعداد ترکیب‌ها را محدود می‌کند. برای mining یا بررسی مرز band، مقدار گسسته‌ی مهم می‌تواند به‌عنوان fact در snapshot نیز ذخیره شود و مقدار جاری نوع ۱ با نام متمایز در account بیاید؛ افزونگی باید از پیچیدگی ETL و BI بیشتر ارزش داشته باشد (p. 290).

#### افزودن mini-dimension به bridge

اگر account و customer هر دو نوع ۲ باشند، bridge طی چند سال بسیار بزرگ می‌شود. Demographics key به‌عنوان بخشی از کلید bridge اضافه می‌شود تا رابطه‌ی account به customer و profile جمعیتی همان دوره ثبت شود. برای grain month-account، ثبت تغییر bridge فقط در month end فشار رشد را کم می‌کند (pp. 290–291).

#### بررسی Banding پویای مقدار fact

گزارش تعداد حساب و مجموع مانده در بازه‌های نامساوی با GROUP BY معمولی ساخته نمی‌شود و کاربر ممکن است مرزها را هر بار تغییر دهد. Band definition چند band group با نام بازه و lower/upper و ترتیب sort دارد و با دو مقایسه‌ی بزرگ‌تر و کوچک‌تر به fact وصل می‌شود (pp. 291–292).

![اتصال مانده‌ی حساب به جدول تعریف band با حد پایین و بالا و نام و ترتیب گروه](../figures/10-08.png)

*Figure 10-8 (p. 292): مجموعه‌ی bandها داده‌اند، نه منطق ثابت semantic layer؛ گزارش با نام بازه و sort order ساخته می‌شود.*

این کوئری معمولاً constraint کمی دارد و بیش از یک میلیون مانده را scan می‌کند. Index مناسب روی fact عددی و توانایی ستونی sort/compress می‌تواند اجرا را بهبود دهد؛ انعطاف band پویا رایگان نیست (p. 292).

### بررسی Schema سوپرتایپ و ساب‌تایپ برای محصول ناهمگن

دو نگاه با هم لازم است. برای cross-sell، بانک باید همه‌ی حساب‌ها را با یک مانده‌ی مشترک کنار هم ببیند. هر خط کسب‌وکار هم جزئیات خودش را می‌خواهد: حساب جاری به overdraft و کارمزد و متریک‌های آنلاین نیاز دارد و سپرده به سررسید و نرخ و شیوه‌ی محاسبه‌ی سود. اگر صدها ستون اختصاصی را در یک fact یا یک dimension محصول مشترک بگذارید، جدول پر از null می‌شود (p. 293).

![Fact و dimension اختصاصی حساب checking با metric و ویژگی همان خط کسب‌وکار](../figures/10-09.png)

*Figure 10-9 (p. 294): subtype اندازه‌ها و ویژگی‌های مشترک را نیز تکرار می‌کند تا کوئری کامل خط کسب‌وکار به join با supertype نیاز نداشته باشد.*

جدول subtype حساب زیرمجموعه‌ی ردیف‌های supertype با همان surrogate key است؛ product و fact اختصاصی نیز همان منطق را دارند. کاربر برای کل portfolio از supertype و برای یک نوع حساب از subtype استفاده می‌کند. ترکیب چند subtype معمولاً معنا ندارد، چون metric و descriptorها disjoint‌اند. پارتیشن‌های subtype هم‌پوشانی ندارند و داده‌ی مشترک فقط یک‌بار در مجموع subtypeها تکرار می‌شود (pp. 294–295).

#### محصول سوپرتایپ و ساب‌تایپ با fact مشترک

اگر فرایندی مانند solicitation برای همه‌ی خطوط metric یکسان دارد، یک supertype fact کافی است و subtype fact لازم نیست. با این حال subtype dimension اختصاصی می‌تواند برای تحلیل یک محصول descriptor غنی‌تر فراهم کند؛ برای تحلیل فرامحصولی supertype dimension استفاده می‌شود (p. 295).

### بررسی Dimension قابل تعویض آنی

بخش brokerage می‌تواند یک fact روزانه‌ی high-low-close سهام و copy جدا stock dimension با ویژگی محرمانه‌ی هر client داشته باشد. Dimension مناسب در زمان query به fact وصل می‌شود. کلید مشترک باقی می‌ماند، ولی referential integrity relational احتمالاً باید برای swap مستقل هر کوئری غیرفعال شود؛ این تکنیک به کنترل دسترسی و عملیات دقیق نیاز دارد (p. 296).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Dimension مستقل برای account context | ورودی کوچک‌تر و رشد type 2 کمتر | Star با FK بیشتر و conformed definition (pp. 283–286) |
| Household key در fact | تاریخ رابطه‌ی حساب و خانوار | Matching و قاعده‌ی تخصیص تخصصی (pp. 286–287) |
| Bridge با وزن | گزارش holder با total درست | تفکیک weighted از impact و join پیچیده‌تر (pp. 287–289) |
| Mini-dimension ماهانه | ردگیری رفتار متغیر بدون بادکردن account | Band و نگهداری چند کلید (pp. 289–291) |
| Dynamic band table | مرز دلخواه در زمان کوئری | Scan بزرگ و index روی مقدار fact (pp. 291–292) |
| Supertype/subtype | دید global و جزئیات خط کسب‌وکار | تکرار metric مشترک و چند schema (pp. 293–295) |
| Hot swappable dimension | ویژگی اختصاصی client روی fact مشترک | کنترل integrity و انتخاب امن dimension (p. 296) |

## فراتر از کتاب

- از نظر vault تفاوت impact و allocation فقط ظاهر گزارش نیست: impact می‌پرسد کدام holder به چه حجم حساب «دسترسی یا ارتباط» دارد، اما weighted report حساب را بین holderها «سهیم» می‌کند. مجموع اول می‌تواند بیشتر از واقعیت و مجموع دوم باید برابر واقعیت باشد.
- درباره‌ی Supertype/subtype قراردادی برای جلوگیری از انتخاب کاذب بین یک جدول پهن پر از null و siloهای کاملاً ناسازگار است. کلید مشترک، پل بین دو دید است.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۴](04-inventory.md) مانده‌ی semi-additive و mini-dimension، [فصل ۷](07-accounting.md) bridge و تاریخ رابطه، [فصل ۸](08-customer-relationship-management.md) householding و conformity و [فصل ۱۱](11-telecommunications.md) بازبینی dimension کم را ادامه می‌دهند.

> **In practice:** در reference stack، snapshot ماهانه‌ی حساب در Gold با product و household و status مشترک منتشر می‌شود. Bridge مالکان و band definition جدول مستقل‌اند و view جدا برای گزارش weighted و impact ساخته می‌شود. Metric مشترک در supertype و metric اختصاصی در schema خط کسب‌وکار می‌ماند و surrogate key در هر دو یکسان است.
>
> **Your turn:** گزارش مانده بر اساس مشتری، حساب مشترک دو نفره را برای هر دو نفر کامل می‌آورد و grand total بیشتر از مانده‌ی بانک است. آیا مدل الزاماً اشتباه است؟
>
> *Answer:* اگر هدف impact report باشد، overcount موردانتظار و باید برچسب‌گذاری‌شده باشد. برای گزارش correctly weighted باید weighting factor bridge اعمال شود و مجموع وزن هر حساب ۱ باشد تا total اصلی حفظ شود (pp. 287–288).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **چرا product و branch از account dimension جدا می‌شوند؟**

   *Answer:* موجودیت‌های طبیعی با ریتم تغییر متفاوت و رابطه‌ی many-to-many‌اند؛ dimension مستقل فیلتر و rollup ساده‌تر و رشد type 2 حساب بزرگ را کمتر می‌کند (pp. 283–284).

2. **مانده‌ی ماهانه چگونه در چند دوره خلاصه می‌شود؟**
   - [ ] با جمع زدن مانده‌ی همه‌ی ماه‌های آن بازه
   - [x] با میانگین گرفتن از مانده‌ها روی تعداد دوره‌ها
   - [ ] با برداشتن بزرگ‌ترین مانده در آن بازه

   *Answer:* Account balance مانند inventory balance روی زمان additive نیست و average می‌شود (p. 285).

3. **چرا household key در snapshot قرار می‌گیرد؟**

   *Answer:* تا تغییر تاریخی رابطه‌ی account و household در fact ثبت شود و account dimension بزرگ برای هر تغییر خانوار نسخه‌ی نوع ۲ تازه نسازد (p. 287).

4. **تفاوت weighted report و impact report چیست؟**

   *Answer:* اولی fact را با وزن بین holderها تخصیص می‌دهد و total را حفظ می‌کند؛ دومی کل fact را به هر holder نسبت می‌دهد و می‌تواند overcount داشته باشد (p. 288).

5. **چرا subtype باید metric و ویژگی مشترک را هم داشته باشد؟**

   *Answer:* تا تحلیل کامل یک خط کسب‌وکار بدون join به supertype انجام شود؛ کلید surrogate با supertype یکسان باقی می‌ماند (pp. 294–295).

6. **دسته‌بندی یا banding پویا چگونه اجرا می‌شود؟**

   *Answer:* Fact عددی با شرط کران پایین و بالا به band definition وصل می‌شود؛ نام بازه header و sort order ترتیب گزارش است و چند band group می‌توانند هم‌زمان وجود داشته باشند (pp. 291–292).

7. **حسابی دو صاحب دارد و گزارش مانده بر حسب مشتری، جمع بانک را بیشتر از واقعیت نشان می‌دهد. bridge چه چیزی کم دارد؟**

   *Answer:* ضریب وزن. جمع ضریب‌های هر حساب باید دقیقاً ۱ باشد تا مانده میان دو نفر تقسیم شود (pp. 287–289). اگر گزارش عمداً «مانده‌ی هر مشتری» بدون وزن است، نباید جمع کل زیرش بیاید.
