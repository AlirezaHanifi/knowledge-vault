---
book: lean-analytics
chapter: 8
title: "Model One: E-commerce"
pages: "71–88"
translated_title: "مدل یک: e-commerce"
lang: fa
---

# فصل ۸: مدل یک، e-commerce

[فصل ۷: در چه کسب‌وکاری هستید؟ →](07-what-business-are-you-in.md) · [کتاب](../README.md) · [فصل ۹: مدل دو، SaaS ←](09-model-two-software-as-a-service-saas.md)

## خلاصه

در e-commerce بازدیدکننده از فروشنده‌ی آنلاین خرید می‌کند، اما funnel مدرن دیگر فقط چند صفحه‌ی سایت نیست: search و recommendation و آزمون قیمت و شبکه‌های اجتماعی و email در مسیر خرید دخیل‌اند. نرخ repurchase تعیین می‌کند کسب‌وکار در حالت acquisition یا hybrid یا loyalty است. conversion و تعداد خرید و اندازه‌ی سبد و abandonment و CAC باید کنار هم خوانده شوند تا revenue per customer افزایش یابد. search و email و referral و shipping و موجودی کالا نیز بخشی از analytics هستند؛ در subscription ecommerce، churn و تمدید پرداخت لایه‌ی تازه‌ای اضافه می‌کنند.

## نکته‌های کلیدی

- **یک funnel سنتی کافی نیست**: مشتری از search و محتوای اجتماعی و inbox می‌آید و صفحه‌ها برای هر نفر یکسان نیستند (pp. 71–72).
- **حالت e-commerce استراتژی را تعیین می‌کند**: repurchase سالانه‌ی زیر ۴۰٪ acquisition، ۴۰ تا ۶۰٪ hybrid و دست‌کم ۶۰٪ loyalty است (p. 73).
- **نشانه‌ی ۹۰روزه زودتر از یک سال می‌رسد**: ۱ تا ۱۵٪ acquisition، ۱۵ تا ۳۰٪ hybrid و بالای ۳۰٪ loyalty است (pp. 73–74).
- **نرخ conversion به‌تنهایی هدف نیست**: تعداد خرید و اندازه‌ی سبد و سود باید کنار آن باشند (p. 77).
- **معیار revenue per customer، metric ترکیبی سلامت است**: حاصل تعامل conversion و تکرار خرید و ارزش تراکنش، در هر سه حالت مهم است (pp. 78، 87).
- **اثر email را باید تا نتیجه‌ی نهایی سنجید**: ارسال تا تحویل و بازشدن و click و خرید و unsubscribe، همه در اثر campaign اثر دارند (p. 84).
- **عملیات فیزیکی بخشی از conversion و retention است**: هزینه و زمان shipping و stock availability نباید از analytics حذف شوند (p. 85).

## فهرست بخش‌ها

*شماره‌ها صفحه‌ی چاپی‌اند. مورد اول عنوان خود فصل و مقدمه‌ی آن است. عنوان‌های گروهی یادداشت‌ها، مثل «قیمت و معادله‌ی درآمد»، دسته‌بندی vault‌اند.*

- مقدمه‌ی فصل، مدل یک، e-commerce — p. 71
  - الگوی acquisition و hybrid و loyalty — p. 72
- بخش یک مثال عملی — p. 75
- بخش Conversion Rate — p. 77
- بخش Purchases Per Year — p. 77
- بخش Shopping Cart Size — p. 77
- بخش Abandonment — p. 78
- بخش Cost of Customer Acquisition — p. 78
- بخش Revenue Per Customer — p. 78
  - مطالعه‌ی موردی WineExpress — p. 79
- بخش Keywords و Search Terms — p. 82
- بخش Recommendation Acceptance Rate — p. 83
- بخش Virality — p. 83
- بخش Mailing List Click-Through Rates — p. 83
- بخش ترکیب Offline و Online — p. 85
  - بخش Shipping Time — p. 85
  - بخش Stock Availability — p. 85
- بخش تصویرسازی کسب‌وکار e-commerce — p. 85
- بخش تفاوت e-commerce سنتی و subscription — p. 87
- بخش جمع‌بندی نکته‌های کلیدی — p. 87

## یادداشت‌ها

مدل e-commerce از رایج‌ترین مدل‌های آنلاین است و ابزارهای analytics کلاسیک عمدتاً برای funnel آن ساخته شده‌اند. فروشنده پول کالا را می‌گیرد و آن را digital یا physical تحویل می‌دهد و برای acquisition از تبلیغ و affiliate هزینه می‌کند. قیمت از بازار و رقیب و گاهی الگوریتم عرضه و تقاضا و آزمایش می‌آید (pp. 71–72).

اما خرید مدرن خطی نیست. مشتری معمولاً با search شروع می‌کند و میان نتایج و سایت‌ها رفت‌وبرگشت دارد؛ recommendation صفحه‌ی هر نفر را متفاوت می‌کند؛ آزمون‌های هم‌زمان، traffic را segment می‌کنند؛ و مسیر خرید در شبکه‌های اجتماعی و email و community آغاز می‌شود. بنابراین keyword و attribution و آزمون‌ها اهمیت بیشتری از funnel ثابت صفحه‌ای دارند (pp. 71–72).

### سه حالت acquisition و hybrid و loyalty

مشاور Kevin Hillstrom نرخ repurchase سالانه را مبنا قرار می‌دهد: چه سهمی از خریداران سال گذشته امسال نیز خرید می‌کنند؟ این نسبت رابطه‌ی واقعی مشتری با فروشنده و استراتژی marketing و اندازه‌ی سبد را روشن می‌کند (pp. 72–73).

| حالت | repurchase سالانه | repurchase ۹۰روزه | تمرکز |
|---|---|---|---|
| Acquisition | کمتر از ۴۰٪ | ۱ تا ۱۵٪ | جذب مشتری تازه با هزینه‌ی پایین و referral |
| Hybrid | ۴۰ تا ۶۰٪ | ۱۵ تا ۳۰٪ | ترکیب acquisition و افزایش frequency |
| Loyalty | ۶۰٪ یا بیشتر | بالای ۳۰٪ | خرید مکرر و برنامه‌ی loyalty |

کتاب می‌گوید ۷۰٪ کسب‌وکارهای e-commerce بالغ در acquisition و فقط ۱۰٪ در loyalty قرار می‌گیرند. در hybrid، مشتری متوسط سالانه ۲ تا ۲٫۵ بار خرید می‌کند. هیچ حالتی ذاتاً بد نیست؛ خطر در این است که مدیر حالت واقعی را نشناسد و مشتری را به رفتاری وادار کند که گرایش ندارد (pp. 73–74).

تغییر repurchase سالانه معمولاً سخت است؛ Hillstrom می‌گوید با بهترین تلاش‌ها جابه‌جایی بیش از ۱۰٪ دشوار است و نرخ ۳۰٪ ممکن است بین ۲۷ و ۳۳٪ نوسان کند. برای کسب‌وکار فصلی در acquisition، ساختن awareness در طول سال برای جذب مشتری در ماه‌های پرخرید بهتر از وادارکردن مشتری قدیمی به خرید خارج فصل است (p. 74).

> **Try it:** [حالت فروشگاه از روی خرید دوباره](../widgets/08-ecommerce-mode.html) — نرخ سالانه یا نودروزه را تغییر دهید و ببینید فروشگاه در کدام حالت می‌نشیند و نوسان ده‌درصدی آن را از مرز رد می‌کند یا نه (pp. 73–74).

> **In practice:** cohort مشتریان اولین خرید را بسازید و repurchase را در پنجره‌ی ۹۰روزه و یک‌ساله جدا گزارش کنید. پیش از انتخاب OMTM، حالت acquisition یا hybrid یا loyalty را از همین cohortها بفهمید؛ loyalty program پیش‌فرض همه‌ی فروشگاه‌ها نیست.
>
> **Your turn:** فروشگاهی با repurchase سالانه‌ی ۲۵٪ باید بیشتر روی loyalty program یا acquisition ارزان و referral سرمایه‌گذاری کند؟
>
> *Answer:* در حالت acquisition است؛ خدمت و کالا را بهبود می‌دهد، اما تمرکز اصلی روی مشتری تازه و referral باقی می‌ماند (pp. 73–74).

### قیمت و معادله‌ی درآمد

قیمت به‌خصوص در حالت acquisition حیاتی است، چون شاید فقط یک فرصت برای گرفتن درآمد از مشتری باشد. مطالعه‌ی McKinsey در ۱۹۹۲ اثر بهبود قیمت بر سود عملیاتی را بزرگ‌تر از بهبود هزینه‌ی متغیر و حجم و هزینه‌ی ثابت نشان داد؛ مطالعه‌ی ۲۰۰۳ نیز اثر کوچک‌تر ولی همچنان برتری قیمت را تأیید کرد (p. 75).

![مقایسه‌ی اثر بهبود قیمت و هزینه‌ی متغیر و حجم و هزینه‌ی ثابت بر سود عملیاتی](../figures/08-01.png)

*Figure 8-1 (p. 75): در مطالعه‌ی ۱۹۹۲، بهبود قیمت با ۱۱٫۱٪ اثر بر سود عملیاتی از گزینه‌های دیگر جلوتر است.*

مثال عملی کتاب فروشگاه کالای لوکس با پیشنهاد اختصاصی برای مشترکان است. بازدیدکننده می‌تواند کالا ببیند، اما برای سبد و سفارش باید ثبت‌نام کند و email روزانه بپذیرد؛ اشتراک اجتماعی نیز ممکن است. این مثال فهرست metricهای کلیدی را می‌سازد (pp. 75–76).

| metric | پرسش پاسخ‌داده‌شده |
|---|---|
| Conversion rate | چه سهمی از بازدیدکننده‌ها خرید می‌کنند؟ |
| Purchases per year | هر مشتری چند بار در سال خرید می‌کند؟ |
| Average shopping cart size | در هر خرید چه مبلغی خرج می‌شود؟ |
| Abandonment | چه سهمی فرایند خرید را نیمه‌کاره رها می‌کنند؟ |
| CAC | جذب یک خریدار چقدر هزینه دارد؟ |
| Revenue per customer | ارزش طول عمر هر مشتری چقدر است؟ |
| Keywords و search terms | کدام عبارت ترافیک و درآمد می‌آورد و کدام جست‌وجو نتیجه ندارد؟ |
| Recommendation effectiveness | پیشنهاد چقدار به سبد و درآمد اضافه می‌کند؟ |
| Virality | هر بازدیدکننده چقدر word-of-mouth و اشتراک می‌سازد؟ |
| Mailing list effectiveness | email چقدر click و بازگشت و خرید می‌سازد؟ |

### بررسی conversion و تکرار و اندازه‌ی سبد

نرخ conversion ساده و مناسب آزمایش است و باید بر اساس demographic و copy و referral و سایر segmentها برش بخورد. در آغاز ممکن است از درآمد کل مهم‌تر باشد، چون ثابت می‌کند کسی واقعاً خرید می‌کند و email او و داده‌ی خریدش را به دست می‌دهد. با این حال conversion به حالت loyalty یا acquisition وابسته است و همه‌ی داستان را نمی‌گوید (p. 77).

فروشگاه تابوت و فروشگاه مواد غذایی frequency ذاتاً متفاوت دارند. repurchase نودروزه leading indicator حالت کسب‌وکار است، نه نمره‌ی خوب و بد. اندازه‌ی سبد نیز نیم دیگر معادله است: یک campaign ممکن است خریدار بیشتر و campaign دیگر خریدار کمتر با خرج بیشتر بیاورد. درآمد کل باید با روش acquisition و در نهایت profit مقایسه شود؛ Bill D’Alessandro افزایش اندازه‌ی سبد را با CAC تقریباً ثابت، راه گسترش margin می‌داند (p. 77).

نرخ abandonment را باید در هر مرحله سنجید: مرور سبد، shipping، billing و گاهی پرداخت در سایت شخص سوم. گزارش کلی مکان گلوگاه را پنهان می‌کند؛ حتی یک field خاص می‌تواند خریدار را منصرف کند. CAC نیز باید برای تبلیغ و social و mailing list و affiliate جمع و به کانال نسبت داده شود (p. 78).

معیار revenue per customer یا lifetime value در هر حالت مهم است. حتی وقتی وفاداری طبیعی نیست، با conversion و سبد و abandonment می‌توان ارزش هر مشتری را زیاد کرد. کتاب آن را metric ترکیبی مناسب برای سلامت کلی e-commerce می‌داند (p. 78).

> **In practice:** در مدل Gold، revenue per visitor و revenue per customer را کنار conversion نگه دارید و margin و CAC را بر اساس کانال و cohort وصل کنید. abandonment مرحله‌به‌مرحله در event model بماند تا به‌جای گزارش یک نرخ کلی، field یا مرحله‌ی آسیب‌زننده مشخص شود.
>
> **Your turn:** اگر conversion بالا برود ولی اندازه‌ی سبد آن‌قدر افت کند که درآمد هر بازدید کم شود، آزمایش موفق است؟
>
> *Answer:* نه بر اساس هدف درآمد؛ باید revenue per visitor و profit را مبنا قرار داد، نه conversion تنها (pp. 77–79).

#### مطالعه‌ی موردی WineExpress

فروشگاه WineExpress صفحه‌ی پرترافیک «Wine of the Day» را با WiderFunnel و سه طرح متفاوت A/B test کرد. این صفحه از قبل conversion خوبی داشت، اما تیم نگران بود optimizeکردن تراکنش، اندازه‌ی سفارش و در نهایت درآمد را کم کند (p. 79).

طرح برنده ۴۱٪ revenue per visitor را افزایش داد. conversion نیز بالا رفت، اما موفقیت اصلی خرید محصول بیشتر بود. قراردادن ویدئو بالای صفحه و eyeflow روشن‌تر با عنصر حواس‌پرت‌کننده‌ی کمتر از دلایل موفقیت گزارش شد. درس کتاب این است که conversion بالا خوب است، اما revenue per visitor یا CLV محرک واقعی مدل کسب‌وکارند (pp. 79–82).

### بررسی search و recommendation و virality و email

هر دو نوع search، بیرونی و درون‌سایتی، مهم‌اند. در paid search باید keyword با هزینه‌ی مناسب و ترافیک کافی پیدا شود؛ در unpaid search، محتوا و copy بر اساس واژه‌های مشتری پولی رتبه می‌سازند. جست‌وجوی بدون نتیجه یا بازگشت فوری به نتایج نشانه‌ی نبود کالاست و تمرکز جست‌وجوها روی یک دسته می‌تواند positioning یا صفحه‌ی اصلی را تغییر دهد. به گفته‌ی Jason Billingsley از Elastic Path، ابزار search درون سایت معمولاً ۵ تا ۱۵٪ navigation را تشکیل می‌دهد، هرچند عدد به صنعت و سایت وابسته است (p. 82).

سیستم recommendation ممکن است از خرید قبلی یا geography یا referral یا رفتار click و machine learning استفاده کند. معیار نهایی، درآمد اضافی ناشی از پیشنهاد است؛ acceptance باید به سبد و فروش وصل شود. virality نیز ترافیک ارزان با CAC پایین و توصیه‌ی ضمنی از شخص مورداعتماد می‌آورد (p. 83).

کانال email با وجود فضای mobile همچنان ابزار retention است، اما هر پیام باید از موانع زیادی عبور کند. click-through ساده برابر بازدید ناشی از campaign تقسیم بر پیام ارسال‌شده است؛ تحلیل کامل‌تر تحویل‌نشدن و بازنشدن و click و نتیجه‌ی نهایی را تفکیک می‌کند. contribution campaign برابر درآمد افزوده، منهای هزینه‌ی campaign و زیان unsubscribe است (p. 84).

![مسیر لیست email تا تحویل و بازشدن و click و تکمیل هدف](../figures/08-04.png)

*Figure 8-4 (p. 84): پیش از click، آدرس و reputation و محتوای پیام و blacklist و بازنشدن و opt-out هر کدام بخشی از لیست را حذف می‌کنند.*

> **In practice:** رویدادهای ارسال و bounce و open و click و خرید و unsubscribe را با campaign ID به هم وصل کنید. در گزارش contribution، هزینه‌ی ارسال و ارزش ازدست‌رفته‌ی unsubscribe را نیز بیاورید؛ click بالا ممکن است سودآور نباشد.
>
> **Your turn:** چرا تقسیم click بر delivered کافی نیست؟
>
> *Answer:* هدف نهایی مثل خرید و اثر unsubscribe هنوز روشن نیست؛ campaign contribution باید درآمد و هزینه و زیان خروج را با هم بسنجد (p. 84).

### عملیات و تصویر کامل کسب‌وکار

هزینه‌ی shipping بالا conversion را کم می‌کند و delivery به‌موقع رضایت و خرید بعدی را زیاد می‌کند. زمان shipping به logistics وابسته است و بهینه‌سازی fulfillment می‌تواند مزیت رقابتی برای مشتریانی بسازد که سرعت و کیفیت را به ارزان‌ترین قیمت ترجیح می‌دهند (p. 85).

نبود stock فروش را کم می‌کند. کتاب پیشنهاد می‌کند کالای ناموجود در فهرست و category و search پایین‌تر بیاید. همچنین سهم دسته‌ها از inventory باید با سهمشان از فروش مقایسه شود؛ انبار ممکن است پر از کالای کم‌فروش و خالی از کالای پرفروش باشد (p. 85).

![چرخه‌ی مشتری e-commerce از acquisition تا بازدید و خرید و delivery و بازگشت یا اشتراک](../figures/08-05.png)

*Figure 8-5 (p. 86): مسیر خرید شامل bounce و abandonment و logistics و loyalty و sharing است، نه فقط conversion funnel.*

در subscription ecommerce، صورتحساب منظم churn را روشن‌تر ولی ناگهانی‌تر می‌کند: درآمد با cancel یا عدم تمدید قطع می‌شود. expiration کارت پرداخت نیز metric جدا می‌خواهد؛ نرخ expiration و اثر campaign تمدید و عوامل renewal باید سنجیده شوند، چون با رشد مشتری وفادار، درآمد renewal سهم بزرگی از کل می‌شود (p. 87).

## بده‌بستان‌ها در یک نگاه

| انتخاب | فایده | ریسک |
|---|---|---|
| optimizeکردن conversion | آزمون ساده و اثبات خرید | افت سبد یا margin و درآمد هر بازدید |
| تمرکز بر loyalty | افزایش frequency و CLV | هدرهزینه در کسب‌وکار acquisition |
| تمرکز بر acquisition | هماهنگی با خرید کم‌تکرار | وابستگی به CAC و منابع تازه |
| recommendation | افزایش سبد و درآمد | پیچیدگی مدل و attribution اثر |
| email campaign | بازگشت و retention مستقیم | unsubscribe و آسیب بیشتر از سود |
| تخفیف یا سرعت shipping | conversion و رضایت بیشتر | فشار بر margin و logistics |
| subscription | درآمد recurring و churn روشن | قطع ناگهانی درآمد و payment expiration |

## فراتر از کتاب

- **نکته‌ی تفسیری vault:** در کنار revenue per customer، contribution margin per customer را نیز به کانال و shipping و support وصل کنید تا رشد درآمد، زیان پنهان عملیاتی نسازد. این جدول تفسیری vault است، نه metric جداگانه‌ی کتاب.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۵](05-analytics-frameworks.md) Long Funnel و Pirate Metrics را پایه‌گذاری می‌کند؛ [فصل ۹](09-model-two-software-as-a-service-saas.md) churn و subscription را ادامه می‌دهد؛ [فصل ۱۲](12-model-five-user-generated-content.md) نقش review و UGC را بررسی می‌کند؛ [فصل ۲۱](21-am-i-good-enough.md) benchmarkهای conversion و abandonment را می‌آورد.
- **Run it:** [حالت e-commerce از روی نرخ خرید دوباره](../lab/08-repurchase-mode/README.md)؛ سه فروشگاه ساختگی، نرخ سالانه و نودروزه را از لاگ سفارش حساب می‌کند و نشان می‌دهد مخرج نادرست فروشگاه در حال رشد را کم‌وفاتر نشان می‌دهد (pp. 72–74).

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault‌اند و از یادداشت‌های بالا ساخته شده‌اند.*

1. **نرخ خرید دوباره‌ی سالانه‌ی ۵۰٪ چه حالتی را نشان می‌دهد؟**
   - [ ] Acquisition
   - [x] Hybrid
   - [ ] Loyalty

   *Answer:* بازه‌ی ۴۰ تا ۶۰٪ hybrid است و تیم باید acquisition و frequency را با هم بهبود دهد (p. 73).

2. **چرا conversion بالا ممکن است موفقیت کافی نباشد؟**

   *Answer:* اندازه‌ی سبد و margin و revenue per visitor ممکن است افت کنند؛ WineExpress موفقیت اصلی را در رشد ۴۱٪ درآمد هر بازدید دید (pp. 77–82).

3. **کدام metric گلوگاه دقیق فرایند خرید را نشان می‌دهد؟**

   *Answer:* abandonment مرحله‌به‌مرحله، از سبد تا shipping و billing و پرداخت شخص سوم، به‌جای فقط نرخ کلی (p. 78).

4. **سهم هر کمپین email چگونه دیده می‌شود؟**

   *Answer:* درآمد افزوده‌ی campaign منهای هزینه‌ی آن و زیان unsubscribe؛ click فقط یک حلقه از زنجیره است (p. 84).

5. **فروشگاه اشتراکی چه دو متریک تازه‌ای را مهم می‌کند؟**

   *Answer:* churn و renewal، به‌همراه payment expiration و اثربخشی campaign تمدید؛ درآمد مشتری با عدم تمدید ناگهان قطع می‌شود (p. 87).

6. **موجودی کالا چطور به analytics مربوط می‌شود؟**

   *Answer:* کالای ناموجود فروش را کم می‌کند و سهم هر دسته از inventory باید با سهمش از فروش مقایسه شود تا انبار از کالای کم‌فروش پر و از کالای پرفروش خالی نماند (p. 85).

7. **فروشگاه تشک شما ۸٪ خرید دوباره در ۹۰ روز دارد و تیم بودجه‌اش را در برنامه‌ی وفاداری گذاشته است. نظر شما؟**

   *Answer:* با ۱ تا ۱۵٪ خرید دوباره در ۹۰ روز در حالت acquisition هستید (pp. 73–74). بودجه را بیشتر روی جذب ارزان و ارزش خرید اول بگذارید؛ معنی این عدد «وفاداری را درست کنید» نیست.
