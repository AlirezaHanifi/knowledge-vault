---
book: the-data-warehouse-toolkit
chapter: 7
title: "Accounting"
pages: "201–227"
translated_title: "حسابداری"
lang: fa
---

# فصل ۷: حسابداری

[فصل ۶: مدیریت سفارش →](06-order-management.md) · [کتاب](../README.md) · [فصل ۸: مدیریت ارتباط با مشتری ←](08-customer-relationship-management.md)

## خلاصه

فصل ۷ general ledger را با snapshot پایان دوره و journal transaction مدل می‌کند، بودجه را به زنجیره‌ی budget و commitment و payment تبدیل می‌کند و برای سازمان‌های نامتعادل، hierarchy bridge table معرفی می‌کند. تمرکز بر grain و additivity ادامه دارد: مانده semi-additive است، YTD محاسبه می‌شود و بودجه با net change نه snapshot وضعیت ذخیره می‌شود. Consolidated fact برای actual و budget مفید است، ولی نباید جای داده‌ی اتمی را بگیرد.

## نکته‌های کلیدی

- **دفتر کل دو نمای مکمل دارد**: snapshot پایان دوره برای مانده و trend و journal transaction برای ردگیری جزئیات و anomaly (pp. 203–207).
- **یادآوری:** **Chart of accounts باید decode و conform شود**: معنای پنهان در digitهای account به ویژگی مستقل تبدیل و uniform chart بین واحدها هم‌تعریف می‌شود (pp. 203–204).
- **یادآوری:** **Ledger dimension فیلتر اجباری دارد**: کوئری بدون انتخاب یک ledger می‌تواند کتاب‌های موازی را چندبار بشمارد؛ view پیش‌فیلترشده راه انتشار امن است (p. 205).
- **یادآوری:** **YTD در fact ذخیره نمی‌شود**: total تجمعی در grain ردیف صادق نیست و با برش‌های دلخواه بیش‌نمایش می‌دهد؛ BI یا cube آن را محاسبه می‌کند (p. 206).
- **یادآوری:** **Grain بودجه net change است**: تغییر مثبت و منفی در ماه اثر additive دارد و وضعیت فعلی از جمع تاریخ به دست می‌آید؛ snapshot ماهانه ردیف تکراری و محاسبه‌ی دشوار می‌سازد (pp. 210–213).
- **یادآوری:** **Hierarchy bridge ساختار را از dimension جدا می‌کند**: ردیف برای هر مسیر parent به descendant، traversal با SQL معمولی، shared ownership و تاریخ‌دار شدن را ممکن می‌کند (pp. 215–224).
- **یادآوری:** **Consolidation مکمل است، نه جایگزین atomic**: actual و budget فقط با grain و dimension مشترک کنار هم می‌آیند و fact جزئی برای drill down باقی می‌ماند (pp. 224–225).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش مطالعه‌ی موردی حسابداری و ماتریس bus — p. 202
- بخش داده‌ی general ledger — p. 203
  - بخش snapshot دوره‌ای general ledger — p. 203
  - بخش chart of accounts — p. 203
  - بخش بستن دوره — p. 204
  - بخش factهای از ابتدای سال تا تاریخ — p. 206
  - بخش مرور دوباره‌ی چند ارز — p. 206
  - بخش transactionهای journal در general ledger — p. 206
  - بخش چند تقویم مالی — p. 208
  - بخش drilling down در سلسله‌مراتب چندسطحی ledger — p. 209
  - بخش صورت‌های مالی — p. 209
- بخش فرایند بودجه‌ریزی — p. 210
- بخش سلسله‌مراتب ویژگی‌های dimension — p. 214
  - بخش سلسله‌مراتب موقعیتی با عمق ثابت — p. 214
  - بخش سلسله‌مراتب کمی ragged با عمق متغیر — p. 214
  - بخش سلسله‌مراتب ragged با عمق متغیر — p. 215
  - بخش مالکیت مشترک در سلسله‌مراتب ragged — p. 219
  - بخش سلسله‌مراتب ragged متغیر در زمان — p. 220
  - بخش تغییر سلسله‌مراتب ragged — p. 220
  - بخش روش‌های جایگزین مدل‌سازی سلسله‌مراتب ragged — p. 221
  - بخش مزیت bridge table برای سلسله‌مراتب ragged — p. 223
- بخش جدول fact تلفیقی — p. 224
- بخش نقش OLAP و راه‌حل‌های تحلیلی بسته‌ای — p. 226
- بخش جمع‌بندی — p. 227

## یادداشت‌ها

در این بخش، DW/BI برای مالی، دسترسی مشترک و قابل‌فهم به trend و variance و anomaly می‌دهد و امکان drill از خلاصه به journal را می‌سازد. Account و organization بیشتر ویژه‌ی فرایندهای مالی‌اند و لزوماً با customer و product operational conform نمی‌شوند؛ نباید وعده‌ی تطبیق خودکار GL و گزارش operational داده شود (pp. 202–206).

### مطالعه‌ی موردی حسابداری و ماتریس bus

در این بخش، Bus matrix شامل G/L transaction و snapshot و budget و commitment و payment و actual-budget variance است. Dimensionهای ledger و account و organization مشترک این زنجیره‌اند و budget line یا commitment و payment در فرایند مربوط اضافه می‌شوند (pp. 202–203).

### داده‌ی general ledger

در این بخش، General ledger اطلاعات subledgerهای purchasing و payable و receivable را به هم وصل می‌کند. Snapshot و journal transaction هر دو لازم‌اند؛ اولی برای وضعیت پایان دوره و دومی برای جزئیات رویداد مالی (p. 203).

#### بررسی Snapshot دوره‌ای general ledger

در این بخش، Grain یک ردیف برای هر accounting period در atomicترین سطح chart of accounts است. Period و ledger و account و organization و مانده‌ی پایان و debit و credit و net change در schema قرار می‌گیرند (pp. 203–205).

![Snapshot دفتر کل با دوره‌ی حسابداری و ledger و account و organization و چهار اندازه‌ی مالی](../figures/07-02.png)

*Figure 7-2 (p. 205): مانده‌ی پایان دوره semi-additive و debit و credit و تغییر خالص دوره اندازه‌های additive‌اند.*

در این بخش، Ledgerهای چندگانه در یک fact ممکن‌اند، ولی هر کوئری باید یک مقدار ledger انتخاب کند تا double count نشود. انتشار view جدا برای Final Approved Domestic Ledger و نسخه‌های دیگر ایمن‌تر است (p. 205).

#### Chart of accounts

کد account معمولاً هوشمند و چندبخشی است و نوع asset یا liability یا expense و rollup را در digitها پنهان می‌کند. این معنا به account type و category و نام خوانا تبدیل می‌شود. Cost center و department و division و business unit نیز در organization dimension قرار می‌گیرند (pp. 203–204).

در این بخش، Uniform chart of accounts همان conformed account dimension در زبان مالی است: Capital Expenditures و Office Supplies باید معنای یکسان در واحدها داشته باشند. Organization با عمق ثابت تخت و با ragged به تکنیک متغیر نیاز دارد (p. 204).

#### بستن دوره

قبل از close رسمی، reconciliation و balance چند روز طول می‌کشد. تمرکز فصل بر تحلیل نتیجه‌ی بسته‌شده است، هرچند trial balance می‌تواند در presentation area برای یافتن anomaly پیش از اصلاح operational بارگذاری شود. مانده‌ی پایان دوره برای جلوگیری از محاسبه از آغاز تاریخ در fact نگه داشته می‌شود (pp. 204–205).

#### بررسی Factهای از ابتدای سال تا تاریخ

در این بخش، Quarter-to-date و year-to-date روی هر ردیف fact ذخیره نمی‌شوند، چون در grain رویداد صادق نیستند و با sum دلخواه بیش‌نمایش می‌دهند. محاسبه در BI مناسب است و cube قاعده‌ی to-date را بهتر مدیریت می‌کند (p. 206).

#### مرور دوباره‌ی چند ارز

مانند سفارش، مبلغ local و corporate در همان ردیف و currency dimension برای نوع local نگه داشته می‌شود. تجمیع مدیریتی در corporate currency بدون کد پیچیده‌ی BI ممکن می‌شود (p. 206).

#### بررسی Transactionهای journal در general ledger

در این بخش، Grain یک ردیف برای هر journal entry line است. Account و organization و ledger و posting date و debit/credit indicator و مبلغ و journal number زمینه‌ی رویداد را می‌سازند. Effective accounting date می‌تواند نقش دوم داشته باشد و journal number معمولاً degenerate است؛ timestamp برای ترتیب لازم است اگر شماره مرتب نباشد (pp. 206–207).

در این بخش، Journal profile فقط وقتی ساخته می‌شود که type یا description غیرآزاد و تکرارشونده باشد؛ شماره‌ی entry همچنان در fact می‌ماند. Subledgerها grain پایین‌تر و dimension بیشتری دارند و fact مستقل می‌خواهند (p. 207).

#### چند تقویم مالی

با یک تقویم، fiscal period و calendar month هر دو ویژگی date روزانه‌اند، حتی اگر ۱۳ دوره‌ی چهارهفته‌ای با آغاز سپتامبر وجود داشته باشد. چند تقویم کم‌تعداد می‌توانند مجموعه‌ی ستون متمایز در date داشته باشند (p. 208).

برای تعداد زیاد، سه انتخاب مطرح است: outrigger با کلید date و subsidiary و یک ردیف روزانه برای هر subsidiary، date dimension physical جدا با surrogate مشترک، یا FK به subsidiary fiscal period در fact. انتخاب سومی مصرف را ساده و ETL را سنگین‌تر می‌کند (p. 208).

#### بررسی Drilling down در سلسله‌مراتب چندسطحی ledger

برای ledgerهای department و division و enterprise که ردیف‌های parent/child در fact دارند، fact surrogate key و parent snapshot key اضافه می‌شود. از ردیف سطح بالا می‌توان ردیف‌هایی را یافت که parent آن‌ها همان کلید است و لایه‌ی پایین‌تر را دید؛ این لینک برای drill در همان fact است، نه جایگزین drill across بین فرایندها (p. 209).

#### صورت‌های مالی

صورت رسمی balance sheet و income statement از سیستم operational منتشر می‌شود. DW/BI می‌تواند aggregate مکمل با accounting period و cost center و statement line label بسازد تا trend و ratio مدیریتی ساده شود، نه این‌که جای سیستم رسمی را بگیرد (pp. 209–210).

### فرایند بودجه‌ریزی

بودجه زنجیره‌ای از budget و commitment و payment است. Snapshot ماهانه‌ی وضعیت هر line انتخاب ضعیفی است: همه‌ی measureها semi-additive، تغییر دوره نیازمند تفریق snapshotها و ردیف بدون تغییر تکراری است. Grain پیشنهادی net change بودجه‌ی line و account و cost center در ماه است (pp. 210–212).

![Fact بودجه با effective date و budget line item و account و organization و budget amount](../figures/07-06.png)

*Figure 7-6 (p. 212): هر ردیف تغییر خالص بودجه را ثبت می‌کند و سال یا نسخه‌ی بودجه در dimension line قرار دارد.*

نسخه‌ی اولیه در زمان approval درج می‌شود و اصلاح بعدی ردیف مثبت یا منفی تازه است؛ مثال کتاب ۲۰۰٬۰۰۰ دلار اولیه، ۴۰٬۰۰۰ افزایش و ۲۵٬۰۰۰ کاهش را نشان می‌دهد. Budget amount additive است و جمع تا تاریخ، بودجه‌ی فعلی را می‌دهد؛ فیلتر یک ماه فقط تغییرهای همان ماه را نشان می‌دهد (pp. 212–213).

اگر line به چند G/L account مربوط باشد، به accountها allocate می‌شود. Commitment سند تعهد و party را اضافه و payment نوع پرداخت و payee را به زنجیره می‌افزاید. مقایسه‌ی سه فرایند با sum جدا تا تاریخ و drill across روی header مشترک انجام می‌شود (pp. 212–213).

### سلسله‌مراتب ویژگی‌های dimension

در این بخش، Hierarchy مجموعه‌ای از رابطه‌های many-to-one است. Calendar و account و geography و organization می‌توانند ساختار کاملاً متفاوت داشته باشند و یک الگوی ثابت برای همه کافی نیست (p. 214).

#### سلسله‌مراتب موقعیتی با عمق ثابت

در این بخش، Day به fiscal period به year و day به month به year دو مسیر ثابت و موازی در date dimension‌اند. هر سطح باید نام معنادار مانند department یا division داشته باشد. Level-1 و Level-2 انتزاعی، ragged را پنهان و محل فیلتر و معنای گزارش را مبهم می‌کند (p. 214).

#### سلسله‌مراتب کمی ragged با عمق متغیر

اگر دامنه‌ی عمق محدود باشد، حداکثر سطح‌ها با نام معنادار نگه داشته می‌شود و قاعده‌ی governance تعیین می‌کند نام city در district و zone خالی تکرار شود یا Not Applicable بیاید. برای اختلاف چهار تا شش سطح ممکن است، ولی با عمق بسیار متغیر مدل موقعیتی شکننده می‌شود (pp. 214–215).

#### سلسله‌مراتب ragged با عمق متغیر

در این بخش، Pointer بازگشتی parent در dimension، ساختار را به جدول قفل می‌کند و تغییر node سطح بالا یا نوع ۲ را به زیردرخت سرایت می‌دهد. Recursive SQL برای مصرف عمومی هم محدودیت دارد. Bridge مستقل، grain یک ردیف برای هر مسیر parent به همه‌ی descendantها و خودش را دارد (pp. 215–217).

ستون‌های parent و child و depth و highest parent و lowest child امکان انتخاب کل زیردرخت یا فقط leaf را می‌دهند. در مثال ۱۳ گره‌ای ۴۳ مسیر ساخته می‌شود و query روی node ریشه بدون traversal لحظه‌ای به همه‌ی factهای زیردرخت می‌رسد (pp. 216–218).

برای rollup معمولی، organization باید به یک parent محدود شود؛ فیلتر چند parent مانند همه‌ی سازمان‌های California مسیرهای هم‌پوشان و overcount می‌سازد. در این حالت کوئری سفارشی با مجموعه‌ی distinct child لازم است (p. 217).

#### مالکیت مشترک در سلسله‌مراتب ragged

در این بخش، Ownership percentage روی مسیرها امکان مالکیت ۵۰/۵۰ یک node توسط دو parent را می‌دهد. مبلغ node با وزن مناسب در هر شاخه بالا می‌رود و فقط مسیرهای مربوط به آن مالکیت تغییر می‌کنند (p. 219).

#### سلسله‌مراتب ragged متغیر در زمان

![Bridge سازمان با parent و child و عمق و flagها و دو timestamp اثر و انقضا میان dimension و fact دفتر کل](../figures/07-14.png)

*Figure 7-14 (p. 220): تاریخ روی bridge رابطه‌ی ساختاری را version می‌کند، نه فقط ویژگی سازمان را.*

مسیر قدیمی end effective می‌گیرد و مسیر تازه درج می‌شود. هر کوئری باید یک لحظه برای bridge انتخاب کند؛ وگرنه مسیرهایی که هم‌زمان وجود نداشته‌اند با هم واکشی و fact چندبار شمرده می‌شود (p. 220).

#### تغییر سلسله‌مراتب ragged

برای جابه‌جایی زیردرخت در bridge ایستا، فقط مسیرهای خارجی ورودی به گروه حذف و مسیرهای والد تازه درج می‌شوند؛ رابطه‌های داخلی زیردرخت ثابت‌اند. در bridge تاریخ‌دار، مسیرهای قدیمی expire و مسیرهای تازه با effective date ساخته می‌شوند (pp. 220–221).

#### روش‌های جایگزین مدل‌سازی سلسله‌مراتب ragged

در این بخش، Pathstring مسیر ریشه تا node را در متن نگه می‌دارد و wildcard کوئری را ساده می‌کند، ولی درج node می‌تواند برچسب همه‌ی siblingهای سمت راست را عوض کند. Modified preordered tree traversal دو عدد left و right می‌دهد و leaf را با اختلاف یک تشخیص می‌دهد، ولی تغییر ساختار ممکن است شماره‌گذاری بخش بزرگی از درخت را باطل کند (pp. 221–223).

#### مزیت bridge table برای سلسله‌مراتب ragged

در این بخش، Bridge به ETL و کوئری بیشتر نیاز دارد، ولی rollup جایگزین، shared ownership، تغییر زمان، type 2 و تغییر موضعی ساختار را پشتیبانی می‌کند. همان bridge می‌تواند برای budget و commitment و payment مشترک باشد (pp. 223–224).

![سه fact بودجه و تعهد و پرداخت در زنجیره و organization map مشترک برای اتصال به dimension سازمان](../figures/07-18.png)

*Figure 7-18 (p. 224): سلسله‌مراتب سازمانی یکسان برای drill across و rollup هر سه فرایند استفاده می‌شود.*

### جدول fact تلفیقی

در این بخش، Actual-budget variance که مکرر استفاده می‌شود می‌تواند consolidated fact با period و account و organization و actual و budget و difference باشد. در تحلیل چندارزی، نرخ effective و planned هر دو می‌توانند معنا داشته باشند تا نوسان ارز از عملکرد مدیر جدا شود (pp. 224–225).

در این بخش، Consolidation فقط روی grain و dimensionality مشترک است و معمولاً least common denominator را انتخاب می‌کند. Atomic factهای منبع باید باقی بمانند؛ ساختن dimension یا fact مصنوعی برای تطبیق یک‌به‌یک grain متفاوت ممنوع است (p. 225).

### نقش OLAP و راه‌حل‌های تحلیلی بسته‌ای

در این بخش، OLAP برای مالی rollup و محاسبه‌ی بین ردیفی و ترتیب statement و debit/credit و consolidation و security خلاصه/جزئیات را خوب پشتیبانی می‌کند. Package تحلیلی می‌تواند زمان و ریسک را کم کند، ولی مجموعه‌ی packageهای finance و CRM و HR بدون conformed dimension silo تازه می‌سازد؛ خرید نیاز به یکپارچگی را حذف نمی‌کند (p. 226).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Snapshot دفتر کل | مانده و مقایسه‌ی دوره‌ای سریع | مانده semi-additive و ledger باید محدود شود (pp. 203–206) |
| Journal transaction | Drill به منشأ anomaly | حجم جزئیات و نقش posting و effective date (pp. 206–207) |
| Net change بودجه | تغییر و وضعیت فعلی هر دو با sum | معنای ردیف باید دقیق آموزش داده شود (pp. 210–213) |
| Bridge سلسله‌مراتب | SQL غیربازگشتی و ساختار مستقل و تاریخ‌دار | ساخت ETL و کنترل overcount و لحظه‌ی زمانی (pp. 215–224) |
| Consolidated actual-budget | Variance ساده و سریع | Grain مشترک و حفظ fact اتمی الزامی است (pp. 224–225) |
| OLAP یا package مالی | تابع مالی و مصرف سریع | Conformed dimension همچنان مسئولیت سازمان است (p. 226) |

## فراتر از کتاب

- از نظر vault hierarchy bridge را می‌توان «فهرست مسیرها» دانست، نه کپی درخت: dimension می‌گوید سازمان چیست و bridge می‌گوید در یک نسخه‌ی ساختار، چه کسی زیر چه کسی است. این جداسازی دلیل اصلی انعطاف آن است.
- درباره‌ی Net change بودجه نمونه‌ای از انتخاب grain بر اساس نوع پرسش است: وضعیت و تغییر هر دو از رویداد delta ساخته می‌شوند، ولی snapshot وضعیت برای delta به پیمایش و تفریق نیاز دارد.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۲](02-kimball-dimensional-modeling-techniques-overview.md) bridge و pathstring را فهرست می‌کند، [فصل ۶](06-order-management.md) ارز و P&L، [فصل ۹](09-human-resources-management.md) سلسله‌مراتب manager و [فصل ۱۶](16-insurance.md) consolidated fact و bus matrix جزئی را نشان می‌دهند.

> **In practice:** در reference stack، actual و budget جدول Gold جدا با account و organization و date مشترک دارند. اگر variance مکرر باشد، جدول تلفیقی در grain مشترک ساخته می‌شود ولی journal اتمی حذف نمی‌شود. KPI تا تاریخ در query محاسبه می‌شود و هر ledger یا نسخه‌ی تقویم با view صریح انتخاب می‌شود.
>
> **Your turn:** گزارش سلسله‌مراتب تاریخ‌دار، همه‌ی مسیرهای bridge را بدون فیلتر زمان به fact وصل می‌کند و بودجه بیش از مقدار واقعی است. علت و اصلاح چیست؟
>
> *Answer:* چند نسخه‌ی مسیر که در زمان‌های مختلف معتبر بوده‌اند هم‌زمان واکشی شده و fact چندبار آمده است. کوئری باید bridge را در یک لحظه‌ی مشخص freeze و مجموعه‌ی مسیرهای معتبر همان لحظه را انتخاب کند (p. 220).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **چرا ledger dimension باید در هر کوئری محدود شود؟**

   *Answer:* چند کتاب موازی می‌توانند همان واقعیت مالی را برای مقاصد مختلف نگه دارند؛ جمع بدون انتخاب یک ledger double count می‌سازد. View پیش‌فیلترشده توصیه می‌شود (p. 205).

2. **چرا YTD روی هر ردیف journal ذخیره نمی‌شود؟**
   - [ ] چون همیشه صفر است
   - [x] چون در grain ردیف صادق نیست و با برش و sum دلخواه بیش‌نمایش می‌دهد
   - [ ] چون تاریخ ندارد

   *Answer:* To-date باید در BI یا cube محاسبه شود، نه به‌عنوان measure روی رویداد اتمی (p. 206).

3. **بودجه‌ی فعلی با grain net change چگونه به دست می‌آید؟**

   *Answer:* مبلغ اولیه و همه‌ی deltaهای مثبت و منفی تا تاریخ مورد نظر جمع می‌شوند؛ فیلتر یک ماه فقط تغییرهای آن ماه را می‌دهد (pp. 212–213).

4. پرسش: **Grain hierarchy bridge چیست؟**

   *Answer:* یک ردیف برای هر مسیر parent به هر descendant و یک مسیر self، همراه depth و flagهای لازم. ساختار در bridge و توصیف عضو در dimension است (pp. 216–218).

5. **چرا فیلتر چند parent روی bridge می‌تواند overcount بسازد؟**

   *Answer:* یک child ممکن است از چند parent انتخاب‌شده چندبار ظاهر شود؛ برای چنین فیلتری مجموعه‌ی distinct child یا کوئری سفارشی لازم است (p. 217).

6. **شرط consolidated fact چیست؟**

   *Answer:* اندازه‌گیری‌ها باید grain و dimensionality مشترک واقعی داشته باشند و fact اتمی منبع برای جزئیات باقی بماند؛ تطبیق مصنوعی grainهای متفاوت مجاز نیست (p. 225).
