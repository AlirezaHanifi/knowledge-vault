---
book: the-data-warehouse-toolkit
chapter: 14
title: "Healthcare"
pages: "339–352"
translated_title: "سلامت"
lang: fa
---

# فصل ۱۴: سلامت

[فصل ۱۳: آموزش →](13-education.md) · [کتاب](../README.md) · [فصل ۱۵: تجارت الکترونیک ←](15-electronic-commerce.md)

## خلاصه

فصل ۱۴ داده‌ی بالینی، مالی و عملیاتی سلامت را در bus matrix مشترک قرار می‌دهد. Claim line با accumulating snapshot از treatment تا zero balance دنبال می‌شود، diagnosis چندمقداری با group bridge حفظ می‌شود و نتیجه‌ی آزمون sparse با measurement type مدل می‌شود. متن و تصویر از مسیر تحلیل عددی جدا می‌مانند و داده‌ی دیررس نه استثنا، بلکه الگوی رایج ETL در این حوزه است.

## نکته‌های کلیدی

- **یادآوری:** **Patient مهم‌ترین dimension مشترک است**: یکپارچگی identifier و privacy، شرط اتصال encounter و charge و outcome و utilization است (pp. 339–342).
- **یادآوری:** **Claim line یک snapshot انباشته دارد**: هشت نقش date مسیر billing و payment و zero balance را نشان می‌دهند و همان ردیف update می‌شود (pp. 342–345).
- **یادآوری:** **Transaction مکمل ضروری است**: چند payment برای یک line یا یک payment برای چند claim در سناریوی استاندارد snapshot نمی‌گنجد (p. 343).
- **یادآوری:** **Diagnosis نقش ثابت ندارد**: تعداد باز و غیرقابل‌پیش‌بینی diagnosis با group key و bridge مدل می‌شود، نه چند FK با جایگاه مبهم (pp. 345–347).
- **یادآوری:** **Bridge سلامت معمولاً impact report می‌دهد**: وزن واقعی برای سهم هر diagnosis در cost و treatment دشوار است و overcount باید آشکار باشد (pp. 346–347).
- **یادآوری:** **Measurement type برای sparsity است**: یک ردیف برای هر observation، نوع و واحد را در dimension می‌گذارد و null را حذف می‌کند؛ با density زیاد به ستون ثابت برمی‌گردیم (pp. 349–350).
- **یادآوری:** **Late arriving data باید بومی پشتیبانی شود**: procedure هفته‌ها دیر و profile با effective date گذشته، کلید و تاریخ را دشوار می‌کند (pp. 351–352).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش مطالعه‌ی موردی سلامت و ماتریس bus — p. 339
- بخش billing و payment ادعا — p. 342
  - بخش نقش‌های date dimension — p. 345
  - بخش diagnosis چندمقداری — p. 345
  - بخش سوپرتایپ و ساب‌تایپ charge — p. 347
- بخش electronic medical record — p. 348
  - بخش measurement type برای fact sparse — p. 349
  - بخش comment متن آزاد — p. 350
  - بخش تصویر — p. 350
- بخش utilization موجودی facility و equipment — p. 351
- بخش تغییر retroactive — p. 351
- بخش جمع‌بندی — p. 352

## یادداشت‌ها

هدف سلامت هم‌زمان بهبود patient outcome و operational efficiency است. Claim ساختارمند تصویر بالینی کامل نیست؛ EMR شامل lab و prescription و note و order و outcome نیز هست. ادغام این دو برای ارزیابی کیفیت، cost و risk لازم است (pp. 339–341).

### مطالعه‌ی موردی سلامت و ماتریس bus

![ماتریس فرایندهای بالینی و درآمدی و عملیاتی با بیمار و پزشک و تسهیلات و تشخیص و پرداخت‌کننده](../figures/14-01.png)

*Figure 14-1 (p. 340): encounter و procedure و lab و charge و claim و bed utilization با dimension مشترک کنار هم قرار می‌گیرند.*

در این بخش، Patient و physician و payer و procedure و diagnosis و facility و equipment و medication و lab test باید conform شوند. Patient matching به‌سبب identifier ناسازگار دشوار است و HIPAA حریم خصوصی و security سخت‌گیرانه می‌خواهد. Diagnosis و procedure با استانداردهایی مانند ICD و HCPCS/CPT و CDT ساختار قابل‌اتکاتری دارند (pp. 341–342).

### بررسی Billing و payment ادعا

در این بخش، Transaction grain تمام charge و payment را حفظ می‌کند و periodic snapshot برای فرایند بلندمدت مناسب است. Claim کوتاه‌عمر با accumulating snapshot در grain یک ردیف برای هر claim line مدل می‌شود؛ از ایجاد تا وضعیت فعلی روی همان ردیف جمع می‌شود (pp. 342–343).

در این بخش، Milestoneها treatment و billing به primary/secondary/responsible party، آخرین payment هر payer و zero balance‌اند. Billed و paid هر منبع و total paid و collections و write-off و unpaid balance و length of stay و lagها measure‌اند. تاریخ هنوز نامعتبر به ردیف To Be Determined در date dimension اشاره می‌کند، نه null (pp. 343–344).

در این بخش، Update مخرب روی ردیف، DBA را با storage و performance درگیر می‌کند. Treatment date ثابت است و partition بر آن در طول update پایدارتر می‌ماند. Paymentهای چندگانه و تخصیص یک payment به چند claim به transaction schema جدا نیاز دارد (pp. 343–345).

#### نقش‌های date dimension

هشت FK نباید هم‌زمان به یک alias date وصل شوند؛ هشت view با نام ستون متمایز روی یک جدول فیزیکی ساخته می‌شود. Payer primary/secondary و physician admitting/attending/referring/consulting نیز role playing دارند (p. 345).

#### بررسی Diagnosis چندمقداری

یک procedure یا lab می‌تواند با چند diagnosis همراه باشد و بیمار بستری ممکن است ۲۰ diagnosis هم‌زمان داشته باشد. سه slot ثابت هم ظرفیت کم می‌آورد و هم کوئری را مجبور به جست‌وجو در همه‌ی slotها می‌کند. Primary admitting/discharge نقش روشن‌اند، اما باقی diagnosisها مجموعه‌ی باز دارند (pp. 345–346).

![Diagnosis group bridge میان claim line و diagnosis dimension با کد و دسته‌بندی توصیفی](../figures/14-03.png)

*Figure 14-3 (p. 346): هر diagnosis عضو گروه یک ردیف bridge دارد و grain claim line تغییر نمی‌کند.*

وزن‌دهی واقعی سهم diagnosisها در bill معمولاً ممکن نیست. Impact report کل مبلغ را به هر diagnosis مرتبط نسبت می‌دهد و overcount را می‌پذیرد؛ وزن مصنوعی بهتر نیست. اگر ابزار PK/FK سخت‌گیر باشد، diagnosis group dimension خالی از descriptor میان fact و bridge قرار می‌گیرد (pp. 346–347).

گروه‌های تکرارشونده باید در ETL lookup و reuse شوند، نه یک group تازه برای هر encounter. اگر diagnosis group در طول بستری تغییر کند، begin/end روی bridge تاریخ رابطه را نگه می‌دارد (p. 347).

#### سوپرتایپ و ساب‌تایپ charge

![Subtype بستری با نقش پزشک پذیرش و معالج و گروه تشخیص پذیرش و ترخیص](../figures/14-05.png)

*Figure 14-5 (p. 348): schema مشترک claim با descriptor اختصاصی hospital stay تخصصی می‌شود.*

در این بخش، Admitting diagnosis برای همه‌ی treatmentهای یک stay یکسان و discharge diagnosis تا ترخیص ناشناخته است. تیم جراحی پیچیده می‌تواند primary responsible physician و group bridge برای بقیه‌ی staff داشته باشد. Charge مشترک در supertype و جزئیات inpatient/outpatient در subtype باقی می‌ماند (pp. 347–348).

### Electronic medical record

در این بخش، EMR عدد و note و تصویر با variability و volume بالا تولید می‌کند. همه‌ی آن‌ها یک نوع fact نیستند و presentation باید بر اساس sparsity و نوع مصرف انتخاب شود (pp. 348–349).

#### بررسی Measurement type برای fact sparse

![Fact نتیجه‌ی آزمون با measurement type و واحد و مقدار مشاهده‌شده](../figures/14-06.png)

*Figure 14-6 (p. 349): grain یک ردیف برای هر measurement در هر event است و نوع اندازه‌گیری معنای amount عمومی را مشخص می‌کند.*

در این بخش، Measurement تازه با ردیف dimension و بدون تغییر schema اضافه می‌شود و فقط observation موجود ردیف دارد. ده نتیجه‌ی یک test به ده ردیف تبدیل می‌شود؛ در lab بسیار sparse قابل‌قبول و در fact متراکم حجم اضافی است (pp. 349–350).

جمع یا محاسبه‌ی دو observation یک event به واکشی دو ردیف نیاز دارد و SQL داخل ردیف ساده‌تر است. واحد و additivity باید جلوی ترکیب amount ناسازگار را بگیرد؛ cube برای محاسبه‌ی بین measurement type منعطف‌تر است (p. 350).

#### بررسی Comment متن آزاد

در این بخش، Clinical note ابتدا در صورت امکان به ویژگی قابل‌تحلیل parse می‌شود، ولی متن کامل حفظ می‌شود. Text آزاد degenerate نیست و در fact قرار نمی‌گیرد. Comment تکرارشونده به comments dimension و comment تقریباً یکتا به transaction event dimension می‌رود؛ drill به متن پس از فیلتر بسیار انتخابی انجام می‌شود (p. 350).

#### تصویر

در این بخش، Filename مانند JPEG دسترسی ابزارهای ایجاد و مشاهده و ویرایش را آسان می‌کند، ولی file store باید با fact هماهنگ بماند. BLOB در database تصویر را در همان مرز نگهداری می‌کند، با هزینه‌ی ذخیره و دسترسی متفاوت. انتخاب باید به چرخه‌ی عمر و مصرف تصویر بستگی داشته باشد (pp. 350–351).

### بررسی Utilization موجودی facility و equipment

در این بخش، Bed می‌تواند snapshot در midnight یا shift start با patient و physician و nurse داشته باشد. Transaction جدا هر fill/vacate را ثبت می‌کند و operating room وضعیت pre/post-operation و downtime و duration دارد. اگر تغییر کم‌فرکانس باشد، timespan fact با effective/expiration وضعیت طولانی bed را بدون snapshot متراکم نشان می‌دهد (p. 351).

### تغییر retroactive

در این بخش، Procedure چند هفته دیر و patient profile با effective چند ماه قبل، late arriving fact و dimension می‌سازد. هرچه delay بیشتر، کلید contemporary و reconciliation دشوارتر است. در healthcare این حالت ممکن است مسیر غالب باشد و باید در طراحی ETL اصلی حساب شود؛ فصل ۱۹ تکنیک‌ها را ادامه می‌دهد (pp. 351–352).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Claim accumulating snapshot | وضعیت unpaid و lag و zero balance ساده | Update ردیف و transaction مکمل لازم است (pp. 342–345) |
| Diagnosis group bridge | مجموعه‌ی باز بدون تغییر grain | Impact و overcount و reuse گروه (pp. 345–347) |
| Charge supertype/subtype | دید مشترک و جزئیات بستری/سرپایی | Role و diagnosis group بیشتر (pp. 347–348) |
| Measurement type | توسعه‌ی observation بدون DDL و null | حجم ردیف و محاسبه‌ی بین ردیفی (pp. 349–350) |
| Comment بیرون از fact | متن حفظ و metric سبک می‌ماند | Join کند در drill متنی (p. 350) |
| Bed transaction/snapshot/timespan | نمای متناسب با نوسان utilization | انتخاب grain و وضعیت دقیق لازم است (p. 351) |
| ETL برای late data | تاریخ واقعی رویداد و profile | کلید و reconciliation دشوارتر (pp. 351–352) |

## فراتر از کتاب

- از نظر vault در diagnosis، «تعداد ردیف درست» و «مجموع عددی درست» دو هدف جدا هستند: bridge رابطه‌ی بالینی را درست نگه می‌دارد، ولی بدون قاعده‌ی allocation نباید وعده‌ی total بدون تکرار در برش diagnosis بدهد.
- درباره‌ی Measurement type مصالحه‌ی schema ثابت و مدل کاملاً انتزاعی است. مقدار generic فقط تا وقتی قابل‌قبول است که واحد و معنای آن همیشه در کنار ردیف و در قواعد کوئری اجباری باشد.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۴](04-inventory.md) سه نوع fact، [فصل ۷](07-accounting.md) bridge تاریخ‌دار، [فصل ۸](08-customer-relationship-management.md) timespan و abnormal scenario، [فصل ۹](09-human-resources-management.md) comment، [فصل ۱۰](10-financial-services.md) وزن و supertype و [فصل ۱۹](19-etl-subsystems-and-techniques.md) late arriving data را پوشش می‌دهند.

> **In practice:** در reference stack، encounter و claim line و lab observation جداول Gold مستقل با patient و facility و date مشترک دارند. Diagnosis group در ETL reuse می‌شود و گزارش impact صریح نام‌گذاری می‌شود. دسترسی به داده‌ی بالینی با view محدود، comment و image بیرون از metric و late arriving data در مسیر reconciliation اصلی پردازش می‌شود.
>
> **Your turn:** گزارش مجموع billed amount بر اساس diagnosis، یک claim با سه diagnosis را سه بار می‌شمارد. آیا باید برای هر diagnosis وزن مساوی یک‌سوم گذاشت؟
>
> *Answer:* نه، بدون قاعده‌ی business برای سهم واقعی diagnosis وزن مصنوعی توجیه ندارد. این گزارش impact است و overcount باید آشکار شود؛ در صورت نیاز به total مالی، روی grain claim بدون برش diagnosis گزارش می‌گیریم (pp. 346–347).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. پرسش: **Grain claim accumulating snapshot چیست؟**

   *Answer:* یک ردیف برای هر line روی medical claim، از ایجاد تا وضعیت فعلی، با تاریخ و مبلغ و lag انباشته روی همان ردیف (p. 343).

2. **چرا هشت تاریخ claim به یک alias date وصل نمی‌شوند؟**
   - [ ] چون هشت جدول فیزیکی date لازم است
   - [x] چون هر FK نقش مستقل دارد و view با نام متمایز معنای آن را روشن می‌کند
   - [ ] چون فقط treatment date واقعی است

   *Answer:* هشت view روی یک date فیزیکی، semantic independence و نام قابل‌فهم در BI می‌سازند (p. 345).

3. **چرا diagnosis group bridge بهتر از سه diagnosis FK است؟**

   *Answer:* تعداد diagnosis باز است و نقش ثابت ندارد؛ slot ثابت محدود و کوئری فیلتر را بین ستون‌ها پیچیده می‌کند، اما bridge همه‌ی عضوها را در grain ثابت نگه می‌دارد (pp. 345–346).

4. پرسش: **Measurement type چه زمانی مناسب است؟**

   *Answer:* برای measurement بسیار sparse و ناهمگن با unit در dimension؛ با متراکم‌شدن measureها، ستون ثابت به‌سبب حجم و محاسبه‌ی بین ردیفی بهتر است (pp. 349–350).

5. پرسش: **Comment بالینی چگونه ذخیره می‌شود؟**

   *Answer:* در comments dimension برای cardinality پایین یا transaction event dimension برای متن تقریباً یکتا؛ متن آزاد داخل fact و تحت نام degenerate قرار نمی‌گیرد (p. 350).

6. **چرا late arriving data در سلامت طراحی اصلی می‌خواهد؟**

   *Answer:* رویداد و backdated profile ممکن است هفته‌ها یا ماه‌ها دیر برسد و الگوی رایج باشد؛ کلید معتبر زمان رویداد و reconciliation باید در ETL پشتیبانی شود (pp. 351–352).
