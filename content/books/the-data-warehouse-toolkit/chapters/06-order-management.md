---
book: the-data-warehouse-toolkit
chapter: 6
title: "Order Management"
pages: "167–199"
translated_title: "مدیریت سفارش"
lang: fa
---

# فصل ۶: مدیریت سفارش

[فصل ۵: تدارکات →](05-procurement.md) · [کتاب](../README.md) · [فصل ۷: حسابداری ←](07-accounting.md)

## خلاصه

فصل ۶ فرایندهای quote و order و shipment و invoice و payment و return را در زنجیره‌ی مدیریت سفارش قرار می‌دهد و روی fact خط سفارش و فاکتور تمرکز می‌کند. الگوهای مهم فصل، role-playing dimension، junk dimension، تخصیص fact سطح header به line، چند ارز و واحد اندازه‌گیری، P&L اتمی و audit dimension است. در پایان، accumulating snapshot کل fulfillment را از سفارش تا صدور فاکتور دنبال می‌کند و تفاوت چند تاریخ در یک fact با یک accumulating snapshot واقعی را روشن می‌سازد.

## نکته‌های کلیدی

- **یادآوری:** **Fact معمولاً normalize نمی‌شود**: تبدیل measureها به ردیف generic، تعداد ردیف و کلید را زیاد و محاسبه‌ی بین measureها را دشوار می‌کند؛ فقط فهرست بسیار بلند و sparse و بدون محاسبه‌ی متقابل استثنا دارد (pp. 169–170).
- **یادآوری:** **Role playing یک جدول physical و چند view منطقی است**: تاریخ سفارش و ارسال درخواستی FK مستقل و نام ستون متمایز دارند؛ جدول ترکیبی همه‌ی جفت تاریخ‌ها conformity را خراب می‌کند (pp. 170–172).
- **یادآوری:** **Dimensionها فقط با رابطه‌ی پایدار و همبسته ترکیب می‌شوند**: تغییر در زمان، many-to-many، حجم زیاد و استفاده‌ی مستقل در فرایندهای دیگر دلایل جداسازی‌اند (pp. 174–177).
- **یادآوری:** **Header و line نباید در یک fact مخلوط شوند**: هزینه‌ی کل سفارش ترجیحاً به line تخصیص می‌یابد یا در fact سطح header جدا می‌ماند؛ تکرار مبلغ روی همه‌ی lineها یا ذخیره در line اول خطای تحلیل است (pp. 181–187).
- **یادآوری:** **Fact فاکتور زبان profitability است**: درآمد و تخفیف و هزینه‌های extended در grain invoice line امکان برش contribution بر اساس مشتری و محصول و deal را می‌دهند، مشروط به کیفیت و توافق allocation (pp. 187–192).
- **یادآوری:** **Audit dimension کیفیت و نسخه‌ی پردازش را قابل‌کوئری می‌کند**: metadata مربوط به ساختن ردیف به‌جای پنهان ماندن در back room، کنار fact قرار می‌گیرد (pp. 192–193).
- **یادآوری:** **Update ردیف، ویژگی تعیین‌کننده‌ی accumulating snapshot است**: وجود چند تاریخ به‌تنهایی کافی نیست؛ ردیف order line با حرکت pipeline دوباره بازدید و کامل می‌شود (pp. 194–198).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش ماتریس bus مدیریت سفارش — p. 168
- بخش transactionهای سفارش — p. 168
  - بخش normalization در fact — p. 169
  - بخش نقش‌های چندگانه‌ی dimension — p. 170
  - بخش مرور دوباره‌ی dimension محصول — p. 172
  - بخش dimension مشتری — p. 174
  - بخش dimension نوع deal — p. 177
  - بخش dimension نوع degenerate برای شماره‌ی سفارش — p. 178
  - بخش dimension نوع junk — p. 179
  - بخش الگوی header و line که باید پرهیز شود — p. 181
  - بخش چند ارز — p. 182
  - بخش factهای transaction با grain متفاوت — p. 184
  - بخش الگوی دیگر header و line که باید پرهیز شود — p. 186
- بخش transactionهای فاکتور — p. 187
  - بخش عملکرد service level به‌صورت fact و dimension یا هر دو — p. 188
  - بخش factهای سود و زیان — p. 189
  - بخش dimension نوع audit — p. 192
- بخش accumulating snapshot برای pipeline تحقق سفارش — p. 194
  - بخش محاسبه‌ی lag — p. 196
  - بخش چند واحد اندازه‌گیری — p. 197
  - بخش فراتر از نگاه به گذشته — p. 198
- بخش جمع‌بندی — p. 199

## یادداشت‌ها

در این بخش، Order management مجموعه‌ای از فرایندهاست، نه یک رویداد. Quote و ordering و shipping و invoicing و payment و return ردیف‌های bus matrix را می‌سازند؛ فصل روی ordering و invoicing و نمای سراسری fulfillment متمرکز است (p. 168).

### بررسی Transactionهای سفارش

در این بخش، Grain طبیعی fact سفارش، یک ردیف برای هر order line است. Order date و requested ship date و product و customer و sales rep و deal زمینه‌اند؛ تعداد و gross و discount و net extended اندازه‌گیری‌اند. شماره‌ی سفارش و line به‌صورت degenerate باقی می‌مانند (pp. 168–169).

#### بررسی Normalization در fact

در طرح generic amount و measure type، grain به یک ردیف برای هر اندازه‌گیری در هر line تغییر می‌کند. مثال کتاب ۱۰ میلیون ردیف با شش کلید و چهار fact را به ۴۰ میلیون ردیف با هفت کلید و یک fact تبدیل می‌کند. Division یا difference بین measureهای یک ردیف ساده است، ولی بین ردیف‌های generic دشوار می‌شود (pp. 169–170).

در این بخش، Measure type فقط برای دهها یا صدها اندازه‌ی بالقوه با اشغال بسیار sparse و بدون نیاز به محاسبه‌ی بین آن‌ها قابل‌دفاع است؛ برخی داده‌های quality test و محیط cube نمونه‌ی احتمالی‌اند.

#### نقش‌های چندگانه‌ی dimension

![یک date dimension فیزیکی با دو view برای order date و requested ship date و اتصال مستقل هر view به fact سفارش](../figures/06-03.png)

*Figure 6-3 (p. 170): دو نقش منطقی، دو نام‌گذاری مستقل و یک منبع physical مشترک دارند.*

در این بخش، Join هم‌زمان دو FK به یک alias SQL، شرط مساوی بودن دو تاریخ را القا می‌کند. View یا alias جدا با پیشوند order و requested ship، constraint و label را مستقل می‌کند. ترکیب همه‌ی جفت‌های ممکن تاریخ در یک dimension بزرگ و غیرconformed می‌شود. نقش‌ها در bus matrix داخل cell یا زیرستون date مستند می‌شوند (pp. 170–172).

#### مرور دوباره‌ی dimension محصول

در این بخش، Dimension محصول می‌تواند بیش از ۱۰۰ توصیف و چند سلسله‌مراتب و ویژگی مستقل داشته باشد. برای browse روی مجموعه‌ی بزرگ، ابتدا flavor یا package محدود و سپس description نمایش داده می‌شود. کد operational به surrogate نگاشت و با برچسب خوانا همراه می‌شود؛ املا و domain و کامل بودن ویژگی کنترل و تعریف و منشأ در metadata ثبت می‌شود (pp. 172–173).

#### بررسی Dimension مشتری

در این بخش، Grain نمونه، هر ship-to location است و سلسله‌مراتب جغرافیایی، سازمانی و bill-to را کنار هم دارد. اگر چند bill-to برای ship-to استثنا باشد، grain ترکیب ship-to/bill-to ممکن است؛ اگر many-to-many رایج باشد، دو dimension جدا و اتصال از طریق fact بهتر است (pp. 174–175).

ترکیب sales rep و customer فقط با رابطه‌ی one-to-one یا many-to-one پایدار و زمان‌ثابت مناسب است. Many-to-many رایج، وابستگی به زمان یا dimension دیگر، میلیون‌ها مشتری، مشارکت مستقل rep در factهای دیگر و زبان جداگانه‌ی کسب‌وکار، جداسازی را ترجیح می‌دهند. برای assignment بدون سفارش، factless fact با effective و expiration، customer و rep ثبت می‌شود (pp. 175–177).

#### بررسی Dimension نوع deal

در این بخش، Deal ترکیب terms و allowance و incentive مؤثر بر line را توصیف می‌کند. همبستگی و راحتی browse و کاهش FK، ترکیب را توجیه می‌کند؛ استقلال و حاصل‌ضرب بزرگ، تفکیک را. محتوای تحلیلی دو انتخاب یکسان است و تصمیم بر اساس استفاده و administration گرفته می‌شود (pp. 177–178).

#### بررسی Dimension نوع degenerate برای شماره‌ی سفارش

در این بخش، Order number خط‌های سبد را برای شمارش و میانگین line گروه‌بندی می‌کند، به منبع وصل می‌شود و همراه line number می‌تواند PK باشد. اگر ویژگی مستقل order باقی بماند، dimension عادی لازم است؛ ولی بازتولید کل header operational در dimension بزرگ توصیه نمی‌شود. Degenerate برای شناسه‌ی تراکنش است، نه بهانه‌ی رها کردن کد مبهم بدون decode (p. 178).

#### بررسی Dimension نوع junk

در این بخش، Flagهای کم‌کاردینالیتی پراکنده به‌جای متن پهن در fact، dimension ریز برای هرکدام یا order header عظیم، در junk dimension با برچسب خوانا جمع می‌شوند. در گفت‌وگو با کسب‌وکار نام transaction indicator یا profile مناسب‌تر است. یک FK کوچک فیلتر همه‌ی حالت‌ها را ممکن می‌کند (pp. 179–180).

حاصل‌ضرب نظری معیار کنترل است: ده flag دومقداری حداکثر ۱٬۰۲۴ ترکیب و پنج ویژگی سه‌مقداری ۲۴۳ ترکیب دارد، ولی پنج ویژگی ۱۰۰مقداری ۱۰۰ میلیون ترکیب می‌سازد و باید جدا شود. در تعداد ترکیب زیاد فقط ترکیب واقعاً مشاهده‌شده هنگام extract ساخته می‌شود (pp. 180–181).

#### الگوی header و line که باید پرهیز شود

تبدیل header به dimension یک‌ردیف‌به‌ازای‌سفارش، dimension را با سرعت نزدیک به fact رشد می‌دهد و همه‌ی فیلترهای مشتری و rep و deal را از جدول بزرگ عبور می‌دهد. زمینه‌ی تحلیلی header باید به dimensionهای conformed مستقل منتقل و FK آن‌ها در line fact تکرار شود (pp. 181–182).

#### چند ارز

برای نیاز رایج، هر مبلغ در ارز local و corporate روی همان ردیف ذخیره می‌شود و currency dimension نوع local را مشخص می‌کند. مبلغ corporate روی همه‌ی ردیف‌ها additive است؛ مبلغ local فقط پس از محدود کردن یک ارز قابل‌جمع است. نرخ بر اساس قاعده‌ی کسب‌وکار در لحظه‌ی order یا پایان روز انتخاب می‌شود (pp. 182–183).

اگر هر مدیر هر ارزی بخواهد، fact روزانه‌ی conversion با source و destination و نرخ رفت و برگشت اضافه می‌شود. کشور و ارز یک‌به‌یک نیستند و همه‌ی جفت‌های نظری لازم نیستند. نرخ closing ممکن است بعد از load تراکنش معلوم شود و همین fact جدا آن را پشتیبانی می‌کند (pp. 183–184).

#### بررسی Factهای transaction با grain متفاوت

هزینه‌ی shipping سطح کل سفارش باید برای تحلیل محصول به line allocate شود. قاعده‌ی تخصیص بهتر است از finance یا activity-based costing بیاید، نه پروژه‌ی DW/BI. در نبود توافق، fact جدا در grain header نگه داشته می‌شود و محدودیت عدم برش محصول پذیرفته می‌شود (pp. 184–185).

تکرار header amount روی همه‌ی lineها جمع را چندبرابر، ذخیره در line اول یا آخر با فیلتر محصول مبلغ را ناپدید و product key ویژه مدل را مبهم می‌کند. اگر finance بر مبنای مبلغ و logistics بر مبنای وزن تخصیص بدهند، دو measure با نام صریح ممکن است ولی توافق واحد بهتر است (pp. 185–186).

#### الگوی دیگر header و line که باید پرهیز شود

حتی اگر header به‌جای dimension، fact جدا شود، نباید line فقط با order number به آن وصل و از FKهای header محروم بماند؛ هر برش line بر اساس مشتری یا deal آنگاه join fact بزرگ به fact بزرگتر می‌خواهد. Line باید زمینه‌ی header را به ارث ببرد (pp. 186–187).

### بررسی Transactionهای فاکتور

در این بخش، Invoice line در لحظه‌ی shipment، مشتری و محصول و deal و درآمد و هزینه و service را کنار هم دارد؛ کتاب آن را نقطه‌ی شروع قدرتمند DW/BI می‌داند. تاریخ invoice و requested و actual ship نقش‌دارند و warehouse و shipper و service level به زمینه‌ی قبلی اضافه می‌شوند (pp. 187–188).

![Fact خط فاکتور ارسال با سه نقش تاریخ و dimensionهای مشتری و محصول و فروشنده و deal و انبار و shipper و service level](../figures/06-14.png)

*Figure 6-14 (p. 188): مؤلفه‌های درآمد و هزینه و contribution و شمارنده‌ی on-time و lag در grain invoice line قرار دارند.*

#### عملکرد service level به‌صورت fact و dimension یا هر دو

شمارنده‌ی صفر و یک on-time و lag مثبت یا منفی اندازه‌ی کمی‌اند. برچسب On-time و Early و Late و Too early یا Too late توصیف کیفی است و می‌تواند dimension مستقل یا بخشی از junk باشد. اگر service مهم باشد، هر دو نما هم‌زمان مفیدند (pp. 188–189).

#### بررسی Factهای سود و زیان

در این بخش، P&L خط فاکتور از gross list amount آغاز، allowance و discount را کم، net را به دست می‌آورد و هزینه‌های fixed و variable manufacturing و storage و distribution را تا contribution کاهش می‌دهد. Contribution سود نهایی کل شرکت نیست، چون هزینه‌های general و administrative و تعدیل‌های دیگر باقی‌اند (pp. 189–191).

همه‌ی مبالغ extended و additive‌اند؛ میانگین قیمت پس از جمع مبلغ و تعداد محاسبه می‌شود. Allowance و discount سطح invoice نیز برای حفظ product analysis باید allocate شوند. میانگین‌های چندباره‌ی هزینه می‌توانند P&L جزئی را بی‌معنا کنند و DW/BI این ضعف منبع را آشکار می‌کند (pp. 189–191).

تحلیل profitability برای مشتری و محصول و deal یکسان است، ولی ده هزینه ممکن است ده extract و تخصیص مستقل بخواهد. ابتدا امکان‌پذیری منبع سنجیده شود و مدل consolidated معمولاً پس از انتشار جداگانه‌ی revenue و cost ساخته شود (pp. 191–192).

#### بررسی Dimension نوع audit

![Fact فاکتور با audit dimension شامل quality و out-of-bounds و amount adjusted و نسخه‌ی allocation و ارز](../figures/06-16.png)

*Figure 6-16 (p. 193): متادیتای ساختن ردیف مثل هر dimension دیگر قابل‌فیلتر و گروه‌بندی است.*

در این بخش، Audit key به fact اضافه می‌شود تا اعتماد، anomaly، نسخه‌ی قاعده‌ی allocation و نرخ ارز در گزارش معمولی دیده شود. شروع کوچک توصیه می‌شود؛ برخی ویژگی‌ها از error event table و برخی از status محیط ETL می‌آیند. افزودن out-of-bounds به گزارش، مبلغ normal و abnormal را در همان برش تفکیک می‌کند (pp. 192–193).

### بررسی Accumulating snapshot برای pipeline تحقق سفارش

![پیکان‌های متوالی سفارش و backlog و آزادسازی تولید و موجودی کالای تمام‌شده و ارسال و فاکتور](../figures/06-18.png)

*Figure 6-18 (p. 194): هر مرحله transaction خودش را دارد و نمای accumulating سرعت عبور یک سفارش از کل pipeline را نشان می‌دهد.*

در این بخش، Grain نمونه یک ردیف برای order line است و تاریخ order و backlog و release و finished goods و ship و arrival و invoice با نقش‌های date ثبت می‌شود. مقادیر نامعلوم ابتدا به ردیف Unknown یا To Be Determined وصل‌اند. ردیف با هر milestone به‌روز می‌شود و quantity و مبلغ و lag مراحل را کامل می‌کند (pp. 194–196).

چند تاریخ در fact transaction به‌تنهایی accumulating نمی‌سازد؛ update عمدی ردیف موجود تفاوت اصلی است. این الگو برای serial یا lot و فرایند کوتاه با پایان مشخص مناسب است. در pipeline فعال، FK نوع type 2 به نسخه‌ی جاری به‌روز می‌شود و پس از تکمیل ردیف معمولاً برای تغییرهای بعدی dimension دست‌نخورده می‌ماند (p. 196).

#### محاسبه‌ی lag

اختلاف دو تاریخ را می‌توان در view محاسبه و روی dimensionها میانگین گرفت. اگر روز کاری و تعطیلی یا دقت ساعت و دقیقه لازم باشد، ETL محاسبه‌ی هوشمندتر از timestamp انجام می‌دهد. Lag ذخیره‌شده تحلیل bottleneck را از correlate کردن ردیف‌های transaction جدا نجات می‌دهد (pp. 196–197).

#### چند واحد اندازه‌گیری

در این بخش، Pallet و shipping case و retail case و scan unit و consumer unit برای گروه‌های مختلف لازم‌اند. ضریب mutable در product dimension و محاسبه به عهده‌ی کاربر خطرناک است. کتاب برای ۱۰ quantity و پنج واحد به‌جای ۵۰ ستون physical، ۱۰ quantity پایه و چهار factor پیشنهاد می‌کند و view هر ۵۰ مقدار یا زیرمجموعه‌ی لازم را با نام متمایز می‌سازد (pp. 197–198).

#### فراتر از نگاه به گذشته

در این بخش، Prospecting و quote شاخص leading برای order آینده‌اند. این فرایندها ردیف تازه‌ی bus matrix با dimension مشترک می‌شوند و لازم نیست در fact تاریخی سفارش تزریق شوند (p. 198).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Measureهای ستونی | محاسبه‌ی درون‌ردیفی و حجم کمتر | برای measure بسیار زیاد و sparse مناسب نیست (pp. 169–170) |
| Dimension ترکیبی | Browse رابطه و FK کمتر | رابطه باید پایدار و همبسته باشد؛ تغییر و many-to-many جداسازی می‌خواهد (pp. 175–177) |
| Allocation به line | Profitability قابل‌برش با همه‌ی dimensionها | توافق سیاسی و ETL هزینه؛ بدون آن fact header جدا (pp. 184–186) |
| ارز و واحد روی ردیف | کوئری ساده و محاسبه‌ی یکسان | ستون و view بیشتر و قاعده‌ی نرخ مشخص (pp. 182–184، 197–198) |
| P&L اتمی | Contribution مشتری و محصول و deal | داده‌ی cost ممکن است ناقص یا میانگین‌محور باشد (pp. 189–192) |
| Accumulating snapshot | Lag و bottleneck و وضعیت جاری pipeline | Update مکرر و مدیریت نسخه‌ی dimension فعال (pp. 194–197) |

## فراتر از کتاب

- از نظر vault دو الگوی ممنوع header/line یک اصل مشترک دارند: رابطه‌ی operational را نباید عیناً به presentation کپی کرد. مدل تحلیلی زمینه‌ی header را در grain line تکرار می‌کند تا مصرف‌کننده مجبور به بازسازی parent/child نباشد.
- درباره‌ی Audit dimension مرز کیفیت و محاسبه را از لاگ فنی به زبان BI می‌آورد؛ عدد و نسخه‌ی قاعده‌ای که عدد را ساخته، دو بخش یک پاسخ قابل‌اعتمادند.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۴](04-inventory.md) رفتار سه نوع fact، [فصل ۵](05-procurement.md) SCD و mini-dimension، [فصل ۷](07-accounting.md) actual و budget، [فصل ۱۲](12-transportation.md) grain segment و trip و [فصل ۱۹](19-etl-subsystems-and-techniques.md) error event و lineage را ادامه می‌دهند.

> **In practice:** در reference stack، order line و invoice line جدول Gold مستقل با product و customer و date مشترک دارند. هزینه‌ی سطح header فقط با قاعده‌ی مستند allocate می‌شود؛ در غیر این صورت جدول جدا می‌ماند. KPI on-time از شمارنده‌ی additive و lag ساخته می‌شود و conversion ارز یا واحد در view کنترل‌شده، نه فرمول پراکنده در BI انجام می‌شود.
>
> **Your turn:** هزینه‌ی کرایه‌ی کل سفارش روی همه‌ی lineها تکرار شده و گزارش سود محصول آن را جمع می‌کند. چرا خطا رخ می‌دهد و دو طراحی سالم چیست؟
>
> *Answer:* مبلغ header در grain line صادق نیست و جمع، آن را چندبار می‌شمارد. کرایه یا با قاعده‌ی توافق‌شده به lineها allocate می‌شود، یا در fact سطح سفارش جدا می‌ماند و با line مخلوط نمی‌شود (pp. 184–186).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. پرسش: **Role-playing date dimension چگونه پیاده می‌شود؟**
   - [ ] یک جدول برای هر جفت تاریخ ممکن
   - [x] یک جدول physical و view یا alias مجزا با نام ستون متمایز
   - [ ] فقط یک FK برای همه‌ی تاریخ‌ها

   *Answer:* هر نقش FK و view مستقل دارد، ولی date physical مشترک و conformed باقی می‌ماند (pp. 170–172).

2. **چه زمانی junk dimension نامناسب می‌شود؟**

   *Answer:* وقتی ویژگی‌های مستقل کاردینالیتی بالا حاصل‌ضرب بسیار بزرگ می‌سازند؛ باید تفکیک شوند یا فقط ترکیب‌های واقعی ساخته شوند (pp. 180–181).

3. **چرا fact سطح header روی line اول ذخیره نمی‌شود؟**

   *Answer:* فیلتر محصول می‌تواند line اول را حذف کند و کل هزینه‌ی سفارش از گزارش ناپدید شود. Allocation یا fact header جدا رفتار قابل‌پیش‌بینی دارد (pp. 185–186).

4. **چرا مبلغ local currency بدون constraint قابل‌جمع نیست؟**

   *Answer:* جمع ین و پوند و واحدهای دیگر معنا ندارد؛ مبلغ در corporate currency روی ردیف ذخیره می‌شود تا تجمیع سراسری ممکن شود (pp. 182–183).

5. پرسش: **Contribution در P&L خط فاکتور چیست؟**

   *Answer:* Net invoice پس از allowance و discount، منهای هزینه‌های manufacturing و storage و distribution است؛ هزینه‌های general و administrative را شامل نمی‌شود و سود نهایی شرکت نیست (pp. 189–191).

6. **وجود نه تاریخ در fact چه چیزی را ثابت نمی‌کند؟**

   *Answer:* به‌تنهایی ثابت نمی‌کند fact accumulating snapshot است؛ معیار اصلی بازدید و update ردیف موجود با پیشرفت pipeline است (pp. 194–196).
