# اعوجاج churn در رشد سریع

این آزمایش مثال فوریه‌ی کتاب را بازتولید می‌کند و با یک منحنی رشد قطعی نشان می‌دهد چرا تقسیم churn کل دوره بر جمعیت ابتدای دوره یا میانگین ساده‌ی ابتدا و انتها می‌تواند تصویر بسیار متفاوتی بسازد. محاسبه‌ی روزانه بر اساس customer-days، حضور واقعی جمعیت در طول دوره را وزن می‌دهد.

*تصویری از Lean Analytics، بخش «Churn»، صص. ۹۵–۹۸. منحنی رشد و ریسک روزانه‌ی churn ساخت vault‌اند و پیاده‌سازی مال خود vault است. خروجی ترمینال انگلیسی می‌ماند.*

## اجرا

```sh
python3 script.py
```

## خروجی مورد انتظار

```text
Book February example (pp. 96-97)
  customers at start: 1,035
  customers churned: 26
  monthly churn: 2.5121%
  implied average lifetime: 39.8 months (about 40)

Hockey-stick exposure model (vault invention)
  days: 30
  active customers, start -> end: 100 -> 10,000
  simple start/end average: 5,050.0
  customer-days: 67,522
  expected churn at 0.300% per customer-day: 202.57
  monthly churn using start denominator: 202.57%
  monthly churn using start/end average: 4.01%
  daily exposure/cohort rate x 30: 9.00%

Interpretation
  The daily/cohort calculation weights exposure throughout the period.
  Point-in-time denominators mix a whole-period numerator with a snapshot.
  The growth curve and churn risk are a deterministic vault model, not book data.
```

## به چه چیزی نگاه کنید

- مثال کتاب دقیقاً ۲۶ تقسیم بر ۱٬۰۳۵ است؛ نتیجه حدود ۲٫۵٪ و طول عمر متوسط حدود ۴۰ ماه می‌شود.
- در مدل vault جمعیت از ۱۰۰ به ۱۰٬۰۰۰ می‌رسد. مخرج ابتدای دوره همه‌ی مشتریان دیررس را نمی‌بیند و نرخ بزرگ‌تر از ۱۰۰٪ می‌سازد.
- میانگین ساده‌ی ابتدا و انتها ۵٬۰۵۰ است و فرض می‌کند جمعیت به‌طور متعادل در طول دوره حضور داشته؛ در hockey stick این فرض درست نیست.
- نرخ روزانه‌ی exposure-adjusted ضربدر سی دقیقاً ۹٪ است، چون ریسک مدل ۰٫۳٪ به ازای هر customer-day ثابت گذاشته شده است. روش cohort نیز زمان ورود و exposure هر گروه را جدا نگه می‌دارد.
- عددهای ۲۰۲٫۵۷ رویداد churn مقدار مورد انتظار مدل‌اند، نه شمارش مشتریان واقعی یا داده‌ای از کتاب.

## پیوندها

- [فصل ۹: مدل SaaS](../../chapters/09-model-two-software-as-a-service-saas.md)
- [شبیه‌سازی cohort و retention](../../widgets/16-cohort-retention.html)
