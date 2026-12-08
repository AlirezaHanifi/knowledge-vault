# میانگین قیمت و margin از مجموع‌ها

این آزمایش مثال قیمت واحد کتاب را در SQLite بازتولید می‌کند و همان خطا را روی gross margin چهار ردیف فروش نشان می‌دهد. جمع تعداد و مبلغ معتبر است. اما جمع یا میانگین ساده‌ی قیمت واحد و margin عدد غلط می‌دهد و عدد درست فقط از تقسیم مجموع صورت بر مجموع مخرج به دست می‌آید.

*تصویری از The Data Warehouse Toolkit، بخش «Non-Additive Facts»، ص. ۷۸. ردیف‌های فروشگاه داده‌ی آزمایشی vault‌اند و پیاده‌سازی مال خود vault است. خروجی ترمینال انگلیسی می‌ماند.*

## اجرا

```sh
python3 script.py
```

## خروجی مورد انتظار

```text
Book example: 1 widget at $1.00 and 4 widgets at $0.50 (p. 78)
  SUM(qty)                              5   additive: right
  SUM(dollars)                       3.00   additive: right
  SUM(unit_price)                    1.50   meaningless
  AVG(unit_price)                    0.75   wrong: each line counts once
  SUM(dollars) / SUM(qty)            0.60   right: weighted by quantity

Gross margin over four store-day rows (vault data)
  store   day   revenue     cost   profit   margin
  Corner    1       200      100      100    50.0%
  Corner    2       300      210       90    30.0%
  Mega      1     9,000    8,100      900    10.0%
  Mega      2    11,000    9,350    1,650    15.0%

  Whole table
    SUM(margin)                  105.0%   meaningless
    AVG(margin)                   26.2%   wrong: a $200 day weighs as much as an $11,000 day
    SUM(profit) / SUM(revenue)    13.4%   right: ratio of the sums

  By store: the rule holds on every slice, not just the total
    Corner  AVG(margin)  40.0%   ratio of sums  38.0%
    Mega    AVG(margin)  12.5%   ratio of sums  12.8%

Interpretation
  Quantities, dollars and profit are additive; unit price and margin are not.
  Store the numerator and denominator, and divide after summing (p. 78).
  The store rows are the vault's toy data, not figures from the book.
```

## به چه چیزی نگاه کنید

- مثال کتاب: یک واحد ۱ دلاری و چهار واحد ۰٫۵ دلاری. مجموع تعداد ۵ و مجموع مبلغ ۳ دلار درست است، اما جمع قیمت‌ها ۱٫۵ و میانگین ساده‌ی آن‌ها ۰٫۷۵ هر دو بی‌معنی‌اند؛ میانگین وزنی ۳ تقسیم بر ۵، یعنی ۰٫۶ دلار است (p. 78).
- ستون `margin` در هر ردیف درست است، ولی روی ردیف‌ها جمع‌پذیر نیست: جمع آن ۱۰۵٪ و میانگین ساده‌اش ۲۶٫۲٪ است، در حالی که مجموع سود تقسیم بر مجموع درآمد ۱۳٫۴٪ است.
- خطای میانگین ساده از وزن برابر می‌آید: روز ۲۰۰ دلاری فروشگاه کوچک همان وزن روز ۱۱٬۰۰۰ دلاری فروشگاه بزرگ را می‌گیرد.
- همین قاعده در هر برش برقرار است: برای Corner میانگین ساده ۴۰٪ و عدد درست ۳۸٪ است. پس صورت و مخرج را در fact table نگه دارید و تقسیم را پس از تجمیع انجام دهید (p. 78).

## پیوندها

- [فصل ۳: فروش خرده‌فروشی](../../chapters/03-retail-sales.md)
- [شبیه‌سازی اعلام grain](../../widgets/03-grain.html)
