---
title: "جمع دسامبر در Gold بالاتر از منبع است"
lang: fa
order: 2
symptoms: "gold is higher than source؛ total is 2% too high؛ numbers do not reconcile؛ جمع ماه با منبع نمی‌خواند؛ عدد گزارش بیشتر از منبع است؛ فقط یک ماه اختلاف دارد"
description: "جمع پرداخت‌های دسامبر حدود ۲٪ بیشتر از منبع است و سه ماه قبل دقیق می‌خوانند. همه‌ی testها سبزند."
---

# جمع دسامبر در Gold بالاتر از منبع است

این پرونده ساخته‌ی vault است و عددهایش ساختگی‌اند. ماجرا روی [پلتفرم مرجع](../reference-stack.md) می‌گذرد.

## ماجرا

تیم مالی بستن ماه دسامبر را شروع کرده و می‌گوید جمع پرداخت‌ها در داشبورد با دیتابیس محصول نمی‌خواند. داشبورد از `gold.monthly_payments` می‌خواند و این جدول از `silver.payments` ساخته می‌شود. مدل Silver هر شب برای یک `run_date` اجرا می‌شود و ردیف‌هایی را که در آن روز و سه روز قبلش عوض شده‌اند با `delete_insert` دوباره می‌سازد. مبلغ‌ها به میلیون تومان‌اند.

هیچ task قرمزی در Airflow نیست. می‌خواهید بدانید اختلاف از کجاست، پیش از آنکه مالی عدد را امضا کند.

## شاهدها

هر کدام را که لازم دارید باز کنید. ترتیبشان مهم نیست و بعضی‌ها فقط یک علت را کنار می‌گذارند.

### جمع چهار ماه در منبع و Gold

```text
month     source_amount   gold_amount   diff
2026-09          412380        412380      0
2026-10          428905        428905      0
2026-11          421760        421760      0
2026-12          447200        456190   8990
```

### دسامبر به تفکیک بازه‌ی روز

```text
day of paid_at   source_amount   gold_amount   diff
01-05                    70900         70900      0
06-10                    71650         72070    420
11-15                    72400         73580   1180
16-20                    71980         73830   1850
21-25                    73100         75490   2390
26-31                    87170         90320   3150
total                   447200        456190   8990
```

### شمارش دسامبر در هر لایه

ستون آخر از هر `payment_id` فقط یک ردیف را جمع می‌زند.

```text
relation                  count()   uniqExact(payment_id)   amount, one row per id
source payments            212480                  212480                   447200
bronze.payments            214935                  212480                   447200
bronze.payments FINAL      212480                  212480                   447200
staging.stg_payments       212480                  212480                   447200
silver.payments            216790                  212480                   447200
```

### فایل مدل silver.payments

آخرین commit این فایل مال ۱۷ اوت ۲۰۲۶ است.

```sql
{{ config(materialized='incremental', incremental_strategy='delete_insert',
          unique_key='payment_id', engine='ReplicatedMergeTree()',
          order_by='(paid_at, payment_id)') }}

SELECT p.payment_id, p.account_id, p.paid_at, p.amount,
       a.account_type, h.customer_id, c.segment
FROM {{ ref('stg_payments') }} AS p
LEFT JOIN {{ ref('stg_accounts') }} AS a ON a.account_id = p.account_id
LEFT JOIN {{ ref('stg_account_holders') }} AS h ON h.account_id = p.account_id
LEFT JOIN {{ ref('stg_customers') }} AS c ON c.customer_id = h.customer_id
{% if is_incremental() %}
WHERE toDate(p.update_date)
      BETWEEN toDate('{{ var("run_date") }}') - 3 AND toDate('{{ var("run_date") }}')
{% endif %}
```

### جدول دارندگان حساب

`staging.stg_account_holders` در ۲ ژانویه:

```text
role      rows      uniqExact(account_id)   min(created_at)
primary   1204318                 1204318   2024-03-02 08:14:51
joint       38640                   38640   2026-12-09 10:02:17
```

### اجراهای dbt در نیمه‌ی دسامبر

```text
run_date     started            try   rows changed between        state
2026-12-12   2026-12-13 02:00     1   2026-12-09 .. 2026-12-12    success
2026-12-13   2026-12-14 02:00     1   2026-12-10 .. 2026-12-13    success
2026-12-14   2026-12-15 02:00     1   2026-12-11 .. 2026-12-14    success
2026-12-14   2026-12-15 10:35     2   2026-12-11 .. 2026-12-14    success  (cleared by hand)
2026-12-15   2026-12-16 02:00     1   2026-12-12 .. 2026-12-15    success
```

### testهای آخرین build

```text
source reconciliation   payments, December: source 212480, bronze FINAL 212480   PASS
unique                  stg_payments.payment_id                                  PASS
unique                  stg_account_holders (account_id, customer_id)            PASS
not_null                silver_payments.payment_id                               PASS
not_null                gold_monthly_payments.month                              PASS
```

## علت کدام است؟

1. **کدام علت با همه‌ی شاهدها می‌خواند؟**
   - [ ] نسخه‌های تکراری Bronze هنوز merge نشده و دو بار جمع می‌شوند
   - [ ] مدل Silver بدون staging view مستقیم از جدول Bronze می‌خواند
   - [ ] اجرای دوباره‌ی یک روز همان ردیف‌ها را بار دیگر اضافه کرده است
   - [ ] چند پرداخت در منبع پاک شده و هنوز در warehouse مانده‌اند
   - [x] یک join در Silver پرداخت‌های حساب‌های چنددارنده را تکثیر می‌کند
   - [ ] واحد یا ارز مبلغ بخشی از ردیف‌ها در منبع عوض شده است

   *Answer:* جدول `silver.payments` ۴٬۳۱۰ ردیف بیشتر از تعداد `payment_id`هایش دارد. مدل پرداخت‌ها را با `account_id` به دارندگان حساب join می‌کند و از ۹ دسامبر بعضی حساب‌ها دارنده‌ی دوم دارند، پس پرداخت آن‌ها دو ردیف می‌شود. پرداخت‌های ۶ دسامبر به بعد هنوز در پنجره‌ی سه‌روزه بودند و دوباره ساخته شدند؛ ردیف‌های قدیمی‌تر دست نخوردند و ماه‌های قبل درست ماندند.

2. **کدام شاهد به‌تنهایی «پرداخت‌هایی در منبع پاک شده‌اند» را رد می‌کند؟**
   - [ ] جمع چهار ماه در منبع و Gold
   - [ ] دسامبر به تفکیک بازه‌ی روز
   - [x] شمارش دسامبر در هر لایه
   - [ ] اجراهای dbt در نیمه‌ی دسامبر

   *Answer:* حذف در منبع را loader نمی‌بیند، پس اگر حذفی بود تعداد `payment_id` در warehouse از منبع بیشتر می‌شد. هر دو ۲۱۲٬۴۸۰ است. دو شاهد اول فقط نشان می‌دهند Gold بیشتر است، نه اینکه چرا.

3. **کدام تغییر جلوی تکرارش را می‌گیرد؟**
   - [x] نگه داشتن grain پرداخت در join و test یکتایی `payment_id` در Silver
   - [ ] افزودن `SELECT DISTINCT` به مدل Silver تا ردیف‌های تکراری حذف شوند
   - [ ] اجرای full refresh شبانه تا Silver همیشه از اول و یک‌دست ساخته شود
   - [ ] مقایسه‌ی جمع Gold با منبع بعد از انتشار و فرستادن هشدار برای اختلاف

   *Answer:* مدل باید برای هر پرداخت یک ردیف بدهد؛ مثلاً فقط دارنده‌ی `primary` را join کند، یا رابطه‌ی چنددارنده را در bridge table جدا نگه دارد. test یکتایی با `severity` پیش‌فرض ساخت Gold را متوقف می‌کند. `DISTINCT` کمکی نمی‌کند، چون دو ردیف `customer_id` متفاوت دارند. full refresh پرداخت‌های ماه‌های قبلِ این حساب‌ها را هم تکثیر می‌کند. مقایسه‌ی بعد از انتشار خوب است، ولی عدد غلط پیش از آن دیده شده. دسامبر را هم باید دوباره بسازید؛ مثلاً در جدول staging و با `REPLACE PARTITION`.

4. **ماه دیگری Gold باز ۲٪ بالاتر از منبع است، ولی `silver.payments` برای هر `payment_id` یک ردیف دارد و تعداد `payment_id`ها از تعداد ردیف‌های منبع بیشتر است. کدام علت دوباره مطرح می‌شود و چه چیزی را بررسی می‌کنید؟**

   *Answer:* تکثیر با join دیگر نمی‌خواند، چون ردیف‌ها یکتا هستند. حالا حذف فیزیکی در منبع محتمل است: loader ردیف پاک‌شده را نمی‌بیند. فهرست `id`های همان ماه را از منبع و Bronze مقایسه کنید و ببینید ردیف‌های اضافه چه وقت ساخته شده‌اند و تیم منبع با آن‌ها چه کرده است.

## حل پرونده

| علت | شاهدی که تکلیفش را روشن می‌کند |
|---|---|
| تکراری‌های merge نشده | شمارش لایه‌ها: تکراری در `bronze.payments` هست، ولی staging دقیقاً ۲۱۲٬۴۸۰ ردیف دارد |
| خواندن مستقیم از Bronze | فایل مدل: همه‌ی ورودی‌ها staging view هستند |
| اجرای دوباره‌ی یک روز | اجراهای dbt: ۱۴ دسامبر دو بار اجرا شده، ولی `delete_insert` همان کلیدها را جایگزین می‌کند و اختلاف بعد از آن روز هم بیشتر می‌شود |
| حذف در منبع | شمارش لایه‌ها: تعداد `payment_id` با منبع برابر است |
| تکثیر با join دارندگان | شمارش لایه‌ها همراه فایل مدل و جدول دارندگان: ردیف اضافه فقط در Silver، join روی `account_id` و دارنده‌ی دوم از ۹ دسامبر |
| تغییر واحد یا ارز | شمارش لایه‌ها: با یک ردیف برای هر پرداخت، جمع همان ۴۴۷٬۲۰۰ منبع است |

**چرا هیچ‌چیز قرمز نشد؟** مقایسه‌ی منبع تا Bronze درست بود، چون مشکل بعد از آن است. test یکتایی روی staging هم درست بود. هیچ testی نمی‌پرسید که `silver.payments` هنوز برای هر پرداخت یک ردیف دارد یا نه.

**در ادامه‌ی راه:**

- رابطه‌ی چنددارنده و وزن در [Kimball ۱۰](../../content/books/the-data-warehouse-toolkit/chapters/10-financial-services.md#بررسی-dimension-چندمقداری-و-وزن).
- قیدهایی که جلوی انتشار داده‌ی نامعتبر را می‌گیرند در [DEDP ۹](../../content/books/data-engineering-design-patterns/chapters/09-data-quality-design-patterns.md#الگو-constraints-enforcer-pp-281284).
- وقتی یک متریک دو عدد دارد، [مسئله‌ی تعریف متریک](../problems/one-metric-many-definitions.md).
