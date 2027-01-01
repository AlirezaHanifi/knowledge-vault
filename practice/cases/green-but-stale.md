---
title: "DAG هر ساعت سبز است و جدول جلو نمی‌رود"
lang: fa
order: 4
symptoms: "dag is green but no new data؛ table stopped updating؛ zero rows loaded every run؛ داده‌ی تازه نمی‌آید؛ همه‌چیز سبز است ولی جدول مانده؛ آخرین ردیف مال چند روز پیش است"
description: "آخرین انتقال در warehouse مال ۳۰ دسامبر است و DAG هر ساعت موفق می‌شود."
---

# DAG هر ساعت سبز است و جدول جلو نمی‌رود

این پرونده ساخته‌ی vault است و عددهایش ساختگی‌اند. ماجرا روی [پلتفرم مرجع](../reference-stack.md) می‌گذرد.

## ماجرا

امروز ۲ ژانویه است. تیم ریسک می‌گوید در گزارش انتقال‌ها بعد از ظهر ۳۰ دسامبر چیزی نیست. جدول `bronze.transfers` هر ساعت، در دقیقه‌ی ۲۰، از read replica دیتابیس محصول load می‌شود. cursor هر اجرا بزرگ‌ترین `update_date` ردیف‌هایی است که تا آن وقت خوانده شده.

هیچ task قرمزی در Airflow نیست و کسی برای این جدول هشداری نگرفته است.

## شاهدها

هر کدام را که لازم دارید باز کنید. ترتیبشان مهم نیست و بعضی‌ها فقط یک علت را کنار می‌گذارند.

### لاگ loader جدول transfers

```text
run                state     try   rows_extracted   duration_s
2026-12-30 11:20   success     1             1066           41
2026-12-30 12:20   success     1             1102           43
2026-12-30 13:20   success     1             1187           44
2026-12-30 14:20   success     1             1140           42
2026-12-30 15:20   success     1                0           12
2026-12-30 16:20   success     1                0           11
...                every hourly run: success, try 1, 0 rows
2027-01-02 08:20   success     1                0           12
```

### کوئری روی replica منبع

با همان اتصال loader، امروز ساعت ۹:۰۵:

```sql
SELECT date(created_at) AS day, count(*), max(created_at)
FROM transfers
WHERE created_at >= '2026-12-29'
GROUP BY 1 ORDER BY 1;
```

```text
day          count   max
2026-12-29   25102   2026-12-29 23:59:58
2026-12-30   24877   2026-12-30 23:59:55
2026-12-31   19450   2026-12-31 23:59:49
2027-01-01   16220   2027-01-01 23:59:52
2027-01-02    6104   2027-01-02 09:04:57
```

### فایل YAML جدول و تاریخچه‌اش

```yaml
source: oltp_a
table: transfers
columns: [id, from_account_id, to_account_id, amount, channel, created_at, update_date]
schedule: "20 * * * *"
retries: 3
write_disposition: append
incremental:
  cursor: update_date
```

```text
9c1f2ab  2026-12-30 11:42  add column channel to transfers   (deployed 11:55)
41d0e7c  2026-10-06 15:10  raise retries for transfers
```

### جدول‌های انتقال در ClickHouse

```text
database.table      engine                         last insert           inserts since 12-30 15:00
bronze.transfers    ReplicatedReplacingMergeTree   2026-12-30 14:21:06   0
(only other match: silver.transfers, built by dbt from bronze.transfers)
```

### پروفایل Bronze بر اساس update_date

```sql
SELECT toStartOfMonth(update_date) AS month, count(), min(created_at), max(created_at)
FROM bronze.transfers FINAL
WHERE update_date >= '2026-10-01'
GROUP BY month ORDER BY month;
```

```text
month        count()   min(created_at)       max(created_at)
2026-10-01    712440   2026-09-30 23:41:10   2026-10-31 23:59:57
2026-11-01    733905   2026-10-31 23:38:02   2026-11-30 23:59:59
2026-12-01    721288   2026-11-30 23:44:19   2026-12-30 14:19:57
2027-12-01         1   2026-12-30 14:07:11   2026-12-30 14:07:11
```

### بررسی شبانه‌ی dbt

```text
2027-01-02 02:00  source freshness  transfers  loaded_at: update_date  warn after 6h  PASS
2027-01-02 02:04  dbt build         silver.transfers + tests   PASS
```

## علت کدام است؟

1. **کدام علت با همه‌ی شاهدها می‌خواند؟**
   - [ ] دیتابیسی که loader از آن می‌خواند از ۳۰ دسامبر متوقف شده است
   - [ ] فایل YAML خراب شده و DAG این جدول دیگر ساخته نمی‌شود
   - [ ] جدول منبع تغییر نام داده یا به جای دیگری منتقل شده است
   - [x] یک ردیف با `update_date` در آینده cursor را جلو برده است
   - [ ] ردیف‌ها در جدول یا partition دیگری از warehouse نوشته می‌شوند
   - [ ] از بعدازظهر ۳۰ دسامبر در منبع انتقالی ثبت نشده است

   *Answer:* یک ردیف که ۳۰ دسامبر ساعت ۱۴:۰۷ ساخته شده `update_date` دسامبر ۲۰۲۷ دارد. اجرای ۱۴:۲۰ آن را خواند و cursor تا همان‌جا جلو رفت. از آن به بعد هیچ ردیف عادی از cursor تازه‌تر نیست، پس هر اجرا درست و موفق صفر ردیف برمی‌دارد.

2. **کدام شاهد به‌تنهایی «replica منبع متوقف شده» را رد می‌کند؟**
   - [ ] لاگ loader جدول transfers
   - [x] کوئری روی replica منبع
   - [ ] جدول‌های انتقال در ClickHouse
   - [ ] بررسی شبانه‌ی dbt

   *Answer:* روی همان replica و با همان اتصال، ردیف‌هایی تا چند ثانیه پیش از کوئری دیده می‌شوند. صفر ردیف در لاگ به‌تنهایی هم با replica متوقف می‌خواند و هم با چند علت دیگر.

3. **کدام تغییر جلوی تکرارش را می‌گیرد؟**
   - [ ] برگرداندن دستی cursor به ۳۰ دسامبر و خواندن دوباره‌ی داده‌ی جامانده
   - [ ] سخت‌تر کردن آستانه‌ی freshness روی `max(update_date)` به یک ساعت
   - [ ] قرمز کردن task و retry آن هر وقت یک اجرا صفر ردیف می‌خواند
   - [x] سقف خواندن برابر پایان بازه‌ی run و شمارش ردیف‌های جلوتر از آن

   *Answer:* با سقف، مقدار آینده هیچ‌وقت وارد cursor نمی‌شود و شمارش ردیف‌های کنارگذاشته آن‌ها را به تیم منبع نشان می‌دهد تا درستشان کند. در dlt این سقف را در خود کوئری بگذارید؛ `end_value` برای backfill است و cursor زنده را جلو نمی‌برد. برگرداندن cursor امروز لازم است، ولی بدون سقف همان ردیف دوباره خوانده می‌شود و cursor دوباره جلو می‌پرد. مقدار آینده از هر آستانه‌ی freshness روی `update_date` می‌گذرد. صفر ردیف برای جدول کم‌کار یا ساعت خلوت عادی است و retry همان پنجره را دوباره می‌خواند.

4. **بار دیگری همه‌ی جدول‌های ساعتی همین منبع از حدود یک ساعت صفر ردیف می‌خوانند و کوئری روی replica هم بعد از آن ساعت چیزی ندارد، ولی محصول کار می‌کند. کدام علت دوباره مطرح می‌شود و چه می‌کنید؟**

   *Answer:* توقف replica حالا محتمل‌ترین است. یک ردیف غلط معمولاً cursor یک جدول را خراب می‌کند و داده‌ی replica را از کوئری پنهان نمی‌کند. lag همان replica را از صاحب منبع بپرسید، و بعد از رسیدن آن ببینید اجراهای بعدی همه‌ی ردیف‌های جامانده را برداشته‌اند یا نه.

## حل پرونده

| علت | شاهدی که تکلیفش را روشن می‌کند |
|---|---|
| replica متوقف منبع | کوئری روی replica: ردیف‌ها تا امروز ۹:۰۴ هست |
| DAG ناپدید به‌خاطر YAML | لاگ loader: اجراها هر ساعت انجام می‌شوند؛ commit همان روز هم سه اجرای سالم بعد از خود داشته |
| تغییر نام یا جابه‌جایی جدول | کوئری روی replica: همان جدولی که در YAML است ردیف تازه دارد |
| ردیف آینده و cursor | پروفایل Bronze همراه لاگ loader و YAML: یک ردیف در دسامبر ۲۰۲۷، cursor روی همان ستون و صفر ردیف از اجرای بعد |
| نوشتن در جای دیگر | لاگ loader: چیزی extract نشده که جایی نوشته شود |
| نبود فعالیت در منبع | کوئری روی replica: هر روز هزاران انتقال ثبت شده |

**چرا هیچ‌چیز قرمز نشد؟** اجرای بدون ردیف برای loader موفقیت است. بررسی freshness هم بزرگ‌ترین `update_date` را می‌سنجد و آن مقدار در آینده است، پس جدول همیشه تازه به نظر می‌رسد. برای رفع امروز، cursor زنده را اصلاح کنید و بازه‌ی جامانده را دوباره بخوانید؛ backfill به‌تنهایی به cursor دست نمی‌زند.

**در ادامه‌ی راه:**

- بارگذاری incremental و ستون delta در [DEDP ۲](../../content/books/data-engineering-design-patterns/chapters/02-data-ingestion-design-patterns.md#الگو-incremental-loader-pp-1216).
- خطر تکیه بر timestamp برای ترتیب در [DDIA ۹](../../content/books/designing-data-intensive-applications/chapters/09-the-trouble-with-distributed-systems.md#مفهوم-timestamp-برای-ترتیب-رویدادها-pp-362364).
- وقتی ردیف‌ها واقعاً دیر می‌رسند، [مسئله‌ی late data](../problems/late-data.md).
