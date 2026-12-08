---
book: the-data-warehouse-toolkit
chapter: 15
title: "Electronic Commerce"
pages: "353–373"
translated_title: "تجارت الکترونیک"
lang: fa
---

# فصل ۱۵: تجارت الکترونیک

[فصل ۱۴: سلامت →](14-healthcare.md) · [کتاب](../README.md) · [فصل ۱۶: بیمه ←](16-insurance.md)

## خلاصه

فصل ۱۵ clickstream را از log خام و stateless به مدل قابل‌اتصال به فروش و مشتری تبدیل می‌کند. Page و event و session و referral چهار dimension ویژه‌اند؛ fact کامل session حجم را کنترل و fact page event جزئیات رفتار را حفظ می‌کند. Step dimension موقعیت در خرید و رهاسازی را روشن می‌کند و aggregate برای کوئری مکرر ساخته می‌شود. Profitability بر پایه‌ی line فروش و تخصیص cost است، نه صرفاً ترافیک وب.

## نکته‌های کلیدی

- **یادآوری:** **Session و visitor در log تضمین‌شده نیستند**: HTTP stateless است، ساعت serverها ناسازگار و cookie دستگاه را می‌شناسد، نه قطعاً فرد را (pp. 353–357).
- **یادآوری:** **Page نوع صفحه است، نه هر نمونه‌ی dynamic**: صفحه‌های پویا بر اساس function و template گروه می‌شوند تا dimension نجومی نشود (pp. 358–359).
- **یادآوری:** **Session context پس از پردازش کل مسیر ساخته می‌شود**: local context از page و session outcome از trajectory کل visit به دست می‌آید (pp. 359–360).
- **دو grain مکمل لازم است**: completed session برای دید مدیریتی و page event برای رفتار اتمی؛ aggregate جای جزئیات را نمی‌گیرد (pp. 361–366).
- **زمان universal و local هر دو ثبت می‌شود**: timestamp دقیق محاسبه‌ی فاصله را ساده و نقش UTC هم‌گام‌سازی serverها را ممکن می‌کند (pp. 361–364).
- **یادآوری:** **Session ID با session dimension فرق دارد**: شماره‌ی degenerate ردیف‌های یک session را گروه می‌کند؛ dimension کلاس و outcome sessionها را توصیف می‌کند (p. 365).
- **یادآوری:** **Profitability از sales line توسعه می‌یابد**: cost تا grain line تخصیص می‌یابد و P&L در channel و product و customer و promotion قابل‌تحلیل است (pp. 370–372).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش داده‌ی منبع clickstream — p. 353
  - بخش چالش‌های clickstream — p. 354
- بخش مدل‌های ابعادی clickstream — p. 357
  - بخش page dimension — p. 358
  - بخش event dimension — p. 359
  - بخش session dimension — p. 359
  - بخش referral dimension — p. 360
  - بخش fact کامل session — p. 361
  - بخش fact رویداد page — p. 363
  - بخش step dimension — p. 366
  - بخش fact aggregate clickstream — p. 366
  - بخش Google Analytics — p. 367
- بخش یکپارچه‌سازی clickstream در ماتریس bus فروشنده‌ی وب — p. 368
- بخش profitability بین کانال‌ها شامل وب — p. 370
- بخش جمع‌بندی — p. 373

## یادداشت‌ها

در این بخش، Clickstream مجموعه‌ی در حال تحول log و partner referral و search specification است، نه یک extract ثابت. Serverهای توزیع‌شده صدها رویداد در ثانیه ثبت می‌کنند و ساعتشان به صدم ثانیه هم‌گام نیست. Page retrieval خام stateless و anonymous است و session بدون context قابل‌اتکا نیست (pp. 353–354).

### داده‌ی منبع clickstream

در این بخش، Referrer برای سنجش marketing و audit هزینه‌ی clickthrough حیاتی است. Bookmark و search و paid/free link مسیرهای ورود متفاوت‌اند و search specification باید استخراج و پاک‌سازی شود (pp. 354–355).

#### چالش‌های clickstream

در این بخش، Session ID باید مانند receipt number به همه‌ی actionهای visit وصل شود و operational application آن را می‌سازد، نه HTTP. روش IP و مجاورت زمانی با reuse و firewall و تغییر IP خراب می‌شود. Session cookie موقت برگشت بعدی را نمی‌شناسد؛ SSL هزینه و certificate دارد؛ hidden field به کنترل کامل صفحه و vendor نیاز دارد (pp. 355–356).

در این بخش، Persistent cookie در میان روش‌های کتاب قابل‌اتکاترین است، ولی رد یا پاک‌شدن آن ممکن است. هیچ روش بدون خطا نیست و postprocessor باید بداند چه زمانی نتیجه قابل‌اعتماد نیست (pp. 355–356).

در این بخش، Cookie کامپیوتر را می‌شناسد، نه عضو خانواده یا کارمند واقعی پشت آن؛ یک فرد نیز در خانه و محل کار و موبایل cookie متفاوت دارد. Login می‌تواند هویت اعلام‌شده بدهد، ولی ناشناس‌ماندن و صحت اطلاعات هنوز محدودیت‌اند (pp. 356–357).

### مدل‌های ابعادی clickstream

چهار dimension تازه در کنار date و time و product و customer و promotion و channel قرار می‌گیرند. همین dimension مشترک، clickstream را به bus متصل می‌کند و چهار dimension ویژه زمینه‌ی رفتار وب را اضافه می‌کنند (pp. 357–358).

#### Page dimension

در این بخش، Page grain نوع قابل‌تمایز صفحه است. Static page ردیف خودش را دارد و dynamic page بر اساس function و template گروه می‌شود؛ ردیف برای هر نمونه‌ی لحظه‌ای میلیون‌ها descriptor تکراری و غیرقابل‌استفاده می‌سازد. Source و function و template و item type و graphics و filename نمونه attribute‌اند (p. 358).

تغییر static page بسته به اهمیت تاریخ می‌تواند type 1 یا تکنیک SCD دیگر باشد. Developer و governance و DW architect باید code توصیفی را هنگام ساخت صفحه در log قرار دهند. Tracking هر link و graphical element grain بسیار ریزتر و dimension اضافه می‌خواهد و می‌تواند حجم روزانه‌ی بسیار بزرگ بسازد (pp. 358–359).

#### Event dimension

در این بخش، Event توضیح می‌دهد روی page چه رخ داد: Open Page و Refresh Page و Click Link و Enter Data. Event type و content وضعیت Unknown و Inapplicable را نیز پوشش می‌دهد (p. 359).

#### Session dimension

در این بخش، Local context مانند Requesting Product Information از page فعلی و session context مانند Ordering a Product از کل مسیر در extract ساخته می‌شود. Action sequence و success status و customer status گروه‌بندی رفتار را ممکن می‌کنند. Status کوتاه‌عمر نباید customer dimension را تغییر دهد؛ با تعداد زیاد، mini-dimension مستقل انتخاب می‌شود (pp. 359–360).

#### Referral dimension

در این بخش، Referral نحوه‌ی رسیدن به page جاری را با type و URL و site و domain و search type و specification پاک‌شده و target توضیح می‌دهد. Search string خام و پیچیده ممکن است برای query مفید نباشد و simplified specification جای آن را می‌گیرد (p. 360).

#### بررسی Fact کامل session

![Fact session کامل با زمان جهانی و محلی و صفحه‌ی ورود و مرجع و مدت و تعداد صفحه و سفارش](../figures/15-05.png)

*Figure 15-5 (p. 361): grain یک ردیف برای هر completed customer session است و entry page تنها نقش page در این سطح است.*

کتاب برای کنترل حجم عمداً از page event به session می‌آید: مثال ۱۰۰ میلیون page fetch با میانگین پنج صفحه به ۲۰ میلیون session تبدیل می‌شود. Session seconds و pages visited و orders و units و dollars در fact قرار می‌گیرند (p. 361).

در این بخش، Universal date/time آغاز session برای هم‌گام‌سازی بین server و process و local برای wall clock مشتری است. Timestamp کامل برای فاصله‌ی دقیق حتی بین روزها مناسب‌تر از time-of-day بسیار ریز است. Dwell time پایان session را قابل‌استنباط می‌کند (p. 362).

در این بخش، Entry page همراه referrer مسیر ورود را نشان می‌دهد و exit page می‌تواند نقش دیگری باشد. Promotion خاص product در grain session چندمقداری است و به page event می‌رود؛ market condition فراگیر می‌تواند در session بماند. خروج بدون click دیده نمی‌شود و extract باید برای last step زمان اسمی کوچک بگذارد تا session seconds اغراق نشود (pp. 362–363).

#### بررسی Fact رویداد page

![Fact page event با page و event و session و سه نقش step و محصول و مرجع و promotion](../figures/15-06.png)

*Figure 15-6 (p. 364): grain هر page event در session است و micro event تصویرهای JPG/GIF در طرح پایه کنار گذاشته می‌شود.*

این fact پاسخ صفحه‌ی منفرد را ممکن می‌کند و نباید صرفاً به‌خاطر حجم به grain درشت‌تر تبدیل شود. Page و event و promotion و product و referral و step به context اتمی اضافه می‌شوند؛ زمان local و universal به لحظه‌ی page event اشاره دارد (pp. 363–365).

در این بخش، Session ID degenerate ردیف‌های یک visit را گروه و parent key بین دو fact می‌شود. Session dimension در سطح کلاس و outcome است، نه توصیف یک‌به‌یک هر ID. Page seconds و session seconds نام متمایز دارند و انتظار می‌رود page seconds یک session به session seconds جمع شود؛ conformed fact نام دقیق و معنای سازگار می‌خواهد (p. 365).

در این بخش، Order quantity و dollars روی page event سفارش مقدار و روی دیگر رویدادها صفر یا null دارد تا revenue مستقیم به behavior وصل شود. این تکرار کنترل‌شده از drill بین جدول بزرگ رفتار و order entry جلوگیری می‌کند (pp. 365–366).

#### Step dimension

سه نقش overall session و purchase subsession و abandonment subsession موقعیت صفحه را روشن می‌کنند. Purchase step ۱ صفحه‌ی آغاز خرید موفق و abandonment steps remaining صفر صفحه‌ی آخر پیش از رهاسازی را انتخاب می‌کند. الگو برای هر sequential process قابل‌استفاده است (p. 366).

#### Fact aggregate clickstream

![Aggregate ماهانه‌ی session با demographic و صفحه‌ی ورود و outcome و اندازه‌های جمع‌شده](../figures/15-07.png)

*Figure 15-7 (p. 367): aggregate از session fact با group بر month و demographic و entry page و session outcome ساخته می‌شود.*

مثال کتاب aggregate را کمتر از ۱٪ اندازه‌ی session fact و کوئری هدف را دست‌کم ۱۰۰ برابر سریع‌تر برآورد می‌کند. Month و demographic shrunken conformed dimension از date و customer‌اند. Aggregate کوئری مکرر را تسریع می‌کند، ولی page-level behavior فقط در fact اتمی باقی می‌ماند (pp. 366–367).

#### Google Analytics

در این بخش، Google Analytics در روایت کتاب external data warehouse است که با tracking code روی page داده جمع و dashboard و report استاندارد و custom می‌دهد. PII در شرایط سرویس مجاز نیست و AdWords برای campaign و conversion متصل می‌شود. داده‌ی خروجی می‌تواند منبع schema محلی شود، ولی جای طراحی اتصال به فرایندهای سازمان را نمی‌گیرد (pp. 367–368).

### یکپارچه‌سازی clickstream در ماتریس bus فروشنده‌ی وب

در این بخش، Matrix فرایند subject area را نشان می‌دهد و هر ردیف معمولاً مجموعه‌ای از fact یا cube دارد. Clickstream با order و shipment و billing و return و support، date/time و product و customer و media و causal و service policy مشترک دارد. Drill across روی این dimensionها رفتار وب را به اثر بعدی در service و sales وصل می‌کند (pp. 368–369).

چهار dimension clickstream مانع integration نیستند؛ برچسب page و session و referral می‌تواند روی فرایندهای دیگر constraint شود. هر ستون matrix فهرست دعوت governance برای conform کردن dimension است (pp. 368–370).

### بررسی Profitability بین کانال‌ها شامل وب

در این بخش، Profitability بهتر است توسعه‌ی sales transaction باشد تا cost بین store و telesales و web مقایسه شود. تخصیص cost به session بدون product و sale فوری بحث‌برانگیزتر است. Grain هر line item فروخته‌شده روی ticket در لحظه‌ی فروش است و date و customer و channel و product و promotion و ticket number حفظ می‌شوند (p. 370).

![Fact سودآوری با زمان و مشتری و کانال و محصول و زنجیره‌ی درآمد و هزینه و سود](../figures/15-09.png)

*Figure 15-9 (p. 371): از gross revenue و کسر allowance و promotion و markdown به net revenue و سپس gross و net profit می‌رسد.*

در این بخش، Net revenue و gross profit و net profit محاسبه‌شده‌اند. اگر همه‌ی دسترسی از view باشد می‌توانند محاسبه شوند؛ با دسترسی مستقیم physical table، ذخیره‌ی ستون از محاسبه‌ی ناسازگار جلوگیری می‌کند (p. 371).

در این بخش، Cost ممکن است national average سالانه، regional quarterly یا واقعاً activity-based باشد. Website infrastructure با page count یا visit یا purchase به product تخصیص می‌یابد و نتیجه pro forma است، نه cost مستقیم قطعی. DW team بهترین داده‌ی موجود را منتشر و با بهبود source، قاعده را به‌روز و تغییر را اطلاع می‌دهد؛ پیاده‌سازی ABC کل سازمان مسئولیت تیم DW نیست (pp. 371–372).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Persistent cookie | اتصال sessionهای برگشتی بهتر | حذف/رد cookie و هویت دستگاه نه فرد (pp. 355–357) |
| Page function grouping | Dimension قابل‌مدیریت برای dynamic page | نیاز به code توصیفی در log (pp. 358–359) |
| Session fact | حجم کنترل‌شده و revenue و outcome | جزئیات تک‌تک page حذف می‌شود (pp. 361–363) |
| Page event fact | رفتار اتمی و step و product | حجم نجومی و measure غالباً null (pp. 363–366) |
| Aggregate session | تسریع کوئری مکرر | فقط برش‌های حفظ‌شده و conformed rollup (pp. 366–367) |
| Universal/local timestamp | هم‌گام‌سازی و زمینه‌ی مشتری | ETL timezone و چند نقش (pp. 361–364) |
| P&L روی sales line | مقایسه‌ی سود کانال و علت آن | Allocation و کیفیت ناهمگون cost (pp. 370–372) |

## فراتر از کتاب

- از نظر vault یک visit سه موجودیت مرتبط ولی متفاوت دارد: session ID برای اتصال رخدادها، session dimension برای دسته‌بندی کیفیت و outcome، و step dimension برای جای رویداد در مسیر. ادغام این سه در یک جدول بزرگ، نقش هر کدام را مبهم می‌کند.
- ناشناس بودن clickstream نباید با کلید مصنوعی قطعی پنهان شود. Unknown و کیفیت استنباط session بخشی از داده‌اند و نتیجه‌ی behavioral attribution باید با همین عدم‌قطعیت خوانده شود.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۶](06-order-management.md) P&L و allocation، [فصل ۸](08-customer-relationship-management.md) cohort و step و timespan، [فصل ۱۲](12-transportation.md) local/universal time و [فصل ۲۱](21-big-data-analytics.md) داده‌ی رفتاری حجیم را تکمیل می‌کنند.

> **In practice:** در reference stack، session و page event جداول Gold جدا با session ID و date و customer و product مشترک دارند. زمان UTC و local در ETL ساخته می‌شود و page function و referral پاک‌سازی در Silver انجام می‌گیرد. Aggregate ماهانه برای dashboard مکرر و P&L روی sales line ساخته می‌شود؛ session بی‌هویت با Unknown منتشر می‌شود و هویت قطعی القا نمی‌شود.
>
> **Your turn:** تحلیل‌گر session dimension را با یک ردیف برای هر session ID ساخته و اکنون dimension تقریباً هم‌اندازه‌ی page event fact شده است. تفکیک درست چیست؟
>
> *Answer:* Session ID به‌عنوان degenerate dimension در fact برای grouping می‌ماند؛ session dimension کلاس و context و outcome گروه‌های تکرارشونده‌ی session را توصیف می‌کند و در سطح هر ID منفرد نیست (p. 365).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **چرا persistent cookie هویت قطعی visitor را ثابت نمی‌کند؟**

   *Answer:* Cookie دستگاه را می‌شناسد؛ چند نفر می‌توانند یک دستگاه و یک نفر چند دستگاه داشته باشد و cookie ممکن است رد یا پاک شود (pp. 356–357).

2. پرسش: **Grain page dimension برای dynamic page چیست؟**
   - [ ] یک ردیف برای هر HTML تولیدشده در هر لحظه
   - [x] یک ردیف برای نوع قابل‌تمایز صفحه بر اساس function و template
   - [ ] یک ردیف برای هر visitor

   *Answer:* نمونه‌ی پویا بر اساس کارکرد گروه می‌شود تا ردیف‌های نجومی و کم‌تفاوت ساخته نشود (p. 358).

3. **تفاوت local context و session context چیست؟**

   *Answer:* Local context از صفحه‌ی فعلی قابل‌استنباط است، اما session context و outcome معمولاً فقط با پردازش کل trajectory در extract مشخص می‌شود (pp. 359–360).

4. **چرا هم session fact و هم page event fact لازم‌اند؟**

   *Answer:* اولی حجم و دید کامل visit و revenue را کنترل می‌کند و دومی رفتار صفحه‌ی منفرد و step و product را حفظ می‌کند؛ هیچ‌کدام همه‌ی پرسش‌های دیگری را ندارد (pp. 361–366).

5. پرسش: **Page seconds و session seconds چه رابطه و چرا نام متفاوت دارند؟**

   *Answer:* جمع page seconds یک visit باید session seconds را بسازد، ولی grain و معنای مستقیمشان متفاوت است؛ نام دقیق از جمع یا مقایسه‌ی نادرست seconds عمومی جلوگیری می‌کند (p. 365).

6. **چرا profitability بر پایه‌ی sales line ساخته می‌شود؟**

   *Answer:* همه‌ی channelها را در یک grain مشترک پوشش می‌دهد و تخصیص cost به فروش واقعی از تخصیص به session بدون product یا فروش قابل‌دفاع‌تر است (p. 370).
