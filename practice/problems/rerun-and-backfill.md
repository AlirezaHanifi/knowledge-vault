---
title: "اجرای دوباره و backfill"
lang: fa
order: 1
symptoms: "my backfill double-counted rows؛ duplicate rows after rerun؛ totals doubled after retry؛ ردیف تکراری بعد از اجرای دوباره؛ جمع دو برابر شده؛ گزارش گذشته بعد از backfill عوض شد؛ داده‌ی ماه ناپدید شد"
description: "یک job دوباره اجرا می‌شود یا ماه‌ها عقب می‌رود. چطور خروجی دو برابر نمی‌شود، گزارش گذشته عوض نمی‌شود و بقیه‌ی partition از دست نمی‌رود."
---

# اجرای دوباره و backfill

این صفحه برداشت خود vault از چند کتاب است، نه خلاصه‌ی یکی از آن‌ها. مثال‌ها روی [پلتفرم مرجع](../reference-stack.md) نوشته شده‌اند.

## نشانه‌ها

- **مجموع‌ها** بعد از retry یا clear کردن یک task بالا می‌روند.
- **گزارش ماه گذشته** بعد از backfill عوض شده، بی‌آن‌که داده‌ی منبع عوض شده باشد.
- **بخشی از ماه** بعد از اجرای دوباره‌ی یک روز ناپدید شده است.
- **داشبورد** چند دقیقه خالی بوده و بعد درست شده است.

## اول این‌ها را بپرسید

1. واحد بازنویسی چیست: کلید یا partition؟ اگر partition ماهانه را جابه‌جا می‌کنید، اجرای دوباره‌ی یک روز هم باید کل ماه را بسازد.
2. ورودی job ثابت است؟ `now()`، جدول dimension امروز و API بیرونی هر بار جواب دیگری می‌دهند.
3. همین حالا کسی از این جدول می‌خواند؟
4. اثر دیگری جز جدول هست؛ مثلاً ایمیل، webhook یا فایل برای شریک؟

## راه‌ها

| راه | کی مناسب است | کجا می‌شکند | منبع |
|---|---|---|---|
| ساخت کامل در staging و `REPLACE PARTITION` | خروجی از نو ساخته می‌شود و واحدش partition است؛ مثل Gold | staging ناقص باشد؛ هر چه در آن نیست از دست می‌رود | [DEDP ۴](../../content/books/data-engineering-design-patterns/chapters/04-idempotency-design-patterns.md#الگو-fast-metadata-cleaner-pp-8086) |
| افزودن و حذف تکراری با کلید | ورودی raw که تاریخش مهم است؛ مثل Bronze به Silver | کلید پایدار نباشد یا منبع شناسه را دوباره به کار ببرد | [TDS ۴](../../content/books/think-distributed-systems/chapters/04-message-delivery-and-processing.md#۴۵-ویژگی-idempotence)، [DDIA ۶](../../content/books/designing-data-intensive-applications/chapters/06-replication.md#خرابی-leader-و-failover-pp-204206) |
| حذف و درج با کلید، یا `delete_insert` در dbt | اجرای روزانه‌ای که ردیف‌های چند روز آخر را دوباره می‌سازد | ردیفی که در نتیجه‌ی تازه نیست پاک نمی‌شود؛ خواننده هم فاصله‌ی حذف و درج را می‌بیند | [پلتفرم مرجع](../reference-stack.md) |
| دستور `MERGE` با کلید | تغییرها کم‌اند و جدول بزرگ است | در backfill، خواننده‌ها حالتی را می‌بینند که آن روز وجود نداشته | [DEDP ۴](../../content/books/data-engineering-design-patterns/chapters/04-idempotency-design-patterns.md#پیامدها-pp-9193) |
| شناسه‌ی اجرا روی هر اثر بیرونی | ایمیل، پرداخت، webhook | گیرنده شناسه را نادیده بگیرد | [DDIA ۱۳](../../content/books/designing-data-intensive-applications/chapters/13-a-philosophy-of-streaming-systems.md#استدلال-end-to-end-برای-دیتابیسها-pp-562566)، [TDS ۱۱](../../content/books/think-distributed-systems/chapters/11-durable-executions.md#۱۱۴-راهبردهای-بازیابی-failure-transparent) |

## کتاب‌ها کجا اختلاف دارند

### بازنویسی یا تشخیص تکراری؟

کتاب DEDP بیشتر سراغ بازنویسی خروجی می‌رود. کتاب TDS مسئله را پیام تکراری می‌بیند و آن را با کلید تشخیص می‌دهد. هر دو idempotent هستند، ولی خرابی‌شان فرق دارد: بازنویسی ناقص داده را حذف می‌کند و کلید ناقص داده را دو برابر.

**چه چیزی تعیین می‌کند:** اگر کل ورودی آن واحد را دارید، بازنویسی ساده‌تر است و خطای کد قبلی را هم پاک می‌کند. اگر فقط ردیف‌های تازه را دارید، بازنویسی ممنوع است و باید با کلید کار کنید.

### تراکنش کافی است؟

این اختلاف نیست، ولی زیاد اشتباه گرفته می‌شود. تراکنش می‌گوید یک اجرا یا کامل ثبت شود یا اصلاً ثبت نشود. درباره‌ی اجرای دوم چیزی نمی‌گوید: backfill تراکنش تازه‌ای است و همان ردیف‌ها را دوباره می‌نویسد. هم [DEDP ۴](../../content/books/data-engineering-design-patterns/chapters/04-idempotency-design-patterns.md#پیامدها-p-108) این را می‌گوید و هم [DDIA ۱۳](../../content/books/designing-data-intensive-applications/chapters/13-a-philosophy-of-streaming-systems.md#استدلال-end-to-end-برای-دیتابیسها-pp-562566).

### گذشته با منطق امروز یا با منطق همان روز؟

کتاب DEDP می‌خواهد اجرای دوباره همان نتیجه‌ی قبلی را بدهد، پس join باید به نسخه‌ای از dimension بخورد که در زمان fact معتبر بوده ([DEDP ۵](../../content/books/data-engineering-design-patterns/chapters/05-data-value-design-patterns.md#پیامدها-p-119)). کتاب Kimball یادآوری می‌کند که گاهی کسب‌وکار عمداً گذشته را با وضع امروز می‌خواهد ([Kimball ۵](../../content/books/the-data-warehouse-toolkit/chapters/05-procurement.md#تکنیکهای-hybrid-برای-slowly-changing-dimension)).

**چه چیزی تعیین می‌کند:** دلیل backfill. برای رفع باگ، فقط همان باگ باید عوض شود. برای تغییر تعریف، گذشته عمداً عوض می‌شود و باید اعلام شود؛ بهتر است با نام یا نسخه‌ی تازه.

## در پلتفرم مرجع

در پلتفرم مرجع دو راه هست و هر کدام جای خودش را دارد:

- **اجرای روزانه** با dbt است. مدل برای یک `run_date` ردیف‌های همان روز و چند روز قبلش را می‌سازد، کلیدهایشان را از جدول حذف می‌کند و دوباره می‌نویسد. همان روز را هر چند بار اجرا کنید، نتیجه یکی است.
- **بازسازی بزرگ** با جابه‌جایی کل ماه است؛ مثلاً وقتی منطق عوض شده و بعضی ردیف‌های قدیمی دیگر نباید وجود داشته باشند. حذف با کلید این ردیف‌ها را پیدا نمی‌کند، چون در نتیجه‌ی تازه کلیدی ندارند.

بازسازی ماه نوامبر در یک جدول Gold که ماهانه partition شده چنین است:

```sql
-- ۱) ساخت کل ماه در جدولی با همان ساختار و همان PARTITION BY
TRUNCATE TABLE gold.daily_sales_staging;
INSERT INTO gold.daily_sales_staging
SELECT ... FROM silver.payments_view   -- هر پرداخت یک بار، حتی پیش از merge شدن partها
WHERE paid_at >= '2026-11-01' AND paid_at < '2026-12-01'
GROUP BY ...;

-- ۲) سنجش staging پیش از جابه‌جایی: تعداد روز، تعداد ردیف، مجموع مبلغ

-- ۳) جابه‌جایی کل partition در یک حرکت
ALTER TABLE gold.daily_sales
  REPLACE PARTITION 202611 FROM gold.daily_sales_staging;
```

- **بازه‌ی ورودی** از تاریخ منطقی اجرا می‌آید، نه از `now()`. بدون کران بالا، backfill یک روز قدیمی کل داده‌ی بعدش را هم می‌خواند ([DEDP ۲](../../content/books/data-engineering-design-patterns/chapters/02-data-ingestion-design-patterns.md#پیامدها-pp-1314)).
- **اجرای هم‌زمان** روی یک ماه ممنوع است: `max_active_runs=1` یا یک pool. جدول staging مشترک هم shared state است ([PP ۶](../../content/books/the-pragmatic-programmer/chapters/06-concurrency.md#موضوع-۳۴-shared-state-همان-حالت-نادرست-است)).
- **ترتیب ماه‌ها** اگر job stateful است مهم می‌شود و هر ماه باید بعد از ماه قبلش ساخته شود.

## چک آخر

همان بازه را دو بار پشت سر هم بسازید و این سه را مقایسه کنید؛ اگر فرق کردند، job هنوز idempotent نیست.

```sql
SELECT count(), uniqExact(payment_day), sum(amount)
FROM gold.daily_sales
WHERE payment_day >= '2026-11-01' AND payment_day < '2026-12-01';
```

> **Vault note:** برابر بودن دو اجرا فقط نشان می‌دهد نتیجه تکرارپذیر است، نه این‌که درست است. درستی را باید با جمع منبع سنجید.

## خودتان را بسنجید

> **In practice:** یک باگ در محاسبه‌ی کارمزد سه ماه پیش وارد شده و امروز درست شده است. در همین مدت segment بعضی مشتری‌ها هم عوض شده.
>
> **Your turn:** سه ماه را backfill می‌کنید. از کجا مطمئن می‌شوید که فقط کارمزد عوض شده؟
>
> *Answer:* نسخه‌ی تازه را در staging بسازید و پیش از جابه‌جایی، ستون به ستون با جدول فعلی مقایسه کنید. تعداد ردیف، مبلغ فروش و فروش هر segment باید برابر بماند و فقط کارمزد فرق کند. اگر segmentها هم عوض شدند، join به نسخه‌ی فعلی dimension خورده و باید با تاریخ پرداخت اصلاح شود.

## تمرین و ادامه

- **آزمایش:** [warehouse خراب](../lab/broken-warehouse/README.md) همین وضعیت را با کد می‌سازد تا خودتان تعمیرش کنید.
- **پرونده:** [عدد داشبورد با هر refresh عوض می‌شود](../cases/number-jumps-on-refresh.md) و [جمع دسامبر در Gold بالاتر از منبع است](../cases/gold-above-source.md).
- **مفهوم:** تفاوت نگاه کتاب‌ها به idempotence در [صفحه‌ی مفهوم‌ها](../../concepts.html#idempotence).
- **مسئله‌های نزدیک:** [داده‌ی late](late-data.md) و [تاریخچه‌ی dimension](history-of-a-dimension.md).
