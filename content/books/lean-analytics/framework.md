---
book: lean-analytics
title: "چارچوب کتاب: از درد واقعی تا رشد قابل ادامه"
lang: fa
post_map: "نقشه‌ی فصل‌ها"
---

# چارچوب کتاب: از درد واقعی تا رشد قابل ادامه

[کتاب](README.md) · [فصل ۱ ←](chapters/01-were-all-liars.md)

این صفحه **سنتز خود vault** است، نه بخشی از کتاب. کتاب ۳۱ فصل دارد و از انتخاب metric صادقانه به مدل و مرحله و خط پایه و اجرای سازمانی می‌رسد؛ این‌جا فصل‌ها در یک ساختار مشترک می‌نشینند تا مسیر یادگیری و جای هر مدل و تصمیم روشن شود.

چارچوب سه لایه دارد. **نقشه‌ی کتاب** چهار بخش و سلسله‌مراتب مسئله، راه‌حل، رشد و سازمان را نشان می‌دهد. **پنج اصل** نگاه لازم برای انتخاب و تفسیر metric را می‌سازند. **راهنمای تصمیم و stack** می‌گوید در هر موقعیت کدام فصل را بخوانید و evidence چگونه به کار روزمره‌ی تیم داده وصل می‌شود. همه‌ی ادعاها به فصل‌ها پیوند دارند و نام‌گذاری مسیرها خوانش vault است.

## تصویر کل

### کل کتاب در سه جمله

خوانش vault از کتاب، پیش از هر جزئی:

1. **یک metric خوب ابزار تصمیم است، نه تزئین گزارش.** عدد باید قابل فهم و مقایسه و action-oriented باشد و OMTM باید ریسک مرحله‌ی فعلی را هدف بگیرد ([۲](chapters/02-how-to-keep-score.md)، [۶](chapters/06-the-discipline-of-one-metric-that-matters.md)).
2. **مدل کسب‌وکار و مرحله، معنای همان عدد را عوض می‌کنند.** conversion و retention و churn و revenue باید در funnel مدل و گیت یادگیری مناسب خوانده شوند ([۷](chapters/07-what-business-are-you-in.md)، [۱۴](chapters/14-what-stage-are-you-at.md)، [۲۰](chapters/20-model-stage-drives-the-metric-you-track.md)).
3. **رشد پایدار از evidence انباشته می‌آید، نه بهینه‌سازی کورکورانه.** خط پایه و cohort و diminishing returns و فرهنگ شفاف، تصمیم ادامه یا pivot یا scale را هدایت می‌کنند ([۲۱](chapters/21-am-i-good-enough.md)، [۲۸](chapters/28-what-to-do-when-you-dont-have-a-baseline.md)، [۳۱](chapters/31-conclusion-beyond-startups.md)).

### از کل به جزء

این نقشه از دور به نزدیک خوانده می‌شود و هر سطح همان مسئله را با بزرگ‌نمایی بیشتر نشان می‌دهد:

```mermaid
flowchart TD
    Z1["سطح ۱، کل: چهار بخش از صداقت تا اجرا"] --> Z2["سطح ۲، نگاه: پنج اصل برای انتخاب metric"]
    Z2 --> Z3["سطح ۳، تصمیم: از موقعیت به فصل و دام‌ها"]
    Z3 --> Z4["سطح ۴، کار: evidence در stack تیم داده"]
    Z4 --> Z5["سطح ۵، جزء: هر ۳۱ فصل و نقشش"]
```

## نقشه‌ی کتاب

### چهار بخش و یک نردبان یادگیری

*سطح ۱ از ۵: کل.*

کتاب اول ذهنیت می‌سازد، بعد مدل و مرحله را برای انتخاب metric ترکیب می‌کند، سپس خط پایه را اضافه می‌کند و در آخر روش را به فروش سازمانی و نوآوری درون سازمان می‌برد. مسیر اصلی از شناخت ریسک به کاهش قابل سنجش آن است ([۱](chapters/01-were-all-liars.md)، [۲۰](chapters/20-model-stage-drives-the-metric-you-track.md)، [۲۹](chapters/29-selling-into-enterprise-markets.md)–[۳۱](chapters/31-conclusion-beyond-startups.md)).

```mermaid
flowchart TD
    A["صداقت تحلیلی<br/>فصل ۱ تا ۴"] --> B["انتخاب metric<br/>چارچوب، مدل، مرحله<br/>فصل ۵ تا ۲۰"]
    B --> C["داوری نتیجه<br/>benchmark و baseline<br/>فصل ۲۱ تا ۲۸"]
    C --> D["اجرای سازمانی<br/>enterprise و intrapreneur<br/>فصل ۲۹ تا ۳۱"]
    M["شش business model<br/>فصل ۷ تا ۱۳"] --> B
    S["پنج مرحله<br/>فصل ۱۴ تا ۱۹"] --> B
```

### لایه‌ها و پرسش‌هایشان

| لایه | پرسش اصلی | ابزارها | فصل‌ها |
|---|---|---|---|
| صداقت تحلیلی | آیا عدد به تصمیم وصل است یا خودفریبی؟ | metric خوب، cohort، data-informed | [۱](chapters/01-were-all-liars.md)–[۴](chapters/04-data-driven-versus-data-informed.md) |
| انتخاب تمرکز | اکنون کدام ریسک مهم‌تر است؟ | چارچوب، business model، OMTM، پنج مرحله | [۵](chapters/05-analytics-frameworks.md)–[۲۰](chapters/20-model-stage-drives-the-metric-you-track.md) |
| داوری و economics | عدد فعلی برای این مدل کافی است؟ | benchmark، funnel، CLV و CAC، baseline داخلی | [۲۱](chapters/21-am-i-good-enough.md)–[۲۸](chapters/28-what-to-do-when-you-dont-have-a-baseline.md) |
| اجرا و سازمان | روش در enterprise و سازمان موجود چگونه کار می‌کند؟ | sales pipeline، sponsor، BCG، فرهنگ شفاف | [۲۹](chapters/29-selling-into-enterprise-markets.md)–[۳۱](chapters/31-conclusion-beyond-startups.md) |

## پنج اصل

*سطح ۲ از ۵: نگاه.*

هر اصل با یک زنجیره‌ی چهارتایی خوانده می‌شود: **دام** رایج، **اصل** مقابل، **ابزار** عملی و **نتیجه‌ی** مورد انتظار.

```mermaid
flowchart TD
    T["دام: عدد یا روش نامناسب برای مسئله"] --> M["اصل: حرکت فکری اصلاح‌کننده"]
    M --> X["ابزار: metric و آزمایش و segmentation"]
    X --> R["نتیجه: تصمیم بهتر در مرحله‌ی فعلی"]
```

### اصل ۱: عدد را به تصمیم وصل کن

```mermaid
flowchart TD
    A1["دام: vanity metric و داشبورد شلوغ"] --> B1["اصل: metric باید action را عوض کند"]
    B1 --> C1["ابزار: نسبت، cohort، OMTM و خط پایه"]
    C1 --> D1["نتیجه: تمرکز و مسئولیت روشن"]
```

- **مقایسه‌پذیری و نسبت‌بودن، metric را قابل استفاده می‌کنند** و growth خام بدون denominator می‌تواند گمراه کند ([۲](chapters/02-how-to-keep-score.md)).
- **انتخاب OMTM برای bottleneck فعلی انجام می‌شود** و metricهای دیگر نقش guardrail یا تشخیص دارند ([۶](chapters/06-the-discipline-of-one-metric-that-matters.md)، [۲۰](chapters/20-model-stage-drives-the-metric-you-track.md)).
- **خط پایه باید پیش از نتیجه توافق شود** تا عدد پس از آزمایش به سمت توجیه حرکت نکند ([۲۱](chapters/21-am-i-good-enough.md)، [۲۸](chapters/28-what-to-do-when-you-dont-have-a-baseline.md)).

### اصل ۲: مدل و مرحله را پیش از benchmark بشناس

```mermaid
flowchart TD
    A2["دام: کپی‌کردن KPI از محصول دیگر"] --> B2["اصل: مدل و مرحله معنای metric را می‌سازند"]
    B2 --> C2["ابزار: funnel مدل، گیت مرحله، segment"]
    C2 --> D2["نتیجه: انتظار واقع‌بینانه و تصمیم متناسب"]
```

- **هر business model زنجیره‌ی ارزش متفاوتی دارد** و conversion در e-commerce با liquidity در marketplace یا engagement در media یکی نیست ([۸](chapters/08-model-one-e-commerce.md)، [۱۱](chapters/11-model-four-media-site.md)، [۱۳](chapters/13-model-six-two-sided-marketplaces.md)).
- **مرحله مشخص می‌کند چه چیزی هنوز اثبات نشده**؛ acquisition پیش از stickiness می‌تواند نشت را بزرگ‌تر کند ([۱۴](chapters/14-what-stage-are-you-at.md)، [۱۶](chapters/16-stage-two-stickiness.md)).
- **یک benchmark بدون device و channel و intent و cohort ناقص است**، مخصوصاً در e-commerce و mobile و media ([۲۲](chapters/22-e-commerce-lines-in-the-sand.md)–[۲۵](chapters/25-media-site-lines-in-the-sand.md)).

### اصل ۳: ریسک را با کوچک‌ترین evidence کاهش بده

```mermaid
flowchart TD
    A3["دام: ساختن محصول کامل پیش از کشف درد"] --> B3["اصل: ریسکی‌ترین فرض را اول بآزما"]
    B3 --> C3["ابزار: مصاحبه، smoke test، MVP و proxy"]
    C3 --> D3["نتیجه: یادگیری ارزان‌تر و pivot آگاهانه"]
```

- **علاقه‌ی کلامی جای رفتار و commitment را نمی‌گیرد** و تلاش فعلی برای حل مسئله evidence قوی‌تری است ([۱](chapters/01-were-all-liars.md)، [۱۵](chapters/15-stage-one-empathy.md)).
- **یک MVP باید ارزش و ریسک مرحله را آزمایش کند**، نه فقط کوچک یا سریع باشد ([۱۵](chapters/15-stage-one-empathy.md)).
- **یک pivot می‌تواند بازار یا surface را عوض کند**؛ Parse.ly و OfficeDrop تغییر را پس از evidence انجام دادند ([۱۸](chapters/18-stage-four-revenue.md)، [۲۳](chapters/23-saas-lines-in-the-sand.md)).

### اصل ۴: رشد را با economics و کیفیت cohort بسنج

```mermaid
flowchart TD
    A4["دام: signup و GMV و revenue بیشتر به هر قیمت"] --> B4["اصل: رشد باید پایدار و قابل بازگشت باشد"]
    B4 --> C4["ابزار: retention، CLV، CAC، churn و payback"]
    C4 --> D4["نتیجه: scale بدون انباشت زیان پنهان"]
```

- **سازوکار viral growth باید به کاربر فعال و CAC مؤثر وصل شود**، نه فقط invitation ارسال‌شده ([۱۷](chapters/17-stage-three-virality.md)، [۲۱](chapters/21-am-i-good-enough.md)).
- **جریان revenue باید margin و payback و cash flow را پوشش دهد** و CLV بزرگ‌تر از CAC به‌تنهایی کافی نیست ([۱۸](chapters/18-stage-four-revenue.md)).
- **هر channel و region تازه cohort تازه می‌سازند** و نباید با evidence بازار قبلی بدون آزمون scale شوند ([۱۹](chapters/19-stage-five-scale.md)، [۲۹](chapters/29-selling-into-enterprise-markets.md)).

### اصل ۵: یادگیری را به فرهنگ سازمان تبدیل کن

```mermaid
flowchart TD
    A5["دام: data به‌عنوان ابزار اثبات نظر مدیر"] --> B5["اصل: evidence و uncertainty را شفاف کن"]
    B5 --> C5["ابزار: sponsor، هدف مشترک، experiment و handoff"]
    C5 --> D5["نتیجه: تصمیم قابل تکرار و continuous learning"]
```

- **رویکرد data-informed قضاوت و intuition را حذف نمی‌کند**، بلکه فرض را به آزمون می‌گذارد ([۴](chapters/04-data-driven-versus-data-informed.md)، [۳۱](chapters/31-conclusion-beyond-startups.md)).
- **در سازمان بزرگ buy-in پیش از empathy می‌آید** و MVP باید compliance و channel conflict و handoff را ببیند ([۳۰](chapters/30-lean-from-within-intrapreneurs.md)).
- **داده‌ی خوب بر داده‌ی صرفاً بزرگ برتری دارد** و شروع کوچک با هدف روشن می‌تواند فرهنگ را تغییر دهد ([۳۰](chapters/30-lean-from-within-intrapreneurs.md)، [۳۱](chapters/31-conclusion-beyond-startups.md)).

## از پرسش/موقعیت/مسئله به فصل

*سطح ۳ از ۵: تصمیم.*

| موقعیت | اول بخوانید | بعد |
|---|---|---|
| تیم metric زیاد دارد ولی تصمیم نمی‌گیرد | [فصل ۲](chapters/02-how-to-keep-score.md) | [فصل ۶](chapters/06-the-discipline-of-one-metric-that-matters.md) برای انتخاب OMTM |
| ایده هنوز محصول نشده | [فصل ۱۵](chapters/15-stage-one-empathy.md) | [فصل ۱۶](chapters/16-stage-two-stickiness.md) برای activation و retention |
| signup رشد می‌کند ولی کاربر نمی‌ماند | [فصل ۱۶](chapters/16-stage-two-stickiness.md) | benchmark مدل در [فصل ۲۳](chapters/23-saas-lines-in-the-sand.md) یا [۲۴](chapters/24-free-mobile-app-lines-in-the-sand.md) |
| رشد به دعوت و word of mouth وابسته است | [فصل ۱۷](chapters/17-stage-three-virality.md) | [فصل ۲۱](chapters/21-am-i-good-enough.md) برای CAC مؤثر |
| درآمد هست ولی cash یا margin مشکل دارد | [فصل ۱۸](chapters/18-stage-four-revenue.md) | [فصل ۲۱](chapters/21-am-i-good-enough.md) برای قیمت و CLV |
| کانال یا بازار تازه باز می‌شود | [فصل ۱۹](chapters/19-stage-five-scale.md) | [فصل ۲۰](chapters/20-model-stage-drives-the-metric-you-track.md) برای بازتنظیم گیت |
| فروشگاه آنلاین conversion پایین دارد | [فصل ۸](chapters/08-model-one-e-commerce.md) | [فصل ۲۲](chapters/22-e-commerce-lines-in-the-sand.md) برای device و abandonment و search |
| trial رایگان به paid نمی‌رسد | [فصل ۹](chapters/09-model-two-software-as-a-service-saas.md) | [فصل ۲۳](chapters/23-saas-lines-in-the-sand.md) برای funnel و segmentation |
| جامعه محتوا تولید نمی‌کند یا spam دارد | [فصل ۱۲](chapters/12-model-five-user-generated-content.md) | [فصل ۲۶](chapters/26-user-generated-content-lines-in-the-sand.md) |
| بازار دوطرفه supply و demand نامتعادل دارد | [فصل ۱۳](chapters/13-model-six-two-sided-marketplaces.md) | [فصل ۲۷](chapters/27-two-sided-marketplaces-lines-in-the-sand.md) |
| benchmark بیرونی مناسب پیدا نمی‌کنید | [فصل ۲۸](chapters/28-what-to-do-when-you-dont-have-a-baseline.md) | [فصل ۲۱](chapters/21-am-i-good-enough.md) برای مرز استفاده از عدد بیرونی |
| فروش B2B کند و custom شده | [فصل ۲۹](chapters/29-selling-into-enterprise-markets.md) | [فصل ۱۸](chapters/18-stage-four-revenue.md) برای margin و payback |
| تغییر داخل سازمان بزرگ لازم است | [فصل ۳۰](chapters/30-lean-from-within-intrapreneurs.md) | [فصل ۳۱](chapters/31-conclusion-beyond-startups.md) برای فرهنگ و شروع کوچک |

## دام‌ها

1. **عشق به vanity metric:** عدد بزرگ و رو به رشد لزوماً به decision وصل نیست ([۱](chapters/01-were-all-liars.md)، [۲](chapters/02-how-to-keep-score.md)).
2. **تغییر خط پایه به نفع توان فعلی:** baseline باید از business model بیاید، نه از راحتی تیم ([۲۸](chapters/28-what-to-do-when-you-dont-have-a-baseline.md)).
3. **عبور از گیت بدون evidence:** acquisition و revenue نباید نبود stickiness را پنهان کنند ([۱۴](chapters/14-what-stage-are-you-at.md)، [۲۰](chapters/20-model-stage-drives-the-metric-you-track.md)).
4. **میانگین‌گیری از cohortهای ناسازگار:** device و channel و سن و intent می‌توانند تغییر mix را به بهبود یا افت کاذب تبدیل کنند ([۲۲](chapters/22-e-commerce-lines-in-the-sand.md)–[۲۶](chapters/26-user-generated-content-lines-in-the-sand.md)).
5. **بهینه‌سازی تا local maximum:** وقتی بهبود بازده نزولی دارد، باید هزینه‌ی فرصت و تغییر OMTM یا strategy بررسی شود ([۲۸](chapters/28-what-to-do-when-you-dont-have-a-baseline.md)).
6. **هزینه‌ی customization پنهان در enterprise:** deal بزرگ با integration و support سنگین ممکن است consulting غیرمقیاس‌پذیر باشد ([۲۹](chapters/29-selling-into-enterprise-markets.md)).
7. **خطر big data بدون پرسش و context:** داده‌ی انباشته ممکن است skewشده و نامرتبط باشد و evidence هدفمند کوچک‌تر لازم باشد ([۳۰](chapters/30-lean-from-within-intrapreneurs.md)).
8. **فراموش‌کردن unknownها:** نبودن metric به معنای نبودن ریسک نیست و مدیریت باید uncertainty را صریح کند ([۳۱](chapters/31-conclusion-beyond-startups.md)).

## در stack شما

*سطح ۴ از ۵: کار.*

این بخش کتاب را به [stack مرجع vault](../../../practice/reference-stack.md) وصل می‌کند؛ یک پلتفرم فرضی با source و ingestion و warehouse و لایه‌های Bronze و Silver و Gold و BI و observability، بدون نام بردن از سازمان واقعی.

| بخش stack | اصل کتاب | فصل‌ها | یادآوری عملی |
|---|---|---|---|
| Sources و ingestion | metric بدون تعریف و event کامل گمراه می‌کند | [۲](chapters/02-how-to-keep-score.md)، [۱۵](chapters/15-stage-one-empathy.md) | event شروع و موفقیت و خطا و timestamp و segment را حفظ کنید |
| Bronze و Silver | raw history و cohort قابل بازسازی لازم است | [۲](chapters/02-how-to-keep-score.md)، [۱۶](chapters/16-stage-two-stickiness.md) | زمان ورود و channel و device و account را حذف نکنید |
| Gold | OMTM و funnel و economics باید یک خانه‌ی محاسبه داشته باشند | [۶](chapters/06-the-discipline-of-one-metric-that-matters.md)، [۱۸](chapters/18-stage-four-revenue.md) | تعریف denominator و cohort و currency و بازه را ثبت کنید |
| BI | metric باید به action و owner و خط پایه وصل باشد | [۲۰](chapters/20-model-stage-drives-the-metric-you-track.md)، [۲۱](chapters/21-am-i-good-enough.md) | OMTM را با guardrail و threshold نشان دهید، نه فهرست عدد |
| Observability | health سیستم بخشی از funnel محصول است | [۲۱](chapters/21-am-i-good-enough.md)، [۲۷](chapters/27-two-sided-marketplaces-lines-in-the-sand.md) | latency و failure و freshness را کنار conversion و retention ببینید |
| Flow of work | experiment و review و transparency یادگیری را institutional می‌کنند | [۲۸](chapters/28-what-to-do-when-you-dont-have-a-baseline.md)، [۳۱](chapters/31-conclusion-beyond-startups.md) | hypothesis و نتیجه و decision و unknownها را در issue ثبت کنید |

> **In practice:** در Gold یک جدول cohort با signup و activation و retention و paid و CAC و support cost بسازید. BI فقط OMTM مرحله را برجسته کند و metricهای دیگر برای guardrail بمانند؛ در GitLab issue هر experiment، خط پایه و action پس از عبور یا رد از قبل نوشته شود.
>
> **Your turn:** نرخ conversion هفته بالا رفته، ولی ingestion داده‌ی یک channel را ناقص آورده و freshness alert فعال است. آیا گیت عبور را تأیید می‌کنید؟
>
> *Answer:* نه؛ اول باید کامل‌بودن داده با شمردن همان بازه در source و Bronze و نیز تعریف cohort روشن شود. metric برای تصمیم باید قابل اعتماد باشد و health داده نمی‌تواند از گزارش محصول جدا بماند ([۲](chapters/02-how-to-keep-score.md)، [۲۰](chapters/20-model-stage-drives-the-metric-you-track.md)).

## نقشه‌ی فصل‌ها

*سطح ۵ از ۵: جزء.*

| فصل | لایه | اصل | نقش در چارچوب |
|---|---|---|---|
| [۱](chapters/01-were-all-liars.md) | صداقت | ۱ و ۳ | شکستن self-deception با evidence |
| [۲](chapters/02-how-to-keep-score.md) | صداقت | ۱ | زبان metric و cohort و segmentation |
| [۳](chapters/03-deciding-what-to-do-with-your-life.md) | صداقت | ۳ | تبدیل فرض‌های مدل به نقشه‌ی آزمون |
| [۴](chapters/04-data-driven-versus-data-informed.md) | صداقت | ۵ | تعادل data و قضاوت |
| [۵](chapters/05-analytics-frameworks.md) | انتخاب | ۱ و ۲ | مقایسه‌ی چارچوب‌های funnel و رشد |
| [۶](chapters/06-the-discipline-of-one-metric-that-matters.md) | انتخاب | ۱ | تمرکز روی OMTM |
| [۷](chapters/07-what-business-are-you-in.md) | انتخاب | ۲ | انتخاب business model |
| [۸](chapters/08-model-one-e-commerce.md) | مدل | ۲ و ۴ | funnel خرید و repeat purchase |
| [۹](chapters/09-model-two-software-as-a-service-saas.md) | مدل | ۲ و ۴ | subscription و churn و CLV |
| [۱۰](chapters/10-model-three-free-mobile-app.md) | مدل | ۲ و ۳ | download تا activation و payment |
| [۱۱](chapters/11-model-four-media-site.md) | مدل | ۲ و ۴ | inventory و engagement و ad revenue |
| [۱۲](chapters/12-model-five-user-generated-content.md) | مدل | ۲ و ۳ | contribution و content quality |
| [۱۳](chapters/13-model-six-two-sided-marketplaces.md) | مدل | ۲ و ۴ | liquidity و trust و دو سمت |
| [۱۴](chapters/14-what-stage-are-you-at.md) | مرحله | ۲ | تشخیص گیت و جای تیم |
| [۱۵](chapters/15-stage-one-empathy.md) | مرحله | ۳ | کشف درد و اعتبارسنجی راه‌حل |
| [۱۶](chapters/16-stage-two-stickiness.md) | مرحله | ۲ و ۳ | activation و retention پیش از رشد |
| [۱۷](chapters/17-stage-three-virality.md) | مرحله | ۴ | coefficient و cycle time و acquisition |
| [۱۸](chapters/18-stage-four-revenue.md) | مرحله | ۴ | margin و payback و cash flow |
| [۱۹](chapters/19-stage-five-scale.md) | مرحله | ۴ | channel و region و ecosystem |
| [۲۰](chapters/20-model-stage-drives-the-metric-you-track.md) | انتخاب | ۱ و ۲ | ماتریس مدل و مرحله و OMTM |
| [۲۱](chapters/21-am-i-good-enough.md) | داوری | ۱ و ۴ | benchmark و economics و performance |
| [۲۲](chapters/22-e-commerce-lines-in-the-sand.md) | داوری | ۲ | conversion و abandonment و search |
| [۲۳](chapters/23-saas-lines-in-the-sand.md) | داوری | ۲ و ۴ | trial و freemium و churn |
| [۲۴](chapters/24-free-mobile-app-lines-in-the-sand.md) | داوری | ۲ و ۴ | install و retention و ARPDAU |
| [۲۵](chapters/25-media-site-lines-in-the-sand.md) | داوری | ۱ و ۲ | referrer و engaged time و sharing |
| [۲۶](chapters/26-user-generated-content-lines-in-the-sand.md) | داوری | ۲ و ۵ | مشارکت و quality و spam |
| [۲۷](chapters/27-two-sided-marketplaces-lines-in-the-sand.md) | داوری | ۲ و ۴ | supply و demand و seller analytics |
| [۲۸](chapters/28-what-to-do-when-you-dont-have-a-baseline.md) | داوری | ۱ | baseline داخلی و diminishing returns |
| [۲۹](chapters/29-selling-into-enterprise-markets.md) | اجرا | ۳ و ۴ | direct sales و integration و support |
| [۳۰](chapters/30-lean-from-within-intrapreneurs.md) | اجرا | ۳ و ۵ | sponsor و BCG و handoff |
| [۳۱](chapters/31-conclusion-beyond-startups.md) | اجرا | ۵ | continuous learning و فرهنگ data |
