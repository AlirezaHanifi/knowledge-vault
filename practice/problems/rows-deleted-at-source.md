---
title: "ردیفی که در منبع حذف شده"
lang: fa
order: 3
symptoms: "warehouse has more rows than source؛ deleted rows still counted؛ hard delete not synced؛ ردیف حذف‌شده هنوز شمرده می‌شود؛ تعداد ردیف از منبع بیشتر است"
description: "منبع ردیف را پاک کرده و warehouse هنوز آن را می‌شمارد. چطور حذف را ببینیم، چطور ثبتش کنیم و کی باید واقعاً پاکش کنیم."
---

# ردیفی که در منبع حذف شده

این صفحه برداشت خود vault از چند کتاب است، نه خلاصه‌ی یکی از آن‌ها. مثال‌ها روی [پلتفرم مرجع](../reference-stack.md) نوشته شده‌اند.

## نشانه‌ها

- **تعداد ردیف** در warehouse کم‌کم از منبع بیشتر می‌شود.
- **پرداخت لغوشده** هنوز در درآمد شمرده می‌شود.
- **همه‌ی jobها سبزند،** چون از دید loader هیچ اتفاقی نیفتاده است.
- **یک شناسه** بعد از failover منبع به ردیف دیگری داده شده است.

## اول این‌ها را بپرسید

1. منبع ردیف را واقعاً پاک می‌کند یا ستونی مثل `deleted_at` را پر می‌کند؟
2. اگر ستون دارد، پر شدنش `update_date` را هم جلو می‌برد؟ اگر نه، cursor آن را نمی‌بیند.
3. حذف چه معنایی دارد: لغو کسب‌وکاری، اصلاح اشتباه، یا درخواست حذف داده‌ی شخصی؟
4. گزارش گذشته باید همان عدد قبلی بماند یا اصلاح شود؟

## راه‌ها

| راه | چه می‌بیند | چه لازم دارد | منبع |
|---|---|---|---|
| حذف نرم در منبع | حذف‌هایی که از مسیر اپلیکیشن انجام شده | همکاری صاحب منبع | [DEDP ۲](../../content/books/data-engineering-design-patterns/chapters/02-data-ingestion-design-patterns.md#پیامدها-pp-1314) |
| خواندن commit log | همه‌ی حذف‌ها، به ترتیب | دسترسی به log و نگه‌داری یک ابزار CDC | [DDIA ۶](../../content/books/designing-data-intensive-applications/chapters/06-replication.md#پیادهسازی-replication-log-pp-206208)، [DDIA ۱۲](../../content/books/designing-data-intensive-applications/chapters/12-stream-processing.md#مفهوم-change-data-capture-pp-503508) |
| مقایسه‌ی دوره‌ای کلیدها | آنچه میان دو مقایسه ناپدید شده | خواندن همه‌ی کلیدها از منبع | [Kimball ۱۹](../../content/books/the-data-warehouse-toolkit/chapters/19-etl-subsystems-and-techniques.md#زیرسیستم-۲-change-data-capture) |
| بارگذاری کامل | وضع امروز، بدون زمان حذف | جدول کوچک | [DEDP ۲](../../content/books/data-engineering-design-patterns/chapters/02-data-ingestion-design-patterns.md#الگو-full-loader-pp-811) |

## کتاب‌ها کجا اختلاف دارند

### وقتی می‌گوییم CDC

در Kimball هر راهی برای پیدا کردن تغییر CDC است، حتی ستون زمان ([Kimball ۱۹](../../content/books/the-data-warehouse-toolkit/chapters/19-etl-subsystems-and-techniques.md#زیرسیستم-۲-change-data-capture)). در DDIA منظور stream همه‌ی نوشتن‌هاست که حذف را هم دارد ([DDIA ۱۲](../../content/books/designing-data-intensive-applications/chapters/12-stream-processing.md#مفهوم-change-data-capture-pp-503508)). در جلسه نپرسید «CDC دارید؟»؛ بپرسید «حذف یک ردیف چه رکوردی می‌سازد؟».

### حذف را نگه داریم یا پاک کنیم؟

کتاب DDIA حذف را هم یک رویداد می‌بیند که به تاریخچه اضافه می‌شود. در DEDP یک الگوی دیگر هم هست که هدفش برعکس است: داده‌ی شخصی باید واقعاً از همه‌ی لایه‌ها برود ([DEDP ۷](../../content/books/data-engineering-design-patterns/chapters/07-data-security-design-patterns.md#حذف-داده)). این دو با هم تعارض دارند، چون Bronze برای نگه داشتن تاریخ خام ساخته شده است.

**چه چیزی تعیین می‌کند:** معنای حذف. لغو و اصلاح به شکل یک رویداد ثبت می‌شوند و ردیف می‌ماند. درخواست حذف داده‌ی شخصی باید Bronze، staging، backup و مدل‌های آموزش‌دیده را هم پوشش بدهد. جدا نگه داشتن ستون‌های شخصی همین کار را کوچک می‌کند.

### چه کسی باید حل کند؟

راه ارزان معمولاً دست تیم منبع است: یک ستون. راه مستقل دست خودتان است: CDC یا مقایسه‌ی کلیدها. کتاب ELHP یادآوری می‌کند که تیم‌ها محلی بهینه می‌کنند ([ELHP ۵](../../content/books/engineering-leadership-the-hard-parts/chapters/05-setting-direction.md#ساختن-همراستایی))، پس هزینه‌ی نبودن آن ستون را به زبان تیم منبع نشان بدهید؛ مثلاً مبلغی که ماه گذشته اشتباه گزارش شد.

## در پلتفرم مرجع

راهی که از همین امروز ممکن است، مقایسه‌ی شبانه‌ی کلیدهاست. کلیدهای زنده‌ی منبع را در یک جدول بریزید و نبودن را به شکل یک رویداد ثبت کنید:

```sql
INSERT INTO silver.payment_deletions (payment_id, detected_at)
SELECT payment_id, now()
FROM silver.payments_view
WHERE payment_id NOT IN (SELECT payment_id FROM staging.source_payment_keys)
  AND payment_id NOT IN (SELECT payment_id FROM silver.payment_deletions)
  AND created_at < toStartOfDay(now());
```

- **زمان ثبت‌شده** زمان کشف است، نه زمان حذف. این فرق را در نام ستون نگه دارید.
- **شرط آخر** ردیف‌های امروز را کنار می‌گذارد، چون شاید پس از گرفتن فهرست کلیدها ساخته شده باشند.
- **پیش از INSERT** تعداد کلیدها را با دیشب بسنجید. فهرست ناقص یعنی حذف شدن دروغین هزاران ردیف؛ اگر افت از یک آستانه بیشتر بود، job بایستد.

## چک آخر

تعداد ردیف و مجموع مبلغ را به تفکیک ماه ساخت، در منبع و Silver مقایسه کنید. سنجشی که بعد از هر load فقط همان بازه را می‌شمارد حذف‌های قدیمی را نمی‌بیند؛ این یکی باید کل بازه را بشمارد. برابر بودن تعداد به‌تنهایی کافی نیست: یک حذف ندیده و یک ردیف تکراری همدیگر را می‌پوشانند.

## خودتان را بسنجید

> **In practice:** تیم منبع ستون `deleted_at` را اضافه کرده، ولی یک اسکریپت نگه‌داری هر سه ماه ردیف‌های قدیمی حذف‌شده را واقعاً پاک می‌کند.
>
> **Your turn:** مقایسه‌ی شبانه‌ی کلیدها را بردارید؟
>
> *Answer:* می‌شود آن را کمتر اجرا کرد، ولی برداشتنش یعنی اعتماد به این‌که هیچ حذفی بیرون از مسیر اپلیکیشن رخ نمی‌دهد. پاک شدن ردیفی که از قبل `deleted_at` داشته مهم نیست. ردیفی مهم است که بدون آن ناپدید شود؛ همان را بشمارید و هشدار بگذارید.

## تمرین و ادامه

- **آزمایش:** [warehouse خراب](../lab/broken-warehouse/README.md) یک حذف پنهان دارد.
- **شبیه‌سازی:** [بارگذاری افزایشی و backfillها](../../content/books/data-engineering-design-patterns/widgets/02-incremental-loader.html).
- **پرونده:** [DAG هر ساعت سبز است و جدول جلو نمی‌رود](../cases/green-but-stale.md).
- **مفهوم:** دو معنای CDC در [صفحه‌ی مفهوم‌ها](../../concepts.html#change-data-capture).
- **مسئله‌ی نزدیک:** [اجرای دوباره و backfill](rerun-and-backfill.md).
