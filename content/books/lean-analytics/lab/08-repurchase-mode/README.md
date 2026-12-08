# حالت e-commerce از روی نرخ خرید دوباره

این آزمایش برای سه فروشگاه ساختگی دو سال سفارش می‌سازد و دو نرخی را که کتاب برای تشخیص حالت acquisition، hybrid یا loyalty به کار می‌برد از خود سفارش‌ها حساب می‌کند: نرخ سالانه، یعنی سهم خریداران پارسال که امسال هم می‌خرند، و نرخ نودروزه‌ی خریداران تازه. کنار آن‌ها عدد شبیهی هم می‌آید که تعریف کتاب نیست و مخرج دیگری دارد.

*تصویری از Lean Analytics، الگوی «What Mode of E-commerce Are You?»، صص. ۷۲–۷۴. فروشگاه‌ها، نرخ خرید و رشد مشتری مدل vault‌اند و پیاده‌سازی مال خود vault است. خروجی ترمینال انگلیسی می‌ماند.*

## اجرا

```sh
python3 script.py
```

## خروجی مورد انتظار

```text
Book thresholds (pp. 73-74)
  annual repurchase: <40% acquisition, 40-60% hybrid, 60%+ loyalty
  90-day repurchase: 1-15% acquisition, 15-30% hybrid, over 30% loyalty

store            buyers y1   annual         mode   90-day         mode  look-alike
Dive gear            4,000    33.9%  acquisition    10.4%  acquisition       18.4%
Shoes                4,000    57.1%       hybrid    21.5%       hybrid       27.6%
Everyday goods       4,000    85.8%      loyalty    48.7%      loyalty       36.4%

Kevin Hillstrom's 'hard to move' rule (p. 74)
  annual 30% varies 27%-33%: acquisition to acquisition
  annual 38% varies 34%-42%: acquisition to hybrid
  annual 55% varies 50%-61%: hybrid to loyalty

Interpretation
  The two rates the book uses agree on the mode for 3 of 3 stores.
  The look-alike divides by this year's buyers; new customers dilute it,
  so a growing store looks less loyal than it is.
  Stores, purchase rates and growth are the vault's model, not book data.
```

## به چه چیزی نگاه کنید

- مرزهای سالانه از کتاب‌اند: زیر ۴۰٪ acquisition، ۴۰ تا ۶۰٪ hybrid و ۶۰٪ یا بیشتر loyalty. مرزهای نودروزه، ۱ تا ۱۵٪ و ۱۵ تا ۳۰٪ و بالای ۳۰٪، نشانه‌ی زودهنگامی‌اند که پیش از گذشتن یک سال در دسترس است (pp. 73–74).
- در این مدل هر دو نرخ برای هر سه فروشگاه یک حالت می‌دهند، اما این هم‌خوانی تضمینی نیست. نرخ خرید فروشگاه کفش طوری انتخاب شده که در وسط باند hybrid بنشیند؛ با ۱٫۳ خرید در سال، نرخ سالانه ۶۴٪ و loyalty می‌شد ولی نرخ نودروزه ۲۶٪ و hybrid می‌ماند. مرزهای نودروزه قاعده‌ی سرانگشتی‌اند.
- ستون look-alike سهم خریداران امسال است که پارسال هم خریده‌اند. فروشگاه روزمره با نرخ سالانه‌ی ۸۵٫۸٪ در این ستون فقط ۳۶٫۴٪ است، چون مشتری تازه‌ی سال دوم مخرج را بزرگ می‌کند. برای گزارش حالت فروشگاه، مخرج باید خریداران پارسال باشد.
- به گفته‌ی Kevin Hillstrom نرخ سالانه به‌سختی بیش از ده درصد جابه‌جا می‌شود و ۳۰٪ بین ۲۷ و ۳۳٪ می‌ماند (p. 74). فروشگاهی که روی ۳۸٪ است ممکن است بین دو حالت نوسان کند؛ فروشگاه ۳۰٪ با بهترین تلاش هم acquisition می‌ماند.

## پیوندها

- [فصل ۸: مدل یک: e-commerce](../../chapters/08-model-one-e-commerce.md)
- [شبیه‌سازی حالت e-commerce](../../widgets/08-ecommerce-mode.html)
