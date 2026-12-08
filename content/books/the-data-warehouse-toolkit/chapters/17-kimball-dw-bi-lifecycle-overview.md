---
book: the-data-warehouse-toolkit
chapter: 17
title: "Kimball DW/BI Lifecycle Overview"
pages: "403–427"
translated_title: "مرور چرخه‌ی حیات Kimball DW/BI"
lang: fa
---

# فصل ۱۷: مرور چرخه‌ی حیات Kimball DW/BI

[فصل ۱۶: بیمه →](16-insurance.md) · [کتاب](../README.md) · [فصل ۱۸: فرایند و کارهای مدل‌سازی ابعادی ←](18-dimensional-modeling-process-and-tasks.md)

## خلاصه

فصل ۱۷ از مدل‌سازی به کل مسیر DW/BI می‌رود: planning و business requirements، سه track موازی technology و data و BI application، deployment و maintenance و growth. آمادگی با sponsor کسب‌وکاری و انگیزه‌ی روشن و feasibility داده سنجیده می‌شود. Architecture پیش از product selection می‌آید، BI development پیش از پایان ETL آغاز می‌شود و رشد، بازگشت به آغاز چرخه است.

## نکته‌های کلیدی

- **یادآوری:** **Business requirements مرکز چرخه است**: technology برتر نمی‌تواند محیطی را نجات دهد که بر نیاز business متمرکز نیست و هر سه track بعدی از requirements تغذیه می‌شوند (pp. 405–406).
- **سه نشانه‌ی readiness رتبه‌بندی شده‌اند**: sponsor ارشد قوی، انگیزه‌ی business قانع‌کننده و feasibility به‌ویژه وجود داده‌ی واقعی و نسبتاً پاک در grain مناسب (pp. 406–407).
- **یادآوری:** **Scope اولیه یک business process است**: پروژه باید برای business معنادار و برای IT قابل‌مدیریت باشد؛ تغییر scope تصمیم مشترک business و IT است، نه انتخاب IT در خلأ (pp. 407 و 410).
- **مصاحبه و data discovery موازی‌اند**: نیاز از گفت‌وگو درباره‌ی کار و تصمیم و موفقیت کشف می‌شود و مصاحبه‌ی data-centric امکان پشتیبانی source را آزمایش می‌کند (pp. 410–414).
- **یادآوری:** **Architecture فهرست قابلیت می‌سازد، نه فهرست محصول**: هشت مرحله‌ی طراحی و شش مرحله‌ی انتخاب، محصول را به نیاز واقعی وصل می‌کنند (pp. 416–420).
- **تحویل داده پایان پروژه نیست**: BI template، آموزش و support و system test سرتاسری و نگهداری مستمر بخشی از موفقیت‌اند (pp. 422–426).

## فهرست بخش‌ها

*از فهرست مطالب خود کتاب، از bookmarkهای PDF؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش نقشه‌ی راه Lifecycle — p. 404
  - بخش علائم نقشه‌ی راه — p. 405
- بخش فعالیت‌های آغاز Lifecycle — p. 406
  - بخش planning و management برنامه و پروژه — p. 406
  - بخش تعریف business requirements — p. 410
- بخش track فناوری Lifecycle — p. 416
  - بخش طراحی technical architecture — p. 416
  - بخش انتخاب و نصب محصول — p. 418
- بخش track داده Lifecycle — p. 420
  - بخش مدل‌سازی ابعادی — p. 420
  - بخش طراحی فیزیکی — p. 420
  - بخش طراحی و توسعه‌ی ETL — p. 422
- بخش track کاربردهای BI در Lifecycle — p. 422
  - بخش specification کاربرد BI — p. 423
  - بخش توسعه‌ی کاربرد BI — p. 423
- بخش فعالیت‌های پایانی Lifecycle — p. 424
  - بخش deployment — p. 424
  - بخش maintenance و growth — p. 425
- بخش دام‌های رایج که باید اجتناب شوند — p. 426
- بخش جمع‌بندی — p. 427

## یادداشت‌ها

در این بخش، Lifecycle برای همه‌ی اعضای تیم است، نه فقط project manager. Analyst و architect و designer و developer باید وابستگی فعالیت‌ها را بفهمند. این فصل خلاصه‌ی The Data Warehouse Lifecycle Toolkit ویراست دوم است و جزئیات modeling و ETL را به فصل‌های بعدی می‌سپارد (p. 403).

### نقشه‌ی راه Lifecycle

![نقشه‌ی Lifecycle با planning و requirements و سه track موازی و deployment و maintenance و growth](../figures/17-01.png)

*Figure 17-1 (p. 404): ترتیب و وابستگی و هم‌زمانی کارها نمایش داده شده، اما عرض جعبه‌ها مدت یا تلاش برابر را نشان نمی‌دهد.*

نام نخست Business Dimensional Lifecycle بر تمرکز بر business و presentation ابعادی و پروژه‌ی iterative قابل‌مدیریت تأکید داشت. Lifecycle و agile در business value و collaboration و توسعه‌ی incremental اشتراک دارند، ولی کتاب معماری داده و governance مبتنی بر bus را لازم و انتشار چند deliverable را در release کامل‌تر مناسب می‌داند (pp. 404–405).

#### علائم نقشه‌ی راه

در این بخش، Planning آمادگی و scope و justification و resource را برقرار می‌کند و project management به‌صورت پیوسته زیر همه‌ی کارها قرار دارد. Business requirements تعامل دوطرفه با planning دارد و تقریباً هر تصمیم طراحی را هدایت می‌کند (p. 405).

در این بخش، Track فناوری از architecture به product selection می‌رسد؛ انتخاب محصول اولین جعبه نیست. Track داده از dimensional modeling به physical design و ETL می‌رود و تلاش ETL با جعبه‌ی هم‌اندازه‌ی physical design قابل‌مقایسه نیست. Track BI طراحی و توسعه‌ی application را شامل می‌شود (pp. 405–406).

هر سه track با education و support در deployment جمع می‌شوند. Maintenance سلامت محیط و growth با شروع دوباره‌ی Lifecycle برای پروژه‌ی بعدی ادامه می‌یابد (p. 406).

### فعالیت‌های آغاز Lifecycle

آغاز موفق، پیش از انتخاب ابزار یا ساخت جدول، partnership و نیاز و امکان واقعی را روشن می‌کند.

#### بررسی Planning و management برنامه و پروژه

در این بخش، Readiness سه عامل رتبه‌بندی‌شده دارد. نخست sponsor ارشد business با vision و سابقه و توان سیاسی است؛ CIO به‌تنهایی sponsor پرریسک‌تری است. دوم motivation قانع‌کننده برای مسئله‌ی critical و سوم feasibility است که مهم‌ترین رخداد آن data feasibility نام دارد: source واقعاً داده‌ی نسبتاً پاک در grain لازم جمع می‌کند یا نه (pp. 406–407).

در این بخش، Scope اولیه باید meaningful و manageable و متمرکز بر یک business process باشد. Law of Too از ترکیب زمان کوتاه و source و user و location و نیاز analytic بیش‌ازحد هشدار می‌دهد. هزینه باید رشد کوتاه‌مدت و support مداوم را پوشش دهد؛ برخلاف operational system، نیاز پشتیبانی DW/BI پس از production به‌شکل محسوس کم نمی‌شود (p. 407).

در این بخش، Business مسئول اصلی تخمین financial benefit و IT مسئول cost است. «Single version of truth» یا «دسترسی انعطاف‌پذیر» بدون اثر قابل‌کمیت بر decision کافی نیست؛ مشکل justification ممکن است نشانه‌ی sponsor یا problem نامناسب باشد (p. 407).

نقش‌های business شامل sponsor و driver و lead و user و نقش‌های میانی business analyst و data steward و BI designer/developer است. Project manager و technical architect و data architect/modeler و DBA و metadata coordinator و ETL architect/designer و developer معمولاً از IT می‌آیند. این‌ها role هستند، نه لزوماً فرد مستقل؛ در تیم کوچک یک نفر چند نقش دارد (pp. 408–409).

در این بخش، Plan همه‌ی task و estimate ساخته‌شده توسط مسئول کار و checkpoint پذیرش پس از milestone را دارد. Communication برای sponsor و business و IT برنامه‌ریزی می‌شود. Scope creep با افزودن زمان یا resource یا budget، مبادله‌ی zero-sum یا ثبت enhancement بعدی مدیریت می‌شود و business در انتخاب شریک است (pp. 409–410).

#### تعریف business requirements

در این بخش، Preplanning روش interview یا facilitated session و تیم و شرکت‌کننده‌ها را آماده می‌کند. Interview مشارکت فردی و زمان‌بندی آسان‌تر و facilitation اجماع سریع‌تر دارد؛ survey عمق probing و پیوند لازم را نمی‌سازد. روش ترکیبی، جزئیات را با interview و اجماع را با facilitation جمع می‌کند (pp. 410–411).

در این بخش، Lead interviewer پرسش باز و scribe یادداشت کامل دارد. Questionnaire سازمان‌دهی فکر است، نه script ثابت. نمونه‌گیری باید طیف افقی processها و طیف عمودی executive و middle management و analyst را بپوشاند. کتاب برای فردی یک ساعت و گروه کوچک یک‌ونیم ساعت و استراحت نیم‌ساعته پیشنهاد و روز را به سه یا چهار session محدود می‌کند (pp. 411–412).

در این بخش، Interview با مسئولیت شغلی و سپس performance metric و دسته‌بندی و analysis جاری پیش می‌رود. پرسش «چه می‌کنید و چرا» process و fact را بدون اصطلاح فنی آشکار می‌کند. گزارش نمونه برای فهم استفاده و فرصت بهبود است، نه محدود کردن محیط به پنج report ثابت. Executive درباره‌ی vision و نوع delivery استاندارد یا ad hoc سخن می‌گوید (pp. 412–413).

در این بخش، Wrap-up معیار موفقیت قابل‌سنجش و انتظار education یا response را روشن و صریح اعلام می‌کند بحث یک capability تضمین تحویل در فاز اول نیست. Data-centric interview جدا با source expert وجود داده و domain value و count اولیه را بررسی می‌کند تا پیش از ایجاد momentum، feasibility معلوم شود (pp. 413–414).

در این بخش، Debrief بلافاصله و consolidated findings حول business process، نیاز و limitation و benefit و feasibility را مستند می‌کند. Opportunity/stakeholder matrix تقاطع process و گروه سازمانی را نشان می‌دهد. سپس نمایش یافته‌ها و bus matrix ساده در جلسه‌ی مشترک اولویت‌گیری استفاده می‌شود (pp. 414–415).

![شبکه‌ی اولویت‌گیری process بر اساس اثر business و feasibility](../figures/17-02.png)

*Figure 17-2 (p. 415): گوشه‌ی بالا-راست اثر بالا و feasibility بالا را برای شروع فوری مشخص می‌کند.*

گوشه‌ی پایین-چپ اثر کم و نشدنی، پایین-راست شدنی ولی کم‌اهمیت و بالا-چپ ارزشمند ولی فعلاً غیرقابل‌اجرا است. برای بالا-چپ باید تیم دیگری محدودیت feasibility را برطرف کند تا بعداً وارد محدوده‌ی DW/BI شود (p. 415).

### بررسی Track فناوری Lifecycle

در این بخش، Technology در خدمت business requirements قرار دارد و با data و BI به‌صورت موازی پیش می‌رود (p. 416).

#### طراحی technical architecture

در این بخش، Architecture blueprint سرویس و infrastructure و چارچوب integration است. مانند نقشه‌ی خانه، مشکل را روی کاغذ آشکار، کار موازی و reuse و ارتباط team و management و vendor را ممکن می‌کند. حذف کامل architecture منجر به اتصال شکننده و rebuild و طراحی دو ساله‌ی کامل منجر به فراموش‌شدن business problem می‌شود (p. 416).

هشت مرحله‌ی کتاب چارچوب میانه‌رو می‌سازد (pp. 417–418):

| مرحله | خروجی اصلی |
|---|---|
| ۱. Task force کوچک | دو یا سه نفر با نمایندگی back room و front room |
| ۲. جمع‌آوری نیاز architecture | Timing و availability و performance و مرز IT |
| ۳. مستندسازی نیاز | Business requirement در برابر architectural implication |
| ۴. ساخت مدل architecture | Component اصلی ETL و BI و metadata و infrastructure |
| ۵. تعیین فاز پیاده‌سازی | تفکیک capability اجباری و nice-to-have |
| ۶. طراحی subsystem | جزئیات ساخت یا ارزیابی محصول برای قابلیت خاص |
| ۷. ساخت plan | مستند قابل‌اجرا بدون وابستگی عمومی به product |
| ۸. Review و نهایی‌سازی | اجماع و ورود مستقیم به product selection |

#### انتخاب و نصب محصول

در این بخش، Architecture plan shopping list قابلیت‌هاست. شش task انتخاب عبارت است از فهم corporate purchasing process، ساخت evaluation matrix با criterion و weight مشخص، market research، ارزیابی short list، prototype فقط در صورت نبود برنده‌ی روشن و با حداکثر دو محصول، و سپس select و trial install و negotiate (pp. 418–420).

ارزیابی باید توسط team هدایت شود، نه نمایش vendor؛ در BI، business representative مشارکت می‌کند. RFP زمان‌بر و پاسخ آن beauty contest ممکن است باشد. Trial پس از commitment خصوصی به candidate واقعی انجام می‌شود تا قدرت negotiation حفظ و هزینه‌ی آزمایش بی‌هدف نشود (pp. 419–420).

### بررسی Track داده Lifecycle

در این بخش، Track داده requirement را به model و physical database و ETL تبدیل می‌کند (p. 420).

#### مدل‌سازی ابعادی

در این بخش، Modeling با preliminary source-to-target mapping مستند می‌شود. فصل ۱۸ فرایند iterative workshop با business representative و participant و deliverable را تفصیلی توضیح می‌دهد (p. 420).

#### طراحی فیزیکی

در این بخش، Logical dimensional model نباید هنگام physical design دوباره normalized شود. Naming و key declaration و null standard بخشی از تجربه‌ی کاربر است. Physical model در development برای ETL و staging و audit و data quality و secure access structure طراحی می‌شود (pp. 420–421).

در این بخش، Index plan متفاوت از OLTP است: unique index روی single-column key در dimension، index برای attribute پرتکرار filter/group و index مناسب روی fact key با date در موقعیت پیشرو در گزینه‌ی B-tree یا clustered. انتخاب نهایی به DBMS و optimizer بستگی دارد (p. 421).

در این بخش، Aggregate با حذف dimension یا shrunken rollup سازگار ساخته می‌شود. Access pattern واقعی و distribution آماری تعیین می‌کند کدام aggregate سودمند است. Fact بزرگ اغلب با activity date و معمولاً ماهانه partition می‌شود تا load و maintenance و query بهبود یابد؛ tuning با usage واقعی ادامه دارد ولی rollout اول باید از همان آغاز performance معقول داشته باشد (pp. 421–422).

#### طراحی و توسعه‌ی ETL

در این بخش، Track داده با ETL کامل می‌شود. فصل ۱۹ سی و چهار subsystem و فصل ۲۰ فرایند design و development و task را توضیح می‌دهد؛ ETL تلاش سنگین‌تری از چیزی است که جعبه‌ی کوچک roadmap القا می‌کند (pp. 405–406 و 422).

### بررسی Track کاربردهای BI در Lifecycle

در این بخش، BI application نیاز بخش بزرگی از user را با parameter-driven template پاسخ می‌دهد. Ad hoc برای بسیاری یعنی تغییر parameter، نه شروع از صفحه‌ی خالی. Applicationها چارچوب analytic سازگار و دانش monitoring و exception و causal analysis و response را ثبت می‌کنند (p. 422).

#### بررسی Specification کاربرد BI

در این بخش، Starter set حدود ۱۰ تا ۱۵ report و analytic application از findings و sample report انتخاب می‌شود. یک template با variable متفاوت analysis متعدد می‌سازد. Standard menu و look and feel و specification layout و input و calculation و break، تفاهم developer و business را می‌سازد و portal یا dashboard مسیر navigation را فراهم می‌کند (p. 423).

#### توسعه‌ی کاربرد BI

در این بخش، Development پس از database design و نصب BI tool و metadata و load بخشی از history آغاز می‌شود. Naming و calculation و library و coding standard بازکاری را کم می‌کند و specification با تغییر model به‌روز می‌شود (p. 423).

در این بخش، BI developer با access واقعی، data quality problem و response time را زود آشکار می‌کند؛ بنابراین کتاب شروع BI development را پیش از اتمام ادعاشده‌ی ETL ترجیح می‌دهد. QA نهایی application پس از stabilization داده و با زمان کافی پس از ETL cutoff کامل می‌شود (pp. 423–424).

### فعالیت‌های پایانی Lifecycle

همگرایی trackها اتفاقی نیست و readiness صادقانه و بسته‌ی education و support می‌خواهد (p. 424).

#### Deployment

در این بخش، Data غذای اصلی deployment و ETL غیرقابل‌پیش‌بینی‌ترین پخت آن است؛ زمان‌بندی ثابت نباید به تحویل داده‌ی نیمه‌پخت منجر شود. System test سرتاسری شامل data quality و operation و performance و usability است و readiness هر سه track باید ارزیابی شود (p. 424).

در این بخش، Education برای adoption ضروری است. Support معمولاً سه سطح دارد: website و self-service، power user در business و centralized DW/BI team (p. 424).

#### بررسی Maintenance و growth

در این بخش، Support فعال پس از rollout و حضور نزدیک business اهمیت دارد؛ سکوت ممکن است عدم استفاده باشد، نه سلامت. Education مستمر، technical support با SLA و monitoring performance/capacity و program support با checkpoint و communication ادامه می‌یابد. صداقت درباره‌ی data problem و اقدام فوری اعتماد می‌سازد (p. 425).

در این بخش، Growth برای user و data و BI application یا enhancement نشانه‌ی موفقیت است، نه شکست. Business اولویت را با prioritization grid و executive sponsorship committee تعیین می‌کند و چرخه با استفاده از foundation موجود از ابتدا تکرار می‌شود (pp. 425–426).

### دام‌های رایج که باید اجتناب شوند

ده دام کتاب همه کشنده‌اند و یکی به‌تنهایی می‌تواند ابتکار را سقوط دهد (p. 426):

| شماره | دام |
|---|---|
| ۱۰ | شیفتگی به technology و data به‌جای requirement و goal کسب‌وکار |
| ۹ | نداشتن sponsor ارشد بانفوذ و در دسترس و معقول |
| ۸ | پروژه‌ی چندساله‌ی کهکشانی به‌جای iteration قابل‌مدیریت و جذاب |
| ۷ | تمام‌شدن budget روی normalized structure پیش از presentation ابعادی |
| ۶ | توجه بیشتر به back room نسبت به query performance و ease of use |
| ۵ | پیچیده‌سازی presentation برای کاربر |
| ۴ | پرکردن model جداگانه بدون shared conformed dimension |
| ۳ | Load فقط summary در presentation |
| ۲ | فرض ثابت‌بودن business و analytics و data و technology |
| ۱ | نادیده گرفتن business acceptance به‌عنوان معیار مستقیم موفقیت |

### جمع‌بندی

در این بخش، Lifecycle مسیر کامل planning و requirement و architecture و model و ETL و BI و deployment و maintenance را در کنار هم می‌گذارد. فصل ۱۸ workshop مدل‌سازی و فصل‌های ۱۹ و ۲۰ ETL را عمیق‌تر می‌کنند (p. 427).

## بده‌بستان‌ها در یک نگاه

| تصمیم | سود | هزینه یا شرط |
|---|---|---|
| Scope تک‌فرایندی | تحویل manageable و business value روشن | فرایندهای بین‌سازمانی به فاز بعد می‌روند (p. 407) |
| Interview + facilitation | جزئیات فردی و اجماع گروهی | تیم و زمان‌بندی و مستندسازی جدی (pp. 410–415) |
| Architecture پیش از product | قابلیت و integration پیش از خرید | طراحی افراطی نیز delivery را به تعویق می‌اندازد (pp. 416–420) |
| Aggregate و index و partition | Performance بدون تکیه‌ی صرف بر hardware | نیاز به usage monitoring و maintenance (pp. 421–422) |
| BI development هم‌زمان با ETL | کشف زودهنگام quality و performance | QA نهایی به stabilized data وابسته است (pp. 423–424) |
| Release کامل‌تر از deliverable کوچک | عملکرد منسجم‌تر برای business | تحویل عمومی دیرتر از تک‌تک قطعه‌های agile (p. 405) |
| Growth به‌عنوان چرخه‌ی تازه | استفاده‌ی دوباره از foundation | اولویت‌بندی و support منابع مداوم می‌خواهد (pp. 425–426) |

## فراتر از کتاب

- از نظر vault سه محور impact و feasibility و scope باید با هم خوانده شوند. فرایند باارزش و شدنی همیشه انتخاب درست فاز اول نیست اگر مرز پروژه آن‌قدر بزرگ باشد که دیگر manageable نباشد؛ برش یک process از یک فرصت بزرگ، اجماع را به تحویل واقعی تبدیل می‌کند.
- شروع BI development پیش از پایان ETL یک آزمون طراحی نیز هست. Template واقعی می‌تواند grain غلط، نام مبهم و filter کند را آشکار کند که reconciliation عددی به‌تنهایی نشان نمی‌دهد.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۱](01-data-warehousing-business-intelligence-and-dimensional-modeling-primer.md) bus architecture و agile، [فصل ۴](04-inventory.md) bus matrix و governance، [فصل ۱۸](18-dimensional-modeling-process-and-tasks.md) modeling workshop، [فصل ۱۹](19-etl-subsystems-and-techniques.md) زیرسیستم‌های ETL و [فصل ۲۰](20-etl-system-design-and-development-process-and-tasks.md) توسعه‌ی ETL را تکمیل می‌کنند.

> **In practice:** در reference stack، requirement از dashboard و model واقعی stakeholder شروع و scope در issue کوچک و قابل‌بررسی بسته می‌شود. Architecture شامل loader و Airflow و ClickHouse و Metabase و observability است؛ selection بدون نیاز latency و quality و security انجام نمی‌شود. CI تست SQL و build را اجرا، Argo CD تغییر را مستقر و Grafana سلامت pipeline و freshness را نشان می‌دهد. BI روی داده‌ی بخشی از history زود ساخته می‌شود و incident review و checkpoint کسب‌وکاری maintenance و growth را هدایت می‌کند.
>
> **Your turn:** تیم dashboard را کامل کرده و ETL هنوز پایدار نیست، اما تاریخ rollout ثابت است. بر اساس Lifecycle باید کدام readiness را ارزیابی کند؟
>
> *Answer:* System test سرتاسری data quality و operation و performance و usability و آمادگی education و support با هم بررسی شود؛ تکمیل BI به‌تنهایی مجوز deployment داده‌ی نیمه‌پخت نیست (p. 424).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault است و از روی یادداشت‌های بالا نوشته شده؛ پاسخ‌ها به صفحه‌های کتاب ارجاع می‌دهند.*

1. **مهم‌ترین عامل readiness و مهم‌ترین وجه feasibility چیست؟**

   *Answer:* Sponsor ارشد business قوی مهم‌ترین عامل و data feasibility مهم‌ترین وجه است؛ داده‌ی واقعی و نسبتاً پاک در grain مناسب راه‌حل جایگزین کوتاه‌مدت ندارد (pp. 406–407).

2. **چرا product selection در آغاز roadmap نیست؟**
   - [ ] چون محصول اهمیتی ندارد
   - [x] چون architecture و business need ابتدا باید قابلیت لازم را روشن کنند
   - [ ] چون همه‌ی محصول‌ها یکسان‌اند

   *Answer:* انتخاب پیش از فهم هدف مانند گرفتن چکش برای هر پیچ و میخ است؛ architecture فهرست قابلیت ارزیابی را می‌سازد (pp. 405 و 418–420).

3. **چرا survey برای requirements اصلی کافی نیست؟**

   *Answer:* فقط پرسش از پیش‌ساخته را پاسخ می‌دهد، probing عمیق ندارد و partnership لازم بین business و ابتکار را نمی‌سازد (pp. 410–411).

4. **گوشه‌ی بالا-چپ prioritization grid چه اقدامی می‌خواهد؟**

   *Answer:* Impact بالا اما feasibility پایین دارد؛ تیم مرتبط باید محدودیت را برطرف کند، در حالی که DW/BI روی فرصت بالا-راست تمرکز می‌کند (p. 415).

5. **چرا BI application پیش از پایان ETL توسعه می‌یابد؟**

   *Answer:* Query واقعی data quality problem و response time را زود آشکار می‌کند؛ QA نهایی پس از stabilization داده انجام می‌شود (pp. 423–424).

6. **چرا growth نشانه‌ی موفقیت است؟**

   *Answer:* تقاضای user و data و application تازه نشان‌دهنده‌ی استفاده و ارزش محیط است؛ اولویت با business تعیین و Lifecycle روی foundation موجود دوباره آغاز می‌شود (pp. 425–426).
