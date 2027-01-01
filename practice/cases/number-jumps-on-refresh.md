---
title: "عدد داشبورد با هر refresh عوض می‌شود"
lang: fa
order: 3
symptoms: "number changes on every refresh؛ dashboard shows two different values؛ flickering metric؛ عدد با refresh عوض می‌شود؛ دو نفر دو عدد می‌بینند؛ داشبورد هر بار یک چیز می‌گوید"
description: "یک کارت داشبورد گاهی ۳۰۹٬۱۱۸ و گاهی ۲۶۵٬۹۰۴ نشان می‌دهد. هیچ‌کس چیزی را عوض نکرده است."
---

# عدد داشبورد با هر refresh عوض می‌شود

این پرونده ساخته‌ی vault است و عددهایش ساختگی‌اند. ماجرا روی [پلتفرم مرجع](../reference-stack.md) می‌گذرد.

## ماجرا

امروز ۲ ژانویه است. کارت «تعداد پرداخت‌های ۷ روز اخیر»، از ۲۶ دسامبر تا ۱ ژانویه، با هر refresh یکی از دو عدد را نشان می‌دهد. مدیر محصول یکی را دیده و تحلیلگر دیگری را.

جدول `gold.daily_payments` هر شب با dbt ساخته می‌شود: partition ماه `run_date` از نو ساخته و با `REPLACE PARTITION` جایگزین می‌شود. داشبورد، مثل همه‌ی کاربران، از SQL proxy کوئری می‌زند. هیچ task قرمزی در Airflow نیست.

## شاهدها

هر کدام را که لازم دارید باز کنید. ترتیبشان مهم نیست و بعضی‌ها فقط یک علت را کنار می‌گذارند.

### شش refresh پشت سر هم

```text
at         card value
09:12:04       309118
09:12:19       265904
09:12:31       265904
09:12:47       309118
09:13:02       265904
09:13:15       309118
```

### کوئری کارت و تعریف جدول

```sql
SELECT sum(payments)
FROM gold.daily_payments
WHERE day BETWEEN '2026-12-26' AND '2027-01-01';

CREATE TABLE gold.daily_payments
(day Date, merchant_id UInt64, payments UInt64, built_at DateTime)
ENGINE = ReplicatedReplacingMergeTree('/clickhouse/tables/gold/daily_payments', '{replica}', built_at)
PARTITION BY toYYYYMM(day)
ORDER BY (day, merchant_id);
```

### لاگ کوئری‌های کارت

از `system.query_log` هر دو سرور، فقط کوئری همین کارت:

```text
event_time   hostname   type          read_rows   query_duration_ms
09:12:04     ch-1       QueryFinish       63408                  21
09:12:19     ch-2       QueryFinish       54966                  19
09:12:31     ch-2       QueryFinish       54966                  17
09:12:47     ch-1       QueryFinish       63408                  20
09:13:02     ch-2       QueryFinish       54966                  18
09:13:15     ch-1       QueryFinish       63408                  22
```

### دو بار اجرای شمارش از راه proxy

همان بازه‌ی کارت، دو اجرا با چند ثانیه فاصله:

```text
run   count()   count() with FINAL
  1     58312                58312
  2     49870                49870
```

### اجراهای Airflow امروز و دیروز

```text
dag                     run_date     started            finished   state     try
gold_daily_payments     2026-12-31   2027-01-01 02:30   02:31:04   success     1
gold_daily_payments     2027-01-01   2027-01-02 02:30   02:31:10   success     1
dbt task instances running between 09:00 and 09:15 on 2027-01-02: 0
```

لاگ اجرای دوم:

```text
02:31:09  insert_overwrite gold.daily_payments: REPLACE PARTITION 202701
02:31:10  tests: not_null, unique(day, merchant_id)  PASS
```

### صف replication در ساعت ۹:۱۳:۱۴

از `system.replication_queue` هر دو سرور، گروه‌شده بر اساس جدول. سرور و جدولی که در خروجی نیست صف خالی دارد. loader جدول `payments` در دقیقه‌ی ۱۰ هر ساعت اجرا می‌شود.

```text
hostname  table                 type           entries  oldest create_time    max num_tries  max num_postponed
ch-2      bronze.payments       GET_PART             4  2027-01-02 09:13:11               0                  1
ch-2      bronze.payments       MERGE_PARTS          2  2027-01-02 09:13:12               0                  1
ch-2      gold.daily_payments   REPLACE_RANGE        1  2027-01-02 02:31:09               0               5120
```

## علت کدام است؟

1. **کدام علت با همه‌ی شاهدها می‌خواند؟**
   - [ ] یک اجرای dbt همان لحظه ردیف‌ها را پاک و دوباره می‌نویسد
   - [ ] ابزار BI بین نتیجه‌ی cacheشده و نتیجه‌ی تازه جابه‌جا می‌شود
   - [x] یک replica نسخه‌ی تازه‌ی این جدول را هنوز اعمال نکرده است
   - [ ] نسخه‌های merge نشده بدون `FINAL` گاهی دو بار جمع می‌شوند
   - [ ] کوئری کارت قطعی نیست و ردیف‌های مساوی را جور دیگر می‌چیند
   - [ ] پرداخت‌های late پشت سر هم می‌رسند و عدد را عوض می‌کنند

   *Answer:* هر بار که کوئری به `ch-1` رفته عدد ۳۰۹٬۱۱۸ است و هر بار که به `ch-2` رفته ۲۶۵٬۹۰۴. روی `ch-2` عملیات `REPLACE_RANGE` همین جدول از ۰۲:۳۱ منتظر مانده، یعنی partition ژانویه آنجا اعمال نشده و کارت فقط روزهای دسامبر را جمع می‌زند.

2. **کدام شاهد به‌تنهایی «نتیجه از cache ابزار BI می‌آید» را رد می‌کند؟**
   - [ ] شش refresh پشت سر هم
   - [x] لاگ کوئری‌های کارت
   - [ ] صف replication در ساعت ۹:۱۳:۱۴
   - [ ] اجراهای Airflow امروز و دیروز

   *Answer:* هر refresh یک کوئری واقعی در warehouse دارد که ردیف خوانده است. خود عددهای refresh نمی‌گویند از کجا آمده‌اند.

3. **کدام تغییر جلوی تکرارش را می‌گیرد؟**
   - [ ] بیشتر کردن عمر cache در BI تا همه برای مدتی همان عدد را ببینند
   - [ ] فرستادن همه‌ی کوئری‌ها به `ch-1` تا فقط یک نسخه از داده دیده شود
   - [ ] خواندن کارت از view با `FINAL` تا نسخه‌های تکراری حذف شوند
   - [x] هشدار صف هر جدول و کنار گذاشتن replica عقب‌مانده در proxy

   *Answer:* proxy باید سلامت داده را هم بسنجد، نه فقط روشن بودن سرور را، و هشدار باید بگوید کدام جدول روی کدام replica مانده است. cache ممکن است همان عدد ناقص را نگه دارد. یک سرور برای همه availability را از بین می‌برد و صف گیرکرده می‌ماند. کلمه‌ی `FINAL` فقط نسخه‌هایی را یکی می‌کند که روی همان سرور هستند و partition نرسیده را نمی‌آورد. برای رفع امروز، ستون‌های `postpone_reason` و `last_exception` همان ردیف صف را بخوانید.

4. **روز دیگری عدد کارتی باز بین دو مقدار می‌پرد. صف هر دو replica خالی است و لاگ کوئری نشان می‌دهد `ch-1` به‌تنهایی هر دو عدد را داده است. در آن ساعت هیچ taskی در حال نوشتن نیست. کدام علت دوباره مطرح می‌شود؟**

   *Answer:* تفاوت دو replica دیگر نمی‌خواند، چون یک سرور هر دو عدد را داده. چیزی هم در حال نوشتن نیست، پس کوئری غیرقطعی محتمل است؛ مثلاً `row_number` با مقدارهای مساوی یا `LIMIT` بدون ترتیب کامل. متن کوئری را بخوانید و ببینید ترتیبش یکتا هست یا نه.

## حل پرونده

| علت | شاهدی که تکلیفش را روشن می‌کند |
|---|---|
| نوشتن dbt در همان لحظه | اجراهای Airflow: بین ۹:۰۰ و ۹:۱۵ هیچ task از dbt اجرا نمی‌شد |
| cache ابزار BI | لاگ کوئری: هر refresh یک کوئری تازه در warehouse دارد |
| عقب بودن یک replica | لاگ کوئری همراه صف replication: عدد کوچک‌تر همیشه از `ch-2` است و همین جدول آنجا در صف مانده |
| تکراری‌های بدون `FINAL` | شمارش از راه proxy: با `FINAL` و بدون آن در هر اجرا برابر است |
| کوئری غیرقطعی | کوئری کارت: یک `sum` ساده بدون ترتیب و window |
| داده‌ی late | شش refresh: عدد بالا و پایین می‌رود و فقط دو مقدار دارد، در حالی که چیزی نوشته نمی‌شود |

**چرا هیچ‌چیز قرمز نشد؟** اجرای dbt روی replicaیی که در آن نوشت موفق بود و testهایش همان‌جا گذشتند. هر دو سرور روشن بودند و به کوئری جواب می‌دادند، پس از نگاه proxy سالم بودند.

**در ادامه‌ی راه:**

- خواندن از replica عقب‌مانده و عقب رفتن عدد در [DDIA ۶](../../content/books/designing-data-intensive-applications/chapters/06-replication.md#مشکلهای-replication-lag).
- سنجیدن کهنگی replicaها در [DDIA ۶](../../content/books/designing-data-intensive-applications/chapters/06-replication.md#مفهوم-monitoring-کهنگی-pp-234235).
- جایگزین کردن امن یک ماه در [مسئله‌ی rerun و backfill](../problems/rerun-and-backfill.md).
