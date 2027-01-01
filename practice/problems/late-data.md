---
title: "داده‌ای که late می‌رسد"
lang: fa
order: 2
symptoms: "yesterday's number changed؛ late arriving data؛ report incomplete in the morning؛ عدد دیروز امروز عوض شد؛ داده دیر می‌رسد؛ گزارش صبح ناقص است"
description: "گزارش ساخته شده و تراکنش‌های همان روز تازه می‌رسند. کی صبر کنیم، کی دوباره بسازیم و کی کنار بگذاریم."
---

# داده‌ای که late می‌رسد

این صفحه برداشت خود vault از چند کتاب است، نه خلاصه‌ی یکی از آن‌ها. مثال‌ها روی [پلتفرم مرجع](../reference-stack.md) نوشته شده‌اند.

## نشانه‌ها

- **عدد دیروز** صبح یک چیز است و عصر چیز دیگر.
- **جمع گزارش** با منبع نمی‌خواند، ولی فقط در چند روز آخر.
- **ردیف‌هایی از fact** با مشتری «نامشخص» دیده می‌شوند و فردا درست می‌شوند.
- **فروش یک مشتری** زیر segment اشتباه نشسته است.

## اول این‌ها را بپرسید

1. کدام چیز late است: خود رویداد، یا dimensionی که رویداد به آن اشاره می‌کند؟
2. توزیع تأخیر چیست؟ فاصله‌ی زمان رخ دادن تا زمان رسیدن را اندازه بگیرید و p50 و p99 و بیشینه را ببینید.
3. چه کسی با این عدد چه تصمیمی می‌گیرد و عدد موقتی برایش کافی است؟
4. مرز partitionها بر اساس زمان رویداد است یا زمان رسیدن؟

## راه‌ها

| راه | کی مناسب است | هزینه | منبع |
|---|---|---|---|
| صبر تا یک مهلت | گزارش مالی که یک بار منتشر می‌شود | همه منتظر کندترین منبع می‌مانند | [DEDP ۳](../../content/books/data-engineering-design-patterns/chapters/03-error-management-design-patterns.md#راهحل-pp-5154) |
| بازسازی چند روز آخر در هر اجرا | تأخیر معمولاً کوتاه است و سقف دارد | بیشتر روزها بی‌دلیل دوباره ساخته می‌شوند | [DEDP ۳](../../content/books/data-engineering-design-patterns/chapters/03-error-management-design-patterns.md#راهحل-pp-5860) |
| بازسازی فقط واحدهایی که داده‌ی late گرفته‌اند | تأخیر کم‌یاب ولی گاهی طولانی است | جدول حالت، کنترل اجرای هم‌زمان و یک سقف | [DEDP ۳](../../content/books/data-engineering-design-patterns/chapters/03-error-management-design-patterns.md#راهحل-pp-6465) |
| انتشار عدد و بعد اصلاحیه | consumer عدد را زود می‌خواهد | consumer باید بفهمد عدد عوض می‌شود | [DDIA ۱۲](../../content/books/designing-data-intensive-applications/chapters/12-stream-processing.md#مفهوم-late-eventها-pp-520521) |
| کنار گذاشتن و شمردن | سهمش ناچیز و تصمیم حساس نیست | بدون هشدار، روزی بزرگ می‌شود | [DEDP ۳](../../content/books/data-engineering-design-patterns/chapters/03-error-management-design-patterns.md#الگو-late-data-detector-pp-5157) |

## کتاب‌ها کجا اختلاف دارند

### مشکل زمان است یا مدل؟

کتاب‌های DEDP و DDIA به window نگاه می‌کنند: رویداد late به کدام بازه تعلق دارد و آیا آن بازه بسته شده؟ کتاب Kimball به join نگاه می‌کند: رویداد late باید به نسخه‌ای از dimension وصل شود که در زمان خودش معتبر بوده، نه نسخه‌ی امروز ([Kimball ۲](../../content/books/the-data-warehouse-toolkit/chapters/02-kimball-dimensional-modeling-techniques-overview.md#تکنیکهای-پیشرفتهی-جدول-fact)، [Kimball ۱۹](../../content/books/the-data-warehouse-toolkit/chapters/19-etl-subsystems-and-techniques.md#زیرسیستم-۱۶-late-arriving-data-handler)). هر دو لازم‌اند. تیمی که فقط اولی را حل کند مجموع درست و تفکیک غلط می‌گیرد.

### اگر dimension هنوز نرسیده باشد

کتاب Kimball ردیف موقتی با توصیف Unknown می‌سازد تا fact از دست نرود و بعد کاملش می‌کند ([Kimball ۲](../../content/books/the-data-warehouse-toolkit/chapters/02-kimball-dimensional-modeling-techniques-overview.md#تکنیکهای-پیشرفتهی-dimension)). کتاب DEDP برای batch راه دیگری هم دارد: منتظر علامت آماده بودن داده‌ی مرجع بمانید ([DEDP ۵](../../content/books/data-engineering-design-patterns/chapters/05-data-value-design-patterns.md#پیامدها-p-119)).

**چه چیزی تعیین می‌کند:** اگر جمع کل مهم‌تر است، ردیف موقت بهتر است، چون هیچ مبلغی گم نمی‌شود. اگر خروجی بدون آن ویژگی بی‌معناست، صبر کنید.

### تقسیم partition بر اساس زمان رسیدن

این کار late data را از دید شما پاک می‌کند، چون هر چه امروز برسد مال امروز است. ولی مسئله را به consumer می‌دهد: او باید بداند فروش دیروز در چند partition پخش شده ([DEDP ۳](../../content/books/data-engineering-design-patterns/chapters/03-error-management-design-patterns.md#راهحل-pp-5860)). برای Bronze انتخاب خوبی است، چون چیزی بازنویسی نمی‌شود. برای Gold نه، چون سؤال کسب‌وکار درباره‌ی زمان رویداد است.

## در پلتفرم مرجع

منبع دوم تراکنش‌ها را شبانه می‌فرستد و گاهی بخشی از دیروز امروز می‌رسد. اول تأخیر را اندازه بگیرید:

```sql
SELECT
  quantilesExact(0.5, 0.99, 1)(dateDiff('hour', occurred_at, loaded_at)) AS lag_hours,
  countIf(toYYYYMM(occurred_at) != toYYYYMM(loaded_at)) AS crossed_month
FROM bronze.transactions
WHERE loaded_at >= now() - INTERVAL 30 DAY;
```

این کوئری فقط وقتی تأخیر واقعی را می‌دهد که ردیف‌ها پس از ثبت عوض نشوند. اگر جدول با `ReplacingMergeTree` فقط آخرین نسخه را نگه می‌دارد، `loaded_at` زمان رسیدن آخرین اصلاح است، نه اولین رسیدن؛ پس زمان اولین دیده شدن را جدا ثبت کنید.

بعد تصمیم را در کد بنویسید، نه در ذهن:

- **اجرای روزانه‌ی dbt** چند روز آخر را هم دوباره می‌سازد. این lookback را از p99 تأخیر بگیرید، نه از حدس. ردیفی که از آن دیرتر برسد بی‌صدا از قلم می‌افتد.
- **ردیف دیرتر از lookback** باید ماه خودش را بازسازی کند: ماه‌هایی را پیدا کنید که از اجرای قبل ردیف تازه گرفته‌اند و هر کدام را کامل بسازید و جابه‌جا کنید.
- **سقف** بگذارید؛ مثلاً دو ماه. ردیف قدیمی‌تر در جدولی جدا شمرده شود و هشدار بدهد.
- **ستون وضعیت** کنار عدد بیاید: موقتی تا روز سوم ماه بعد، و بعد نهایی.

## چک آخر

مجموع هر روز را در دو زمان ثبت کنید: لحظه‌ی انتشار و یک هفته بعد. اختلافشان تنها عددی است که می‌گوید مهلت شما درست انتخاب شده یا نه.

## خودتان را بسنجید

> **In practice:** تیم مالی روز اول هر ماه ساعت ۸ صبح گزارش می‌خواهد. در شش ماه گذشته ۰٫۳٪ مبلغ بعد از آن ساعت رسیده، ولی یک بار ۴٪ بوده است.
>
> **Your turn:** مهلت را عقب می‌اندازید؟
>
> *Answer:* نه برای همه‌ی ماه‌ها. گزارش را سر وقت و با برچسب موقتی منتشر کنید و روز سوم نسخه‌ی نهایی را بدهید. برای آن یک بار، پیش از انتشار تعداد ردیف‌های رسیده از منبع را با روزهای مشابه بسنجید؛ اگر batch ناقص است، انتشار خودکار متوقف شود. میانگین ۰٫۳٪ آن حالت را پنهان می‌کند.

## تمرین و ادامه

- **شبیه‌سازی:** [watermark و late data](../../content/books/data-engineering-design-patterns/widgets/03-watermark.html).
- **آزمایش:** [warehouse خراب](../lab/broken-warehouse/README.md) یک batch late هم دارد.
- **پرونده:** [پرداخت‌های دیروز کم بود و خودش درست شد](../cases/yesterday-was-short.md).
- **مفهوم:** تفاوت نگاه کتاب‌ها در [صفحه‌ی مفهوم‌ها](../../concepts.html#زمان-رویداد-و-late-data).
- **مسئله‌های نزدیک:** [اجرای دوباره و backfill](rerun-and-backfill.md) و [تاریخچه‌ی dimension](history-of-a-dimension.md).
