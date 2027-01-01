# آزمایشگاه: warehouse خراب

این‌جا یک warehouse کوچک هست که SQL آن عمداً غلط نوشته شده. شش شب پشت سر هم داده از منبع به Bronze می‌آید و از آن Silver و Gold ساخته می‌شود. کار شما تعمیر سه فایل SQL است تا Gold با منبع بخواند.

در این شش شب همان چیزهایی رخ می‌دهد که در کار واقعی می‌بینید: یک load وسط کار می‌میرد و retry می‌شود، مبلغی اصلاح می‌شود، یک batch دیر می‌رسد، ردیفی در منبع حذف می‌شود، segment یک مشتری عوض می‌شود و کسی taskی را که تمام شده clear می‌کند. داده ساختگی است و آزمایش از خود vault است.

## اجرا

```sh
python3 practice/lab/broken-warehouse/run.py
```

بعد فایل‌های پوشه‌ی `models/` را عوض کنید و دوباره اجرا کنید، تا هر پنج سنجش `pass` شوند. به `run.py` دست نزنید. برای برگشتن به نقطه‌ی شروع:

```sh
git checkout practice/lab/broken-warehouse/models
```

## خروجی مورد انتظار

خروجی انگلیسی است، چون بیشتر terminalها متن راست‌به‌چپ را بد نشان می‌دهند. پیش از تعمیر:

```text
models: models/

day           source    gold    diff
2026-11-27      5100    5310    +210
2026-11-28      6680    4440   -2240
2026-11-29      5200    5200      ok
2026-11-30      5010   10020   +5010
2026-12-01      3100    3100      ok
2026-12-02      4480    4480      ok

[FAIL] one row per day and segment
[FAIL] number of payments matches the source
[FAIL] total amount matches the source
[FAIL] every day and segment matches the source
[FAIL] running the last night again changes nothing

0 of 5 checks pass.
```

بعد از تعمیر، ستون `diff` همه‌جا `ok` است و خط آخر `5 of 5 checks pass.` می‌شود.

## چه چیزی در اختیار دارید

| جدول | یک ردیف یعنی |
|---|---|
| `bronze_payments` | یک نسخه از یک پرداخت که loader در شب `loaded_on` دیده؛ فقط اضافه می‌شود |
| `bronze_customers` | یک نسخه از یک مشتری، با همان قاعده |
| `source_payment_keys` | کلید پرداختی که همین حالا در منبع هست؛ هر شب از نو پر می‌شود |
| `silver_payments` | یک پرداخت واقعی |
| `silver_customers` | یک مشتری در بازه‌ی `valid_from` تا `valid_to` |
| `gold_daily_sales` | جمع یک روز برای یک segment |

پارامتر `:run_day` در SQL تاریخ منطقی همان اجراست.

## به چه چیزی نگاه کنید

- **از نشانه شروع کنید، نه از کد.** یک روز دو برابر شده، یک روز کم دارد و یک روز کمی زیاد دارد. هر کدام علت جدایی دارد.
- **روزهایی که `ok` هستند** همیشه درست نیستند. سنجش چهارم segmentها را هم مقایسه می‌کند و جمع روز می‌تواند آن خطا را بپوشاند.
- **تعمیر اول** شاید خطای تازه‌ای نشان بدهد. وقتی Gold ماه را از نو می‌سازد، چیزی دیده می‌شود که `DISTINCT` در Silver پنهان کرده بود.
- **آخرین سنجش** همان شب آخر را دوباره اجرا می‌کند. اگر عددی عوض شود، job هنوز idempotent نیست.

<details><summary>راهنمای ۱: روزی که دو برابر شده</summary>

مدل Gold فقط اضافه می‌کند. واحد امن بازنویسی را پیدا کنید: پیش از نوشتن، چه چیزی باید کنار برود و آیا همه‌ی ورودی آن را دارید؟

</details>

<details><summary>راهنمای ۲: روزی که کم دارد</summary>

پرداخت‌های این روز در شب دیگری رسیده‌اند. به‌جای `:run_day` باید پرسید «این شب به کدام ماه‌ها دست زده؟».

</details>

<details><summary>راهنمای ۳: روزی که کمی زیاد دارد</summary>

یک پرداخت در `silver_payments` هست که در `source_payment_keys` نیست.

</details>

<details><summary>راهنمای ۴: segmentها</summary>

مشتری ۳ در ظهر ۳۰ نوامبر vip شد. فروش روزهای قبل او باید زیر segment قبلی بماند، پس به هر دو نسخه و بازه‌ی اعتبارشان نیاز دارید.

</details>

## یک جواب

پوشه‌ی `solution/` یک نسخه‌ی تعمیرشده دارد و تنها جواب ممکن نیست:

```sh
python3 practice/lab/broken-warehouse/run.py --solution
```

این آزمایش با SQLite کار می‌کند و ClickHouse را تقلید نمی‌کند. `DELETE` و `INSERT` پشت سر هم جای `REPLACE PARTITION` نشسته‌اند؛ در ClickHouse این دو یک حرکت اتمی نیستند و باید از staging و جابه‌جایی partition استفاده کرد.

## پیوندها

- **مسئله‌های کاری:** [اجرای دوباره و backfill](../../problems/rerun-and-backfill.md)، [داده‌ای که late می‌رسد](../../problems/late-data.md)، [ردیفی که در منبع حذف شده](../../problems/rows-deleted-at-source.md) و [تاریخچه‌ی dimension](../../problems/history-of-a-dimension.md).
- **فصل‌ها:** [DEDP ۴: ویژگی idempotency](../../../content/books/data-engineering-design-patterns/chapters/04-idempotency-design-patterns.md#بازنویسی) و [Kimball ۵: تدارکات و SCD](../../../content/books/the-data-warehouse-toolkit/chapters/05-procurement.md#مبانی-slowly-changing-dimension).
