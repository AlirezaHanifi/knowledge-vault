---
book: lean-analytics
chapter: 23
title: "SaaS: Lines in the Sand"
pages: "299–308"
translated_title: "خط پایه‌های SaaS"
lang: fa
---

# فصل ۲۳: خط پایه‌های SaaS

[فصل ۲۲: خط پایه‌های e-commerce →](22-e-commerce-lines-in-the-sand.md) · [کتاب](../README.md) · [فصل ۲۴: خط پایه‌های free mobile app ←](24-free-mobile-app-lines-in-the-sand.md)

## خلاصه

گرفتن credit card در شروع trial، تعداد ثبت‌نام و کیفیت ارزیابی را هم‌زمان تغییر می‌دهد. داده‌های Totango نشان می‌دهد حذف paywall همراه با شناسایی serious evaluator می‌تواند نتیجه‌ی بهتری از دو حالت ساده بدهد. freemium فقط وقتی پایدار است که marginal cost و acquisition و مسیر upgrade منطقی باشند. upsell می‌تواند churn را جبران کند، اما paid churn و engagement باید در سطح مشتری و cohort دیده شوند؛ برای scale، ابتدا churn زیر ۵٪ و سپس مسیر به حدود ۲٪ لازم است.

## نکته‌های کلیدی

- **گرفتن credit card مسیر funnel را تغییر می‌دهد**: با paywall حدود ۲٪ trial و ۵۰٪ conversion، بدون آن حدود ۱۰٪ trial و ۱۵٪ conversion در مثال کتاب دیده می‌شود (pp. 299–300).
- **تفکیک segment evaluator از paywall مؤثرتر است**: تشخیص serious و casual و curious از روی behavior اجازه می‌دهد منابع sales هدفمند شوند (pp. 300–301).
- **مدل freemium رایگانِ بی‌هزینه نیست**: marginal cost پایین، انتشار، سادگی و افزایش ارزش با استفاده از شرایط موفقیت آن‌اند (pp. 302–304).
- **فروش upsell بخشی از سلامت SaaS است**: هدف کتاب رشد سالانه‌ی ۲۰٪ درآمد مشتری و upgrade ماهانه‌ی حدود ۲٪ مشترک paid است (pp. 304–305).
- **نرخ churn باید پیش از scale پایین بیاید**: بهترین SaaSها حدود ۱٫۵ تا ۳٪ ماهانه‌اند و باید مسیر روشن به زیر ۲٪ وجود داشته باشد (pp. 305، 308).

## فهرست بخش‌ها

*از عنوان‌های خود متن کتاب؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش paid enrollment — pp. 299–301
- بخش freemium در برابر paid — pp. 302–304
- بخش upselling و رشد revenue — pp. 304–305
- بخش churn — pp. 305–306 و ۳۰۸
- مطالعه‌ی موردی OfficeDrop — pp. 306–308

## یادداشت‌ها

### بررسی credit card و کیفیت evaluator

گرفتن credit card هنگام signup تعداد trial را کم و conversion به paid را زیاد می‌کند. در جدول خلاصه‌ی کتاب، با paywall دو درصد تلاش می‌کنند و نیمی subscriber می‌شوند؛ بدون paywall ده درصد تلاش می‌کنند و ۱۵٪ مشترک می‌شوند. churn در اولین دوره‌ی پرداخت نیز ممکن است به‌ترتیب تا ۴۰٪ و ۲۰٪ باشد، به‌ویژه اگر صورتحساب غافلگیرکننده باشد (pp. 299–300).

در مثال پنج هزار serious evaluator، حالت paywall به ۳۰ مشتری باقی‌مانده و حالت بدون آن به ۶۰ مشتری می‌رسد. حالت سوم، بدون paywall و با marketing متناسب با serious user، با conversion بالاتر به ۱۰۰ مشتری می‌رسد. پیام اصلی این است که رفتار کاربر برای segmentation و فروش هدفمند بهتر از یک مانع یکسان برای همه است (pp. 300–301).

| رویکرد | trial از ۵۰۰۰ evaluator | مشتری باقی‌مانده در مثال |
|---|---:|---:|
| credit card از ابتدا | ۱۰۰ | ۳۰ |
| بدون credit card | ۵۰۰ | ۶۰ |
| بدون card و تمرکز بر serious user | ۵۰۰ | ۱۰۰ |

> **In practice:** مرحله‌های visit و trial و activation و paid و اولین صورتحساب و churn را به‌صورت funnel ذخیره کنید. serious evaluator را با رفتار تعریف کنید، نه حدس؛ نرخ هر مرحله را بر اساس cohort و channel مقایسه کنید.
>
> **Your turn:** چرا نرخ signup پایین با credit card لزوماً بد نیست؟
>
> *Answer:* ممکن است کیفیت evaluator بالاتر باشد، اما باید end-to-end paid retention و هزینه‌ی sales را مقایسه کرد؛ هیچ مرحله‌ای به‌تنهایی برنده را تعیین نمی‌کند (pp. 299–301).

### بررسی freemium و paid

مدل freemium می‌تواند adoption و attention بسازد، ولی بسیاری از محصولات با دادن ارزش رایگان از بین می‌روند. نمونه‌ی Chargify نشان می‌دهد حرکت به paid می‌تواند مدل را نجات دهد. در Evernote کمتر از ۱٪ کاربران ماه اول upgrade می‌کنند، ولی این نسبت پس از دو سال به ۱۲٪ می‌رسد؛ الگوی smile graph به backlog کاربر و monetization دیرهنگام اشاره دارد (pp. 302–303).

شرایط مناسب freemium عبارت‌اند از marginal cost پایین، marketing ارزان یا ذاتی، محصول ساده، منطقی‌بودن رایگان‌بودن، افزایش ارزش با استفاده و viral coefficient خوب. در غیر این صورت کاربر رایگان می‌تواند هزینه‌ی انباشته بسازد (pp. 303–304).

### بررسی upselling و negative churn

در SaaSهای برتر، revenue per customer سالانه حدود ۲۰٪ رشد می‌کند؛ این رشد از seat بیشتر، گسترش در سازمان و tier بالاتر می‌آید. در نمونه‌ی Patrick Campbell ماهانه ۰٫۶٪ free user به paid و ۲٫۳٪ مشترک به tier بالاتر می‌روند. اگر expansion و upsell و cross-sell از revenue ازدست‌رفته‌ی churn بیشتر شود، negative churn رخ می‌دهد (pp. 303–305).

### بررسی churn و OfficeDrop

بهترین محصولات SaaS در روایت کتاب churn ماهانه‌ی ۱٫۵ تا ۳٪ دارند. قبل از scale باید زیر ۵٪ بود و برای رشد بزرگ مسیر به زیر ۲٪ دیده شود. switching cost و lock-in می‌توانند churn را کم کنند، اما incentive برای ماندن باید با CAC مشتری جایگزین مقایسه شود و ممکن است رفتار تهدید به خروج را تشویق کند (pp. 305، 308).

شرکت OfficeDrop مهم‌ترین metric خود را paid churn تعریف می‌کند: مشتریانی که downgrade یا cancel می‌کنند تقسیم بر مشتریان paid در ابتدای ماه. هدف زیر ۴٪ و نتیجه‌ی گزارش‌شده حدود ۲٪ است. تیم برخلاف فرض اولیه درباره‌ی browser، با ساختن desktop scanner و app موبایل engagement بیشتر و churn کمتر دید (pp. 306–308).

![رشد مشتری OfficeDrop پس از عرضه‌ی clientهای desktop و mobile](../figures/23-02.png)

*Figure 23-2 (p. 307): شتاب رشد از میانه‌ی ۲۰۱۱ آشکار می‌شود؛ تغییر product surface فرض قبلی درباره‌ی استفاده را به آزمون گذاشت.*

## بده‌بستان‌ها در یک نگاه

> **Vault note:** این جدول جمع‌بندی vault است؛ همه‌ی فایده‌ها و ریسک‌های آن متن کتاب نیستند.

| انتخاب | فایده | ریسک |
|---|---|---|
| credit card در signup | evaluator جدی‌تر | افت trial و رد مشتری مردد |
| trial آزاد | funnel بزرگ‌تر | curious user و هزینه‌ی sales |
| freemium | adoption و انتشار | هزینه‌ی free user و upgrade دیرهنگام |
| upsell | رشد درآمد مشتری فعلی | tier پیچیده و فشار فروش |
| incentive برای ماندن | کاهش churn کوتاه‌مدت | تهدید به خروج برای تخفیف |
| client اختصاصی | engagement عمیق‌تر | هزینه‌ی توسعه در چند platform |

## فراتر از کتاب

- **نکته‌ی تفسیری vault:** paid churn و revenue churn را از هم جدا کنید. خروج چند مشتری کوچک با از دست رفتن یک مشتری بزرگ یکسان نیست و downgrade نیز باید در هر دو view دیده شود.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۹](09-model-two-software-as-a-service-saas.md) مدل را معرفی می‌کند؛ [فصل ۱۶](16-stage-two-stickiness.md) activation و retention را توضیح می‌دهد؛ [فصل ۱۸](18-stage-four-revenue.md) CLV و CAC و payback را اضافه می‌کند؛ [فصل ۲۹](29-selling-into-enterprise-markets.md) SaaS سازمانی را بررسی می‌کند.

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault‌اند و از یادداشت‌های بالا ساخته شده‌اند.*

1. **چرا end-to-end conversion مهم‌تر از trial signup است؟**

   *Answer:* paywall ممکن است trial را کم ولی conversion را زیاد کند؛ نتیجه باید با مشتری paid باقی‌مانده پس از اولین billing سنجیده شود (pp. 299–301).

2. **در مثال Totango کدام رویکرد بیشترین مشتری باقی‌مانده داشت؟**
   - [ ] راه trial با credit card اجباری برای همه‌ی ثبت‌نام‌ها
   - [x] راه trial بدون card با marketing برای serious evaluator
   - [ ] راه trial بدون card با یک پیام یکسان برای همه‌ی کاربران

   *Answer:* رویکرد سوم در مثال به ۱۰۰ مشتری رسید، در برابر ۳۰ و ۶۰ مشتری در دو funnel ساده (pp. 300–301).

3. **سه شرط freemium پایدار را نام ببرید.**

   *Answer:* marginal cost پایین، acquisition ارزان یا ذاتی، محصول ساده، افزایش ارزش با استفاده و viral coefficient خوب از این شرایط‌اند (pp. 303–304).

4. **چه وضعی را negative churn می‌نامند؟**

   *Answer:* وقتی expansion و upsell و cross-sell مشتری فعلی از revenue ازدست‌رفته‌ی churn بیشتر شود (p. 303).

5. **شرکت OfficeDrop چه چیزی را OMTM قرار داد؟**

   *Answer:* paid churn؛ یعنی downgrade یا cancel مشتری paid نسبت به مشتریان قابل churn در ابتدای ماه (p. 306).

6. **از هر ۱۰۰۰ بازدیدکننده، با گرفتن کارت اعتباری در شروع چند نفر مشتری پولی می‌شوند و بدون آن چند نفر؟ با نسبت‌های مثال کتاب حساب کنید. آیا همین برای تصمیم کافی است؟**

   *Answer:* با کارت: ۲۰ trial و ۱۰ مشتری. بدون کارت: ۱۰۰ trial و ۱۵ مشتری (pp. 299–300). کافی نیست: باید دید این مشتری‌ها چقدر می‌مانند و پشتیبانی از trialهای بیشتر چقدر خرج دارد.
