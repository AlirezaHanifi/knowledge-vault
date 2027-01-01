---
title: "تاریخچه‌ی dimension"
lang: fa
order: 4
symptoms: "last year's report changed؛ customer segment history lost؛ slowly changing dimension؛ گزارش پارسال عوض شده؛ تاریخچه‌ی مشتری نداریم"
description: "مشتری segment عوض کرده و گزارش پارسال هم عوض شده است. کدام تاریخ را نگه داریم، از کجا بیاوریمش و چطور به fact وصلش کنیم."
---

# تاریخچه‌ی dimension

این صفحه برداشت خود vault از چند کتاب است، نه خلاصه‌ی یکی از آن‌ها. مثال‌ها روی [پلتفرم مرجع](../reference-stack.md) نوشته شده‌اند.

## نشانه‌ها

- **گزارش پارسال** امروز عدد دیگری می‌دهد و کسی به آن دست نزده است.
- **دو تیم** فروش یک segment را متفاوت می‌گویند و هر دو query درست‌اند.
- **تعداد مشتری** بعد از نگه داشتن تاریخچه بیشتر از واقعیت شده است.
- **مدل پیش‌بینی** در آموزش عالی و در production ضعیف است، چون ویژگی‌ها از آینده آمده‌اند.

## اول این‌ها را بپرسید

1. پرسش کسب‌وکار کدام است: «آن روز چه بود؟» یا «با دسته‌بندی امروز چه می‌شد؟»
2. منبع تاریخچه دارد یا فقط آخرین وضع را؟
3. تغییر واقعی است یا اصلاح یک اشتباه؟ تاریخ تولد غلط نباید نسخه‌ی تاریخی بسازد.
4. چند وقت یک بار و در چند ستون عوض می‌شود؟

## راه‌ها

| راه | گزارش گذشته | هزینه | منبع |
|---|---|---|---|
| بازنویسی، یا type 1 | با وضع امروز | تاریخ از دست می‌رود و برگشتن از آن سخت است | [Kimball ۵](../../content/books/the-data-warehouse-toolkit/chapters/05-procurement.md#نوع-یک-بازنویسی) |
| ردیف تازه برای هر نسخه، یا type 2 | با وضع همان روز | رشد جدول، join با زمان، شمارش با کلید پایدار | [Kimball ۵](../../content/books/the-data-warehouse-toolkit/chapters/05-procurement.md#نوع-دو-افزودن-ردیف-تازه)، [DEDP ۵](../../content/books/data-engineering-design-patterns/chapters/05-data-value-design-patterns.md#راهحل-pp-116118) |
| جدول تاریخچه‌ی جدا، یا type 4 در DEDP | با وضع همان روز، از جدول دوم | دو جدول که باید با هم بخوانند | [DEDP ۵](../../content/books/data-engineering-design-patterns/chapters/05-data-value-design-patterns.md#راهحل-pp-116118) |
| هر دو نگاه کنار هم، یا type 6 و 7 | هر کدام که گزارش بخواهد | دو نام برای یک ویژگی و خطر اشتباه گرفتنشان | [Kimball ۵](../../content/books/the-data-warehouse-toolkit/chapters/05-procurement.md#تکنیکهای-hybrid-برای-slowly-changing-dimension) |
| نگه داشتن رویدادهای تغییر | هر نگاهی که بعداً لازم شود | باید وضع را از رویدادها ساخت | [DDIA ۳](../../content/books/designing-data-intensive-applications/chapters/03-data-models-and-query-languages.md#الگوی-event-sourcing-و-cqrs) |

## کتاب‌ها کجا اختلاف دارند

### نوع ۴ دو معنا دارد

در Kimball، type 4 یعنی جدا کردن ویژگی‌های پرتغییر در یک mini-dimension ([Kimball ۵](../../content/books/the-data-warehouse-toolkit/chapters/05-procurement.md#نوع-چهار-افزودن-mini-dimension)). در DEDP یعنی وضع فعلی در یک جدول و قبلی‌ها در جدول تاریخچه ([DEDP ۵](../../content/books/data-engineering-design-patterns/chapters/05-data-value-design-patterns.md#راهحل-pp-116118)). شماره را در مستندات تیم به کار نبرید؛ بنویسید چه ردیفی کجا می‌ماند.

### کلید تازه برای هر نسخه یا join با بازه؟

کتاب Kimball به هر نسخه surrogate key می‌دهد و هنگام load آن را روی fact می‌نشاند؛ بعد از آن هر کوئری یک join ساده دارد. در مثال‌های DEDP خود کوئری تاریخ fact را با بازه‌ی اعتبار می‌سنجد.

**چه چیزی تعیین می‌کند:** این‌که سختی را چه کسی تحمل کند. با surrogate key، بار روی ETL است و fact باید بعد از dimension ساخته شود. با join بازه‌ای، هر نویسنده‌ی کوئری باید شرط زمان را درست بنویسد و فراموش کردنش بی‌صدا عدد غلط می‌دهد. اگر analystها مستقیم SQL می‌نویسند، راه اول امن‌تر است.

### تاریخچه را بسازیم یا نگه داریم؟

روش SCD از دو عکس پشت سر هم می‌فهمد چیزی عوض شده. در event sourcing خود تغییر، با دلیلش، ثبت اصلی است ([DDIA ۳](../../content/books/designing-data-intensive-applications/chapters/03-data-models-and-query-languages.md#الگوی-event-sourcing-و-cqrs)). اگر صاحب منبع شما نیستید معمولاً فقط راه اول را دارید؛ ولی بدانید تغییرهایی که میان دو عکس رفته و برگشته‌اند دیده نمی‌شوند.

## در پلتفرم مرجع

بیشتر جدول‌های Bronze با `ReplacingMergeTree` ساخته شده‌اند و بعد از merge فقط آخرین نسخه‌ی هر ردیف را دارند. پس اول تصمیم بگیرید تاریخچه‌ی کدام جدول لازم است و آن را از همان روز append-only کنید؛ نسخه‌ای که merge شده برنمی‌گردد. تاریخچه در ClickHouse از راه snapshotهای dbt هم گران درمی‌آید، چون هر تغییر یک mutation است. با جدول append-only می‌شود بازه‌ها را ساخت:

```sql
SELECT customer_id, segment,
       update_date AS valid_from,
       leadInFrame(update_date, 1, toDateTime('2100-01-01'))
         OVER (PARTITION BY customer_id ORDER BY update_date
               ROWS BETWEEN CURRENT ROW AND UNBOUNDED FOLLOWING) AS valid_to
FROM (
  SELECT customer_id, segment, update_date,
         lagInFrame(segment) OVER (PARTITION BY customer_id ORDER BY update_date
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS prev,
         row_number() OVER (PARTITION BY customer_id ORDER BY update_date) AS rn
  FROM bronze.customers_history   -- append-only: هر نسخه‌ای که loader دیده
)
WHERE rn = 1 OR segment != prev;
```

- **ردیف‌هایی که segment در آن‌ها عوض نشده** کنار می‌روند، وگرنه هر تغییر شماره تلفن یک نسخه می‌سازد.
- **بازه** از سمت چپ بسته و از سمت راست باز است تا هیچ لحظه‌ای به دو نسخه نخورد.
- **تاریخ پیش از append-only شدن جدول** وجود ندارد. این را در مستندات جدول بنویسید تا کسی به آن استناد نکند.

## چک آخر

دو سنجش ساده بیشتر خطاها را می‌گیرد: هیچ مشتری در یک لحظه دو نسخه نداشته باشد، و جمع فروش پیش و پس از join برابر بماند. زیاد شدن جمع یعنی بازه‌ها هم‌پوشانی دارند و کم شدنش یعنی factی نسخه‌ای پیدا نکرده است.

## خودتان را بسنجید

> **In practice:** مدیر فروش می‌پرسد «درآمد مشتری‌های VIP پارسال چقدر بود؟». جدول مشتری تاریخچه‌ی کامل segment را دارد.
>
> **Your turn:** پیش از نوشتن کوئری چه می‌پرسید؟
>
> *Answer:* می‌پرسم «کسانی که پارسال VIP بودند یا کسانی که امروز VIP هستند؟». اولی عملکرد برنامه‌ی VIP را نشان می‌دهد و دومی گذشته‌ی بهترین مشتری‌های امروز را. دومی همیشه خوش‌بینانه‌تر است، چون کسانی را که رشد کرده‌اند انتخاب می‌کند. نام ستون گزارش هم باید همین را بگوید.

## تمرین و ادامه

- **آزمایش:** [تغییر dimension در سه گام](../../content/books/the-data-warehouse-toolkit/lab/05-scd-three-steps/README.md)؛ نوع ۱، نوع ۲ و تغییر دیررسیده با SQL و سنجش خودکار.
- **پرونده:** [جمع دسامبر در Gold بالاتر از منبع است](../cases/gold-above-source.md).
- **مفهوم:** دو نگاه به تاریخچه در [صفحه‌ی مفهوم‌ها](../../concepts.html#slowly-changing-dimension).
- **مسئله‌های نزدیک:** [اجرای دوباره و backfill](rerun-and-backfill.md) و [داده‌ی late](late-data.md).
