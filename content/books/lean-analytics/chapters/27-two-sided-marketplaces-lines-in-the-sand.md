---
book: lean-analytics
chapter: 27
title: "Two-Sided Marketplaces: Lines in the Sand"
pages: "341–345"
translated_title: "خط پایه‌های two-sided marketplace"
lang: fa
---

# فصل ۲۷: خط پایه‌های two-sided marketplace

[فصل ۲۶: خط پایه‌های UGC →](26-user-generated-content-lines-in-the-sand.md) · [کتاب](../README.md) · [فصل ۲۸: وقتی baseline ندارید ←](28-what-to-do-when-you-dont-have-a-baseline.md)

## خلاصه

مدل marketplace ترکیب e-commerce و UGC است: از یک سو transaction و conversion و از سوی دیگر listing و کیفیت supply. transaction size و conversion baseline جهانی ندارند، چون ریسک و تکرار خرید تفاوت زیادی دارند. Etsy نشان می‌دهد metricها باید از رشد account تا economics و category و device و search گسترش یابند و داده‌ی aggregate در اختیار seller نیز قرار گیرد. top-10 listها و مقایسه‌ی supply و demand برای یافتن فرصت و anomaly مفیدند.

## نکته‌های کلیدی

- **دو مدل تحلیلی ترکیب می‌شوند**: transaction از e-commerce و listing از UGC می‌آید (p. 341).
- **داده‌ی aggregate مزیت marketplace است**: مالک بازار می‌تواند pricing و عکس و copy را بهتر از seller منفرد تحلیل کند (p. 341).
- **اندازه‌ی transaction خط پایه‌ی واحد ندارد**: خرید بزرگ معمولاً comparison بیشتر و conversion پایین‌تر دارد (p. 342).
- **سایت Etsy عرضه و تقاضا را در search می‌سنجد**: برای همه‌ی keywordها، search نشان تقاضا و item نشان عرضه است (pp. 342–343).
- **نرخ‌ها و health برای deployment مهم‌اند**: checkout و error و page load در کنار metric رشد، کیفیت سیستم را نشان می‌دهند (p. 343).
- **فهرست top-10 ابزار کشف فرصت است**: buyer و seller و category و زمان فروش، مسیر acquisition هدفمند supply را نشان می‌دهند (pp. 344–345).

## فهرست بخش‌ها

*از عنوان‌های خود متن کتاب؛ شماره‌ها صفحه‌ی چاپی‌اند.*

- بخش ترکیب analytics در marketplace — p. 341
- بخش transaction size — p. 342
- مطالعه‌ی موردی Etsy — pp. 342–344
- بخش top-10 lists — pp. 344–345

## یادداشت‌ها

### بررسی metric مشترک و مزیت داده

فروشنده معمولاً sample کافی برای آزمایش قیمت و تصویر و متن ندارد. marketplace می‌تواند روی transactionهای کل بازار تحلیل انجام دهد و نتیجه را به شکل ابزار یا پیشنهاد به seller برگرداند. Airbnb با آزمایش photography و Etsy با market research نمونه‌هایی از این مزیت‌اند (pp. 341، 343–344).

اندازه‌ی transaction باید همراه conversion و category و تکرار خرید خوانده شود. معامله‌ی گران و کم‌تکرار با خرید کوچک و impulsive یک benchmark ندارد. هدف، یادگیری رفتار buyer و انتقال insight به seller است (p. 342).

### بررسی Etsy: از حساب تا سلامت معامله

سایت Etsy تعداد cart و item و gross sales و fee و account و seller را ثبت می‌کند. در ادامه time to first sale، average order value، conversion، return buyer و تعداد seller در category اضافه می‌شود و برخی metricها به device و region و category شکسته می‌شوند (p. 342).

| لایه | نمونه‌ی metric |
|---|---|
| رشد بازار | buyer و seller و confirmed account |
| معامله | gross sales و fee و item و cart |
| liquidity | time to first sale و seller فعال در category و region |
| رفتار خرید | conversion و return buyer و average order value |
| کیفیت فنی | checkout rate و error و page load |

سیستم search مثل ad network، demand را با search و supply را با item می‌سنجد. مسیر browse سپس search ممکن است conversion بالاتری داشته باشد، ولی خرید رویداد نادر است و attribution بدون scope می‌تواند نتیجه‌ی بی‌معنا بدهد. بالا بودن conversion help page نیز دلیل نمی‌شود کل سایت help شود؛ intent بازدیدکننده تعیین‌کننده است (p. 343).

> **In practice:** برای هر category یک view با search volume، listing فعال، click، add-to-cart، sale و time to first sale بسازید. metric نرخ‌محور خطا و latency را کنار revenue قرار دهید تا رشد با خرابی checkout پنهان نشود.
>
> **Your turn:** اگر query زیاد ولی sale کم باشد، چه دو حالتی باید جدا شوند؟
>
> *Answer:* کمبود یا کیفیت پایین supply و mismatch قیمت یا relevance؛ باید inventory و listing و conversion همان query بررسی شود (pp. 342–344).

### حل chicken-and-egg و اشتراک insight

سایت Etsy در آغاز buyer و sellerهای مشترک داشت؛ جامعه‌ی makerها هر دو نقش را ایفا می‌کردند و فروش craft و craft supplies این مسیر را ساده‌تر کرد. بنابراین مشکل ساختن دو سمت مستقل از صفر، با جامعه‌ای که خودش هم عرضه و هم تقاضا دارد کاهش یافت (pp. 343–344).

### بررسی top-10 list و کشف segment

فهرست ده buyer و seller و category و price range و زمان پرفروش، نقطه‌ی شروع تحلیل کیفی است. تغییر این فهرست‌ها می‌تواند به hypothesis کمی و سپس innovation تبدیل شود. برخلاف retailer سنتی، marketplace inventory را کنترل نمی‌کند، اما می‌تواند seller مشابه را جذب یا تشویق کند (pp. 344–345).

## بده‌بستان‌ها در یک نگاه

> **Vault note:** این جدول جمع‌بندی vault است؛ همه‌ی فایده‌ها و ریسک‌های آن متن کتاب نیستند.

| انتخاب | فایده | ریسک |
|---|---|---|
| ارائه‌ی analytics به seller | فروش بهتر و رشد marketplace | افشای داده‌ی حساس یا مقایسه‌ی نادرست |
| تمرکز بر category موفق | افزایش liquidity | تمرکز بیش از حد و کاهش تنوع |
| اتکا به conversion | معیار واضح معامله | نادیده‌گرفتن intent و rarity purchase |
| رشد سریع | افزایش GMV | افت margin و health و پشتیبانی |
| جامعه‌ی buyer-seller مشترک | حل chicken-and-egg | محدودیت به niche آغازین |
| attribution مسیرها | شناخت نقش feature | نتیجه‌ی آماری ناپایدار |

## فراتر از کتاب

- **نکته‌ی تفسیری vault:** GMV را با take rate و contribution margin و کیفیت transaction کنار بگذارید. رشد فروش ناخالص در category زیان‌ده یا پراز dispute می‌تواند سلامت واقعی بازار را بدتر کند.

## پیوندها

- **فصل‌های مرتبط:** [فصل ۱۳](13-model-six-two-sided-marketplaces.md) liquidity و دو سمت بازار را معرفی می‌کند؛ [فصل ۲۲](22-e-commerce-lines-in-the-sand.md) conversion و search را توضیح می‌دهد؛ [فصل ۲۶](26-user-generated-content-lines-in-the-sand.md) کیفیت محتوا را اضافه می‌کند؛ [فصل ۲۸](28-what-to-do-when-you-dont-have-a-baseline.md) baseline داخلی را می‌سازد.

## خودتان را بسنجید

*پرسش‌ها و پاسخ‌ها مال vault‌اند و از یادداشت‌های بالا ساخته شده‌اند.*

1. **یک marketplace چه دو مدلی را ترکیب می‌کند؟**

   *Answer:* e-commerce برای transaction و UGC برای ساخت و نگهداری listing توسط seller (p. 341).

2. **چرا marketplace در تحلیل قیمت مزیت دارد؟**

   *Answer:* به transactionهای aggregate همه‌ی sellerها دسترسی دارد و sample بزرگ‌تری از seller منفرد می‌سازد (p. 341).

3. **کدام مورد بخشی از health فنی Etsy بود؟**
   - [ ] شمار follower و بازدید صفحه‌ی اصلی
   - [x] خطاهای checkout و login و زمان load صفحه
   - [ ] میانگین مبلغ سفارش و شمار فروشنده‌ی تازه

   *Answer:* metricهای rate-based برای کشف سریع regression و مشکل deployment استفاده می‌شدند (p. 343).

4. **شرکت Etsy مشکل chicken-and-egg را چگونه کم کرد؟**

   *Answer:* در آغاز buyer و sellerها همان جامعه‌ی makerها بودند و هر دو نقش را داشتند (pp. 343–344).

5. **فهرست top-10 چه کاری انجام می‌دهد؟**

   *Answer:* segment و category و زمان موفق را آشکار می‌کند تا insight کیفی به آزمایش و acquisition هدفمند supply تبدیل شود (pp. 344–345).

6. **در بازار شما «دوچرخه‌ی کودک» زیاد جست‌وجو می‌شود ولی کم خریده می‌شود. از کجا می‌فهمید مشکل عرضه است یا قیمت یا کیفیت آگهی؟**

   *Answer:* برای همان keyword شمار نتیجه، قیمت و conversion را ببینید (pp. 342–344): نتیجه‌ی کم یعنی فروشنده بیاورید. اگر نتیجه زیاد است، با داده‌ی کل بازار به فروشنده‌ها درباره‌ی قیمت و عکس کمک کنید (p. 341).
