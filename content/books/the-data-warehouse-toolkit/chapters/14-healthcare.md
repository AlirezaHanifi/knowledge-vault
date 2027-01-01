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

- **بیمار مهم‌ترین dimension مشترک است**: یکپارچگی identifier و privacy، شرط اتصال encounter و charge و outcome و utilization است (pp. 339–342).
- **سطر claim یک snapshot انباشته دارد**: هشت نقش date مسیر billing و payment و zero balance را نشان می‌دهند و همان ردیف update می‌شود (pp. 342–345).
- **جدول transaction مکمل ضروری است**: چند payment برای یک line یا یک payment برای چند claim در سناریوی استاندارد snapshot نمی‌گنجد (p. 343).
- **جایگاه diagnosis نقش ثابت ندارد**: تعداد باز و غیرقابل‌پیش‌بینی diagnosis با group key و bridge مدل می‌شود، نه چند FK با جایگاه مبهم (pp. 345–347).
- **جدول bridge در سلامت معمولاً impact report می‌دهد**: وزن واقعی برای سهم هر diagnosis در cost و treatment دشوار است و overcount باید آشکار باشد (pp. 346–347).
- **نوع measurement برای sparsity است**: یک ردیف برای هر observation، نوع و واحد را در dimension می‌گذارد و null را حذف می‌کند؛ با density زیاد به ستون ثابت برمی‌گردیم (pp. 349–350).
- **پشتیبانی از late arriving data باید بومی باشد**: procedure هفته‌ها دیر و profile با effective date گذشته، کلید و تاریخ را دشوار می‌کند (pp. 351–352).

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

سلامت دو هدف هم‌زمان دارد: نتیجه‌ی بهتر برای بیمار و کار کم‌هزینه‌تر. داده‌ی claim ساختارمند است، ولی تصویر کامل درمان را نشان نمی‌دهد؛ پرونده‌ی الکترونیک یا EMR نتیجه‌ی آزمایش، نسخه، یادداشت، دستور پزشک و نتیجه‌ی درمان را هم دارد. برای سنجش کیفیت و هزینه و ریسک باید این دو را کنار هم گذاشت (pp. 339–341).

### مطالعه‌ی موردی سلامت و ماتریس bus

![ماتریس فرایندهای بالینی و درآمدی و عملیاتی با بیمار و پزشک و تسهیلات و تشخیص و پرداخت‌کننده](../figures/14-01.png)

*Figure 14-1 (p. 340): encounter و procedure و lab و charge و claim و bed utilization با dimension مشترک کنار هم قرار می‌گیرند.*

موجودیت‌های مشترک باید conform شوند: بیمار، پزشک، پرداخت‌کننده، خدمت درمانی، تشخیص، مرکز درمان، تجهیزات، دارو و آزمایش. یکی کردن بیمار سخت است، چون شناسه‌ها در سیستم‌ها یکی نیستند و HIPAA هم حریم خصوصی و امنیت سخت‌گیرانه می‌خواهد. تشخیص و خدمت درمانی وضع بهتری دارند، چون استانداردهایی مثل ICD و HCPCS/CPT و CDT ساختارشان را روشن کرده‌اند (pp. 341–342).

### بررسی Billing و payment ادعا

جدول transaction تمام charge و payment را حفظ می‌کند و periodic snapshot برای فرایند بلندمدت مناسب است. Claim کوتاه‌عمر با accumulating snapshot در grain یک ردیف برای هر claim line مدل می‌شود؛ از ایجاد تا وضعیت فعلی روی همان ردیف جمع می‌شود (pp. 342–343).

این snapshot از روز درمان شروع می‌شود و به صورت‌حساب برای بیمه‌ی اول، بیمه‌ی دوم و خود بیمار، آخرین پرداخت هر کدام، و صفر شدن مانده می‌رسد. اندازه‌هایش مبلغ صورت‌حساب و پرداخت هر منبع، جمع پرداخت، مبلغ سپرده به وصول، مبلغ بخشیده، مانده، مدت بستری و فاصله‌ی مرحله‌ها هستند. تاریخی که هنوز نرسیده null نیست؛ به ردیف To Be Determined در date اشاره می‌کند (pp. 343–344).

به‌روز کردن مخرب یک ردیف، یعنی بازنویسی آن، کار DBA را سخت می‌کند، چون هم جای ذخیره به هم می‌ریزد و هم سرعت افت می‌کند. تاریخ درمان عوض نمی‌شود، پس partition بر اساس آن در طول به‌روزرسانی‌ها ثابت می‌ماند. اگر یک سطر چند پرداخت دارد یا یک پرداخت میان چند claim پخش می‌شود، به یک schema جدا برای تراکنش‌ها نیاز دارید (pp. 343–345).

#### نقش‌های date dimension

هشت FK تاریخ را نباید هم‌زمان به یک alias از date وصل کنید. روی همان یک جدول فیزیکی هشت view با نام ستون متفاوت بسازید. پرداخت‌کننده‌ی اول و دوم، و پزشک پذیرش، معالج، ارجاع‌دهنده و مشاور هم همین‌طور چند نقش از یک dimension هستند (p. 345).

#### بررسی Diagnosis چندمقداری

یک procedure یا lab می‌تواند با چند diagnosis همراه باشد و بیمار بستری ممکن است ۲۰ diagnosis هم‌زمان داشته باشد. سه slot ثابت هم ظرفیت کم می‌آورد و هم کوئری را مجبور به جست‌وجو در همه‌ی slotها می‌کند. Primary admitting/discharge نقش روشن‌اند، اما باقی diagnosisها مجموعه‌ی باز دارند (pp. 345–346).

![Diagnosis group bridge میان claim line و diagnosis dimension با کد و دسته‌بندی توصیفی](../figures/14-03.png)

*Figure 14-3 (p. 346): هر diagnosis عضو گروه یک ردیف bridge دارد و grain claim line تغییر نمی‌کند.*

معمولاً نمی‌شود گفت هر تشخیص چه سهمی از صورت‌حساب دارد. گزارش impact کل مبلغ را به هر تشخیص مرتبط نسبت می‌دهد و می‌پذیرد که جمعش بیش از واقعیت می‌شود؛ وزن ساختگی بهتر از این نیست. اگر ابزار شما رابطه‌ی PK و FK را سخت می‌گیرد، یک dimension گروه تشخیص که هیچ توضیحی ندارد میان fact و bridge بگذارید (pp. 346–347).

گروه‌های تشخیصی که تکرار می‌شوند باید در ETL پیدا و دوباره استفاده شوند؛ برای هر مراجعه یک گروه تازه نسازید. اگر گروه تشخیص در طول بستری عوض می‌شود، تاریخ شروع و پایان روی bridge این تغییر را نگه می‌دارد (p. 347).

#### سوپرتایپ و ساب‌تایپ charge

![Subtype بستری با نقش پزشک پذیرش و معالج و گروه تشخیص پذیرش و ترخیص](../figures/14-05.png)

*Figure 14-5 (p. 348): schema مشترک claim با descriptor اختصاصی hospital stay تخصصی می‌شود.*

تشخیص زمان پذیرش برای همه‌ی درمان‌های یک بستری یکی است، ولی تشخیص نهایی تا روز ترخیص معلوم نمی‌شود. برای یک جراحی با تیم بزرگ، پزشک مسئول اصلی را مستقیم در fact بگذارید و بقیه‌ی تیم را با یک group bridge وصل کنید. مبلغ‌های مشترک در supertype می‌مانند و جزئیات خاص بستری و سرپایی در subtype خودشان (pp. 347–348).

### Electronic medical record

پرونده‌ی EMR عدد و note و تصویر با variability و volume بالا تولید می‌کند. همه‌ی آن‌ها یک نوع fact نیستند و presentation باید بر اساس sparsity و نوع مصرف انتخاب شود (pp. 348–349).

#### بررسی Measurement type برای fact sparse

![Fact نتیجه‌ی آزمون با measurement type و واحد و مقدار مشاهده‌شده](../figures/14-06.png)

*Figure 14-6 (p. 349): grain یک ردیف برای هر measurement در هر event است و نوع اندازه‌گیری معنای amount عمومی را مشخص می‌کند.*

نوع تازه‌ی measurement با ردیف dimension و بدون تغییر schema اضافه می‌شود و فقط observation موجود ردیف دارد. ده نتیجه‌ی یک test به ده ردیف تبدیل می‌شود؛ در lab بسیار sparse قابل‌قبول و در fact متراکم حجم اضافی است (pp. 349–350).

جمع یا محاسبه‌ی دو observation یک event به واکشی دو ردیف نیاز دارد و SQL داخل ردیف ساده‌تر است. واحد و additivity باید جلوی ترکیب amount ناسازگار را بگیرد؛ cube برای محاسبه‌ی بین measurement type منعطف‌تر است (p. 350).

#### بررسی Comment متن آزاد

یادداشت بالینی ابتدا در صورت امکان به ویژگی قابل‌تحلیل parse می‌شود، ولی متن کامل حفظ می‌شود. Text آزاد degenerate نیست و در fact قرار نمی‌گیرد. Comment تکرارشونده به comments dimension و comment تقریباً یکتا به transaction event dimension می‌رود؛ drill به متن پس از فیلتر بسیار انتخابی انجام می‌شود (p. 350).

#### تصویر

نام فایل مانند JPEG دسترسی ابزارهای ایجاد و مشاهده و ویرایش را آسان می‌کند، ولی file store باید با fact هماهنگ بماند. BLOB در database تصویر را در همان مرز نگهداری می‌کند، با هزینه‌ی ذخیره و دسترسی متفاوت. انتخاب باید به چرخه‌ی عمر و مصرف تصویر بستگی داشته باشد (pp. 350–351).

### بررسی Utilization موجودی facility و equipment

برای تخت بیمارستان سه نوع fact ممکن است (p. 351):

- **گرفتن snapshot:** وضعیت هر تخت در نیمه‌شب یا آغاز شیفت، با بیمار و پزشک و پرستار.
- **ثبت transaction:** هر پر شدن و خالی شدن یک ردیف است؛ برای اتاق عمل، زمان پیش و پس از جراحی، زمان بیکاری و مدت هم معنا دارد.
- **ثبت timespan:** اگر وضعیت کم عوض می‌شود، یک ردیف با تاریخ شروع و پایان کافی است و snapshot پرحجم لازم نیست.

### تغییر retroactive

یک procedure چند هفته دیر و patient profile با effective چند ماه قبل، late arriving fact و dimension می‌سازد. هرچه delay بیشتر، کلید contemporary و reconciliation دشوارتر است. در healthcare این حالت ممکن است مسیر غالب باشد و باید در طراحی ETL اصلی حساب شود؛ فصل ۱۹ تکنیک‌ها را ادامه می‌دهد (pp. 351–352).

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

1. **سطح grain در claim accumulating snapshot چیست؟**

   *Answer:* یک ردیف برای هر line روی medical claim، از ایجاد تا وضعیت فعلی، با تاریخ و مبلغ و lag انباشته روی همان ردیف (p. 343).

2. **چرا هشت تاریخ claim به یک alias date وصل نمی‌شوند؟**
   - [ ] چون هر نقش تقویم مالی جدا و جدول فیزیکی جدا می‌خواهد
   - [x] چون هر FK نقش خودش را دارد و نام ستون‌ها باید جدا باشد
   - [ ] چون فقط treatment date تاریخ واقعی claim است و بقیه مشتق‌اند

   *Answer:* هشت view روی یک date فیزیکی، semantic independence و نام قابل‌فهم در BI می‌سازند (p. 345).

3. **چرا diagnosis group bridge بهتر از سه diagnosis FK است؟**

   *Answer:* تعداد diagnosis باز است و نقش ثابت ندارد؛ slot ثابت محدود و کوئری فیلتر را بین ستون‌ها پیچیده می‌کند، اما bridge همه‌ی عضوها را در grain ثابت نگه می‌دارد (pp. 345–346).

4. **جدول measurement type چه زمانی مناسب است؟**

   *Answer:* برای measurement بسیار sparse و ناهمگن با unit در dimension؛ با متراکم‌شدن measureها، ستون ثابت به‌سبب حجم و محاسبه‌ی بین ردیفی بهتر است (pp. 349–350).

5. **یادداشت بالینی چگونه ذخیره می‌شود؟**

   *Answer:* در comments dimension برای cardinality پایین یا transaction event dimension برای متن تقریباً یکتا؛ متن آزاد داخل fact و تحت نام degenerate قرار نمی‌گیرد (p. 350).

6. **چرا late arriving data در سلامت طراحی اصلی می‌خواهد؟**

   *Answer:* رویداد و backdated profile ممکن است هفته‌ها یا ماه‌ها دیر برسد و الگوی رایج باشد؛ کلید معتبر زمان رویداد و reconciliation باید در ETL پشتیبانی شود (pp. 351–352).

7. **هر claim تا ده تشخیص می‌تواند داشته باشد و طراح ده ستون `diagnosis_1` تا `diagnosis_10` گذاشته است. تحلیلگر «همه‌ی claimهای دیابت» را می‌خواهد. مشکل و جایگزین؟**

   *Answer:* باید در ده ستون جست‌وجو کند و جایگاه هر ستون معنایی ندارد. یک group key و bridge بگذارید (pp. 345–347). هزینه بر حسب تشخیص با این bridge معمولاً بیش‌شماری دارد و باید در گزارش گفته شود (pp. 346–347).
