---
book: the-data-warehouse-toolkit
chapter: 21
title: "Big Data Analytics"
pages: "527–542"
translated_title: "تحلیل Big Data"
lang: fa
---

# فصل ۲۱: تحلیل Big Data

[فصل ۲۰: فرایند و کارهای طراحی و توسعه‌ی ETL →](20-etl-system-design-and-development-process-and-tasks.md) · [کتاب](../README.md)

## خلاصه

فصل ۲۱ Big Data را نه صرفاً داده‌ی حجیم، بلکه گسترش نوع و ساختار و سرعت و نگرش به دارایی داده معرفی می‌کند. دو معماری زمان نگارش، extended RDBMS و MapReduce/Hadoop، برای پردازش inner loop و full scan و ساختار پیچیده مقایسه می‌شوند. توصیه‌های مدیریت و معماری و مدل‌سازی و governance، پیوند تازه و قدیم‌اند: observation اتمی dimensionalize می‌شود، durable surrogate key و conformed dimension منابع ناهمگون را یکپارچه می‌کنند، data highway پنج cache با latency و quality متفاوت دارد و privacy بخشی از کل ecosystem است، نه add-on آخر پروژه.

## نکته‌های کلیدی

- **حجم مهم‌ترین ویژگی Big Data نیست**: structured و semistructured و unstructured و raw، همراه روش جمع‌آوری و تحلیل و monetization، تغییر پارادایم می‌سازند (p. 527).
- **دو معماری مکمل‌اند**: extended RDBMS با UDF در inner loop و MapReduce/Hadoop برای scan بزرگ و ساختار پیچیده؛ مقایسه‌ی کتاب مربوط به زمان نگارش است (pp. 529–531).
- **محیط حول analytics ساخته می‌شود**: prototype متنوع در sandbox مجاز است، اما productionize و reprogram و rehost باید از ابتدا پیش‌بینی شود (pp. 531–533).
- **یادآوری:** **Data highway جهت‌دار و دوطرفه است**: cacheها از immediate تا تاریخ بلند quality بیشتری می‌گیرند و dimension و summary از warehouse به cacheهای زودتر backflow می‌کنند (pp. 533–536).
- **یادآوری:** **Dimensional thinking منسوخ نمی‌شود**: entity و observation اتمی و conformed attribute و durable key و SCD، structured و unstructured را قابل‌اتصال می‌کنند (pp. 538–540).
- **یادآوری:** **Governance مستقل برای Big Data وجود ندارد**: حاکمیت کل ecosystem با privacy و security و quality و metadata و MDM و glossary توسعه می‌یابد (pp. 541–542).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش نمای کلی Big Data — p. 527
  - بخش معماری extended RDBMS — p. 529
  - بخش معماری MapReduce/Hadoop — p. 530
  - بخش مقایسه‌ی معماری‌های Big Data — p. 530
- بخش بهترین روش‌های توصیه‌شده برای Big Data — p. 531
  - بخش روش‌های مدیریتی — p. 531
    - بخش ساخت محیط حول analytics — p. 531
    - بخش به‌تأخیرانداختن ساخت legacy — p. 532
    - بخش ساخت از نتیجه‌ی sandbox — p. 532
    - بخش آغاز با application ساده — p. 533
  - بخش روش‌های معماری — p. 533
    - بخش برنامه‌ریزی data highway — p. 533
    - بخش ساخت fact extractor — p. 534
    - بخش ساخت ecosystem جامع — p. 534
    - بخش برنامه‌ریزی برای data quality — p. 535
    - بخش افزودن ارزش در زودترین فرصت — p. 535
    - بخش backflow به cacheهای قبلی — p. 535
    - بخش پیاده‌سازی streaming data — p. 536
    - بخش پیشگیری از boundary crash — p. 536
    - بخش انتقال prototype به private cloud — p. 536
    - بخش جست‌وجوی بهبود performance — p. 537
    - بخش پایش compute resource — p. 537
    - بخش بهره‌گیری از in-database analytics — p. 537
  - بخش روش‌های data modeling — p. 538
    - بخش dimensional thinking — p. 538
    - بخش یکپارچه‌سازی با conformed dimension — p. 538
    - بخش durable surrogate key — p. 539
    - بخش انتظار یکپارچه‌سازی structured و unstructured — p. 539
    - بخش استفاده از SCD — p. 539
    - بخش اعلام structure در زمان analysis — p. 540
    - بخش load با name-value pair — p. 540
    - بخش prototype سریع با data virtualization — p. 540
  - بخش روش‌های data governance — p. 541
    - بخش governance جدا برای Big Data وجود ندارد — p. 541
    - بخش dimensionalize پیش از governance — p. 541
    - بخش privacy به‌عنوان مهم‌ترین منظر governance — p. 541
    - بخش انتخاب Big Data به‌جای governance ممنوع — p. 542
- بخش جمع‌بندی — p. 542

## یادداشت‌ها

این فصل برای use caseهای متنوع schema ابعادی جدا نمی‌دهد؛ تمرکز آن architecture و best practice است. نکته‌ی پایدار کتاب، بسط مأموریت DW/BI است: نوع تازه‌ی داده، قواعد فهم business process و integration و governance را حذف نمی‌کند، بلکه اجرای آن‌ها را در ecosystem بزرگ‌تر می‌خواهد (pp. 527–528).

### نمای کلی Big Data

در این بخش، Big Data شامل structured و semistructured و unstructured و raw در formatهای مختلف است و بخش زیادی از آن با SQL آشنا تحلیل نمی‌شود. تغییر اصلی، نگاه به data asset و محل جمع‌آوری و روش analysis و monetization insight است. Search ranking و ad tracking و social CRM و genomics و sensor و image comparison و fraud و churn و name-value pair analysis نمونه‌های کتاب‌اند؛ این فهرست نشان می‌دهد «بزرگ» فقط row count نیست (pp. 527–528).

کتاب برای candidate system فهرست ۱۹تایی توانایی می‌دهد که مجموعه‌ی آن، سختی مسئله را نشان می‌دهد: scale پتابایتی و هزاران processor، نگهداری format اصلی، query سریع، UDF پیچیده و کتابخانه‌ی reusable، data type تصویر و waveform و hierarchy و name-value pair، load و integration با GB/sec، structure پس از load، streaming analysis، join بسیار بزرگ، workflow چندصد node، failover و mixed workload هم‌زمان. این‌ها الزام یک محصول واحد برای همه نیست، بلکه فضای طراحی معماری‌اند (pp. 528–529).

#### معماری extended RDBMS

در این مسیر RDBMS typeهای relational کلاسیک را به vector و matrix و hyperstructure و متن و image و video و data bag گسترش می‌دهد. صرفاً نگه‌داشتن داده به‌صورت blob برای تفسیر بعدی کافی نیست؛ UDF ساخته‌شده توسط analyst باید نوع تازه را درون inner loop پردازش کند (pp. 529–530).

![معماری relational توسعه‌یافته با نوع‌های داده‌ی Big Data و UDF درون DBMS](../figures/21-01.png)

*Figure 21-1 (p. 529): sourceهای unstructured و complex وارد همان back room و front room آشنا می‌شوند و UDF تخصصی درون DBMS پردازش می‌کند.*

یک use case مهم دو pass است: نخست RDBMS به‌عنوان fact extractor روی داده‌ی اصلی کار می‌کند و سپس خروجی به‌صورت row و column و type متعارف به همان سیستم بازمی‌گردد. نتیجه‌ی analysis به مدل قابل‌پرس‌وجو تبدیل می‌شود، نه خروجی جدا و بی‌ارتباط (p. 530).

#### معماری MapReduce/Hadoop

در این بخش، MapReduce چارچوب پردازش توزیع‌شده و اجرای UDF بسیار پیچیده است و Hadoop پیاده‌سازی برجسته‌ی open source آن با HDFS و امکان خواندن منابع دیگر است. در زمان کتاب، Hadoop صنعت وسیعی از component و application دارد و relational vendor نیز interface اجرای job روی instance توزیع‌شده می‌سازد. کتاب جزئیات کامل این معماری را بیرون scope خود می‌داند (p. 530).

#### مقایسه‌ی معماری‌های Big Data

![جدول مقایسه‌ی extended relational DBMS و MapReduce/Hadoop در زمان نگارش کتاب](../figures/21-02.png)

*Figure 21-2 (p. 531): lookup indexed و transaction و relational semantics در یک سو و full scan و iteration و ساختار پیچیده در سوی دیگر برجسته‌اند.*

کتاب در زمان نگارش، extended RDBMS را عمدتاً proprietary و گران، مناسب lookup سریع و transaction و relational semantics و Hadoop را open source و کم‌هزینه‌تر، مناسب full scan و ساختار بدون پیش‌ساختار و iteration و branching پیچیده معرفی می‌کند. این snapshot تاریخی است، نه رتبه‌بندی دائمی محصول؛ نتیجه‌ی معماری آن coexistence و انتخاب بر اساس workload است (pp. 530–531).

### بهترین روش‌های توصیه‌شده برای Big Data

روش‌های DW/BI آزموده‌شده همچنان پایه‌اند: منبع از business need، سادگی و performance رابط، dimensional thinking، conformed dimension، SCD و durable surrogate key. توصیه‌های تازه در چهار حوزه‌ی management و architecture و modeling و governance روی همین پایه سوار می‌شوند (p. 531).

#### روش‌های مدیریتی

##### ساخت محیط حول analytics

کل مسیر از source تا صفحه‌ی analyst باید complex analytic routine با UDF یا محیط metadata-driven پشتیبانی کند؛ loader و cleanser و integrator و UI و BI tool فقط تحویل row ساده نیستند. هدف از query آزاد و report استاندارد فراتر می‌رود، بدون آنکه آن دو حذف شوند (pp. 531–532).

##### به‌تأخیرانداختن ساخت legacy

کتاب در بازار سریع‌التغییر زمان خود، ساخت legacy بلندمدت را توصیه نمی‌کند و تعادل Hadoop و grid و pushdown در RDBMS و on-premise و cloud و mainframe را پیشنهاد می‌دهد. فرض طراحی این است که application ممکن است ظرف دو سال reprogram و rehost شود؛ metadata-driven development می‌تواند وابستگی به technology را کم کند (p. 532).

##### ساخت از نتیجه‌ی sandbox

در این بخش، Data scientist با زبان و محیط دلخواه proof of concept می‌سازد و تیم turnover نتیجه‌ی اثبات‌شده را به technology قابل‌پشتیبانی production منتقل می‌کند. تحمل تنوع در sandbox با انضباط handoff جفت است؛ تبدیل R روی Hadoop به جریان ETL کنترل‌شده و scalable و secure نمونه‌ی کتاب است. Sandbox silo مشکل نیست اگر مسیر productionize واقعاً وجود داشته باشد (pp. 532–533).

##### آغاز با application ساده

در این بخش، Backup و archive نقطه‌ی شروع کم‌ریسک برای کسب مهارت است. Hadoop می‌تواند format unstructured تا structured را ذخیره و بازیابی کند و dump در format مستند، خطر sunset شدن application یا license را کم کند. شروع ساده، تمرین operational نیز هست، نه فقط خرید ظرفیت (p. 533).

#### روش‌های معماری

##### برنامه‌ریزی data highway

![پنج cache بزرگ‌داده از raw source تا warehouse و سری زمانی بلند با latency فزاینده](../figures/21-03.png)

*Figure 21-3 (p. 533): raw source بلافاصله، real-time در ثانیه، business activity در دقیقه، top line در ۲۴ ساعت و warehouse روزانه یا periodic یا سالانه است.*

هر cache فیزیکی و متمایز است و فقط cacheهای لازم پیاده می‌شوند. مسیر می‌تواند از raw به real-time و هم‌زمان به top line روزانه برود و سپس warehouse را تغذیه کند. داده در طول highway ممکن است text و image و array و graph و link و matrix و name-value pair بماند؛ الزام relational بودن همه‌ی حلقه‌ها لازم نیست (pp. 533–534).

| Cache | Latency | نمونه‌ی کاربرد کتاب |
|---|---|---|
| Raw source | Immediate | fraud و complex event processing و cyber attack detection |
| Real time | Seconds | انتخاب ad و personalized promotion و online game monitoring |
| Business activity | Minutes | KPI با latency کم، ticket و process completion و mobile sales |
| Top line | ۲۴ ساعت | tactical report و promotion tracking و اصلاح میان‌مسیر |
| Warehouse و long time series | روزانه یا periodic یا سالانه | history و MDM و temporal dynamics و تحلیل بلندمدت |

جریان فقط رو به جلو نیست. Key و context و نتیجه‌ی تحلیل می‌تواند از cache غنی‌تر به cache زودتر برگردد؛ همان backflow بعداً شرح داده می‌شود (p. 534).

##### ساخت fact extractor

در این بخش، Analysis روی big data می‌تواند observation قابل‌اندازه‌گیری برای cache بعد بسازد. متن tweet به measure عددی trendable مانند share of voice و engagement و reach و resolution time و sentiment ratio تبدیل می‌شود. خروجی extractor باید definition پایدار بگیرد تا trend به معنی داشته باشد (p. 534).

##### ساخت ecosystem جامع

در این بخش، RDBMS و document و email و social network داخلی می‌توانند در یک ecosystem تحلیلی و operational کنار هم قرار گیرند. مثال مؤسسه‌ی مالی، account و document و ارتباط partner و customer را در شبکه‌ی امن queryable جمع می‌کند؛ capture و dimensionalize و استفاده و backup و archive چرخه‌ی کامل آن است (p. 534).

##### برنامه‌ریزی برای data quality

در این بخش، Quality در cacheهای دورتر از source معمولاً بهتر است. تست محتوای field در بالاترین سرعت ممکن است، ولی structural test میان field و source کندتر و business rule از لحظه‌ای تا دلخواه طولانی است. Cache کندتر ممکن است transaction ناقص یا repudiated را حذف کرده باشد، پس تازه‌ترین feed الزاماً درست‌ترین نیست (p. 535).

##### افزودن ارزش در زودترین فرصت

در این بخش، Filtering و cleansing و pruning و conforming و matching و join و diagnosing در زودترین touchpoint ممکن انجام می‌شود. حجم انتقال کم و context و confidence tag بیشتر می‌شود. کتاب دیدگاه مخالف cleansing هنگام analysis را نیز می‌آورد: حذف outlier ممکن است یافته‌ی جالب را نابود کند؛ بنابراین حذف و برچسب‌گذاری باید آگاهانه باشد (p. 535).

##### بررسی Backflow به cacheهای قبلی

در این بخش، Conformed dimension و durable key باید به داده‌ی cache زودتر متصل شوند. نخستین کار ETL در هر گام، تعویض proprietary key با key بادوام است تا join ساده، context غنی warehouse را به cache اولیه بیاورد. Summary تاریخی و data mining result نیز می‌تواند به indicator یا total ساده تبدیل و به عقب برگردد. در انتقال زیرثانیه، شدنی‌بودن کامل این کار تضمین نیست و باید آزموده شود (pp. 535–536).

##### پیاده‌سازی streaming data

در این بخش، Streaming analysis پیش از پایان انتقال آغاز می‌شود و query شبیه SQL روی جریان اجرا می‌کند. در برخی موارد عبور نتیجه از threshold می‌تواند job را زود متوقف کند. کتاب CQL و moving time window را نمونه‌ی semantics لازم برای این نوع پردازش معرفی می‌کند و هدف ایده‌آل، تحلیل هم‌زمان با load بسیار سریع است (p. 536).

##### پیشگیری از boundary crash

ظرفیت disk و memory و throughput باید بسیار جلوتر از مرز برنامه‌ریزی شود. Scale-out با commodity hardware نگرانی programming را کم می‌کند، ولی provisioning و اتصال و network پرسرعت همچنان فیزیکی و واقعی‌اند. «بی‌نهایت مقیاس‌پذیر» به‌معنای بی‌نیازی از capacity planning نیست (p. 536).

##### انتقال prototype به private cloud

در این بخش، Public cloud برای prototype سریع و scale فوری، اگر حساسیت داده اجازه دهد، مناسب است؛ سپس private cloud کنترل بیشتری می‌دهد. هزینه‌ی dataset بزرگ رها شده و data locality و rack-aware processing ممکن است انتخاب public cloud را محدود کند. مزیت provisioning فوری باید با کنترل محل storage سنجیده شود (pp. 536–537).

##### جست‌وجوی بهبود performance

کتاب انتظار بهبود ۱۰ تا ۱۰۰ برابری از solution تخصصی را در زمان خود مطرح می‌کند، مانند کار روی big join و visualization و semantic zoom بدون pre-aggregation. این ادعاها نباید به benchmark امروزی تعمیم یابند. پیام روش‌شناختی آن است که بهبود انقلابی consumption داده ممکن است، ولی spot solution باید در architecture منسجم و قابل‌نگهداری قرار گیرد (p. 537).

##### پایش compute resource

در این بخش، Workload تحلیلی Big Data از warehouse متعارف جدا می‌شود تا SLA حفظ شود. اگر analytics روی ماشین warehouse اجرا شود، رشد سریع compute demand می‌تواند queryهای معمول را قربانی کند. جداسازی باید با monitoring resource همراه باشد، نه فقط جداکردن نام پروژه (p. 537).

##### بهره‌گیری از in-database analytics

پس از هزینه‌ی load در relational table، SQL و analytic extension و UDF درون database می‌توانند پردازش نزدیک داده انجام دهند. کتاب PostgreSQL را نمونه‌ی syntax توسعه‌پذیر می‌آورد. انتخاب این مسیر از توانایی engine واقعی بهره می‌برد، نه اینکه همه‌ی analysis را بیرون database کپی کند (pp. 537–538).

#### روش‌های data modeling

##### Dimensional thinking

هر format داده entity آشنا مانند customer و product و service و location و time دارد. این dimensionها باید به هر observation اتمی low-level وصل شوند. Tweet کوتاه نیز با analysis می‌تواند customer و location و product و market condition و weather و cohort و session و triggering event و outcome به دست بدهد. برای stream سریع، dimensionalize خودکار در نزدیک‌ترین extract لازم است (p. 538).

##### یکپارچه‌سازی با conformed dimension

در این بخش، Dimensionهای customer در sourceهای مختلف key و field و grain متفاوت دارند، ولی حداقل یک enterprise attribute مشترک مانند demographic category می‌تواند در همه نشانده شود. Query جدا روی منابع سپس با sort-merge روی آن attribute یکپارچه می‌شود. Rollout تدریجی و nondisruptive است و application موجود می‌تواند هنگام گسترش conformed content به کار خود ادامه دهد (pp. 538–539).

##### Durable surrogate key

در این بخش، Natural key متعلق به application، میان sourceها ناسازگار و تحت مدیریت مالک دیگر است. Durable key تابع business rule نیست و متعلق به DW/BI است؛ surrogate integer یا hash با uniqueness قوی، صرفاً identifier و بدون application content است. این key شرط backflow و اتصال cacheهاست و در اولین extract باید به entity مناسب افزوده شود (p. 539).

##### انتظار یکپارچه‌سازی structured و unstructured

بخشی از داده هرگز relational نمی‌شود و در Hadoop یا grid می‌ماند. Conformed dimension و durable key می‌توانند آن را با DW/BI در یک analysis جمع کنند. نمونه‌ی پزشکی کتاب، patient demographic را با image و note آزاد و sentiment و cohort link و doctor ترکیب می‌کند؛ integration لزوماً physical consolidation در یک store نیست (p. 539).

##### استفاده از SCD

تغییر زمانی dimension در Big Data به‌همان‌قدر اهمیت دارد که warehouse متعارف. SCD باید حفظ context تاریخی را ادامه دهد؛ تازگی و format خام دلیل overwrite تاریخ نیست (pp. 539–540).

##### اعلام structure در زمان analysis

در این بخش، Load بدون declaration پیشینی structure، داده‌ی ناشناخته یا بسیار متغیر را بدون مرحله‌ی سنگین قبلی نگه می‌دارد و analystهای مختلف می‌توانند structure متفاوت معتبر ببینند. هزینه‌ی آن indexing و precise filtering دشوارتر است؛ algorithm full scan کمتر به آن وابسته است. برای انتقال به RDBMS، تبدیل name-value pair به named column خود ETL ارزشمند است، نه تضادی غیرقابل‌حل (p. 540).

##### بررسی Load با name-value pair

وقتی fire hose داده‌ی undocumented می‌دهد، name-value pair ظریفیت load را حفظ می‌کند. مثال دارایی متقاضی با `rare postage stamp = $10,000` بدون پیش‌دانستن نام asset قابل‌ذخیره است. ساختار در analysis کشف می‌شود؛ این انعطاف، معنای کسب‌وکاری و governance بعدی را حذف نمی‌کند (p. 540).

##### بررسی Prototype سریع با data virtualization

در این بخش، Data virtualization schema منطقی متفاوت روی physical data اعلام می‌کند و SQL view نمونه‌ی ساده‌ی آن است. هزینه‌ی compute در run time با هزینه‌ی ETL و physical table پیش از run time معاوضه می‌شود. Virtual schema برای prototype و alteration سریع مناسب است و پس از test و validation، materialize برای performance توصیه می‌شود (pp. 540–541).

#### روش‌های data governance

##### بررسی Governance جدا برای Big Data وجود ندارد

گouverنانس باید رویکرد جامع کل data ecosystem باشد، نه spot solution فقط برای store تازه. Privacy و security و compliance و data quality و metadata و MDM و business glossary حداقل دامنه‌اند. نوع store مرز مسئولیت را عوض نمی‌کند (p. 541).

##### بررسی Dimensionalize پیش از governance

برای داده‌ی سریع و name-value pair با content غافلگیرکننده، بهترین فرصت classification این است که در آغاز pipeline تا حد امکان dimensionalize شود: parse و match و identity resolution در جریان. کتاب در اینجا حتی استفاده از داده را پیش از این گام توصیه نمی‌کند، چون governance بدون شناخت entity و context هدف مشخصی ندارد (p. 541).

##### بررسی Privacy به‌عنوان مهم‌ترین منظر governance

وقتی identifying information فرد یا سازمان تحلیل می‌شود، privacy بیشترین responsibility و business risk را دارد. جزئیات personal باید برای بیشتر analysis mask و data آن‌قدر aggregate شود که شناسایی فرد ممکن نباشد. کتاب در Hadoop زمان خود، mask یا encrypt هنگام write و mask هنگام read را مطرح می‌کند؛ این جزئیات فنی snapshot تاریخی‌اند، اما تعهد حفاظت پایدار است (pp. 541–542).

##### انتخاب Big Data به‌جای governance ممنوع

حتی exploratory prototype باید checklist موضوع‌های governance برای ادامه داشته باشد. هدف bureaucracy بی‌اثر نیست، بلکه «agile bureaucracy» است: کنترل سبک و صریح که با سرعت آزمایش سازگار باشد و ریسک را به production منتقل نکند (p. 542).

### جمع‌بندی

در این بخش، Big Data مأموریت IT و DW/BI را گسترش می‌دهد. بخشی از best practice توسعه‌ی همان اصول dimensional و integration و governance و بخشی از آن نگاه تازه به format و analysis و cache است. کانال جمع‌آوری و data type و فرصت analytic رو‌به‌رشدند، اما لزوم مدل قابل‌فهم و مسئولیت داده پایدار می‌ماند (p. 542).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Extended RDBMS | Relational semantics و lookup و UDF نزدیک داده | در snapshot کتاب هزینه و structure پیشینی و محدودیت ساختار پیچیده (pp. 529–531) |
| MapReduce/Hadoop | Full scan و iteration و داده‌ی بدون پیش‌ساختار | در snapshot کتاب relational semantics و transaction محدودتر (pp. 530–531) |
| Sandbox متنوع | آزمایش سریع با ابزار مناسب analyst | مسیر handoff و بازنویسی production لازم (pp. 532–533) |
| Cache با latency کم | تصمیم و واکنش سریع | داده‌ی کثیف‌تر و quality screen کمتر (pp. 533–535) |
| Backflow از warehouse | Context و key و summary غنی در cache اولیه | انتشار key و consistency و latency انتقال باید حل شود (pp. 535–536) |
| Scale-out | کاهش مرز ظرفیت و throughput | Provisioning و network و capacity planning باقی است (p. 536) |
| Structure در زمان analysis | انعطاف برای داده‌ی ناشناخته و دیدگاه چندگانه | Index و filtering دقیق دشوارتر (p. 540) |
| Data virtualization | Prototype و schema alteration سریع | Compute هنگام query؛ materialize پس از validation (pp. 540–541) |
| Mask یا aggregate برای privacy | کاهش شناسایی و ریسک حقوقی و اعتباری | جزئیات قابل‌تحلیل کمتر و کنترل در write یا read (pp. 541–542) |

## فراتر از کتاب

- از نظر vault، ماندگارترین بخش این فصل نمودار معماری محصولی نیست، بلکه مرز میان discovery و قرارداد داده است. Schema در زمان analysis و virtualization آزادی exploration می‌دهند؛ وقتی یافته به KPI و گزارش مداوم تبدیل می‌شود، grain و key و definition و materialization و quality باید صریح شوند.
- درباره‌ی Data highway را می‌توان به‌عنوان مدل چندمحصولی freshness خواند. به‌جای یک SLA کلی «real-time»، هر cache باید latency و quality و وضعیت provisional و lineage و backflow خودش را داشته باشد تا سرعت یک لایه به ادعای صحت کل سیستم تبدیل نشود.
- مقایسه‌ی فنی فصل متعلق به ۲۰۱۳ است. استفاده‌ی امروزی باید با benchmark و قابلیت فعلی engine و هزینه‌ی عملیات به‌روز شود، نه با کپی رتبه‌بندی تاریخی Hadoop و RDBMS.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۱](01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md) dimensional thinking، [فصل ۵](05-procurement.md) SCD، [فصل ۸](08-customer-relationship-management.md) customer integration، [فصل ۱۹](19-etl-subsystems-and-techniques.md) key و conformance و governance و [فصل ۲۰](20-etl-system-design-and-development-process-and-tasks.md) بده‌بستان latency و quality را تأمین می‌کنند.

> **In practice:** در reference stack، Bronze خام برای حفظ format و lineage و Silver برای cleansing و Gold برای مدل ابعادی و KPI نقش cacheهای با ارزش‌افزوده‌ی متفاوت دارند؛ این نگاشت مفهومی است و latency پنج‌سطحی کتاب را به‌طور خودکار پیاده نمی‌کند. dlt و Kafka می‌توانند feed batch و streaming بسازند، Airflow جریان و backfill را کنترل می‌کند و dbt مدل و تست و documentation را نگه می‌دارد. Durable key و conformed dimension در Gold باید به خروجی‌های سریع برگردند تا dashboard عملیاتی با KPI تاریخی تعریف مشترک داشته باشد. Authentik و least privilege و masking و retention و audit در همان ابتدای prototype لحاظ می‌شوند و workload سنگین analytics نباید SLA کوئری warehouse را بی‌صدا مصرف کند.
>
> **Your turn:** آزمایش روی event خام، KPI تازه‌ای کشف کرده و analyst می‌خواهد آن را فردا در dashboard رسمی کند. کدام گام پیش از انتشار نباید حذف شود؟
>
> *Answer:* Observation اتمی و grain و dimension و durable key و تعریف KPI باید روشن، نتیجه با validation تأیید و schema مناسب در صورت نیاز materialize شود؛ privacy و quality و ownership نیز باید از prototype به production منتقل شوند (pp. 538–542).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **چرا Big Data فقط به حجم داده اشاره ندارد؟**

   *Answer:* تنوع structured و semistructured و unstructured و raw و تغییر نگرش به asset و collection و analysis و monetization بخش اصلی paradigm shift است (p. 527).

2. پرسش: **UDF در extended RDBMS چه نقشی فراتر از ذخیره‌ی blob دارد؟**

   *Answer:* نوع پیچیده را درون inner loop پردازش می‌کند و خروجی analysis می‌تواند در pass دوم به row و column متعارف برای warehouse تبدیل شود (pp. 529–530).

3. **پنج cache data highway و latency آن‌ها کدام‌اند؟**

   *Answer:* Raw source بلافاصله، real-time در ثانیه، business activity در دقیقه، top line در ۲۴ ساعت و warehouse و long time series روزانه یا periodic یا سالانه (p. 533).

4. پرسش: **Backflow چه چیزی را به cacheهای زودتر برمی‌گرداند؟**
   - [ ] فقط فایل log اجرای ETL
   - [x] گزینه‌ی Durable key و conformed dimension و summary تاریخی یا یافته‌ی data mining
   - [ ] فقط index فیزیکی warehouse

   *Answer:* Key و context و indicator یا total ساده‌شده، cache اولیه را به دانش غنی‌تر warehouse وصل می‌کند (pp. 535–536).

5. پرسش: **Structure در زمان analysis چه سود و هزینه‌ای دارد؟**

   *Answer:* Load داده‌ی ناشناخته و schema چندگانه آسان‌تر می‌شود، ولی index و filtering دقیق دشوارتر است؛ برای RDBMS، تبدیل بعدی به named column بخشی از ETL است (p. 540).

6. **چرا governance جدا و فقط برای Big Data کافی نیست؟**

   *Answer:* Privacy و security و quality و metadata و MDM و glossary باید کل ecosystem را پوشش دهند؛ dimensionalize زودهنگام classification و حفاظت را ممکن می‌کند و prototype نیز نباید governance را به‌تأخیر بیندازد (pp. 541–542).
