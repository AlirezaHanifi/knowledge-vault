# یک LSM-tree کوچک

یک storage engine کامل و کوچک LSM در حدود ۲۰۰ خط: write-ahead log، memtable، SSTableهایی که به شکل فایل مرتب با sparse index نوشته می‌شوند، یعنی یک ورودی برای هر بلوک ۱۶ کلیدی، Bloom filter برای هر SSTable، compaction از نوع size-tiered، tombstone برای حذف، و بازیابی بعد از crash با replay کردن WAL. یک workload نامتوازن هر خواندن را با یک dict مرجع مقایسه می‌کند.

*این آزمایش بخش «ذخیره‌سازی log-structured» از ویراست دوم DDIA را نشان می‌دهد (صص. ۱۱۸–۱۲۵). پیاده‌سازی مال خود vault است.*

## اجرا

با Python 3.10 یا جدیدتر، فقط کتابخانه‌ی استاندارد، و قطعی با seed ثابت:

```sh
python3 lsm.py
```

خروجی برنامه انگلیسی است، چون بیشتر ترمینال‌ها متن راست‌به‌چپ را درست نشان نمی‌دهند.

## خروجی مورد انتظار

```text
Workload: 30,000 writes (5% deletes) over 5,000 keys, memtable limit 500
  SSTables on disk now:         2
  compactions run:              17
  write amplification:          4.09x (bytes written to disk / bytes written by the application)
  SSTable reads per get, without Bloom filters  1.91
  SSTable reads per get, with Bloom filters     0.45
  Bloom false-positive rate:    0.94% (10 bits/key, 7 hashes)

Crash: lost 245 memtable entries; replayed 258 WAL records; all 4901 keys correct after recovery: True
```

## به چه چیزی نگاه کنید

- مقدار write amplification حدود ۴ برابر است: هر نوشتن منطقی یک بار در WAL، یک بار در SSTable هنگام flush و دوباره در هر compactionی که بازنویسی‌اش می‌کند نوشته می‌شود.
- فیلتر Bloom تعداد SSTableهایی را که هر جست‌وجو می‌خواند حدود ۴ برابر کم می‌کند؛ بیشتر این صرفه‌جویی از کلیدهایی می‌آید که وجود ندارند.
- نرخ false positive اندازه‌گیری‌شده، حدود ۱٪، با عدد کتاب برای ۱۰ بیت به ازای هر کلید می‌خواند.
- بعد از یک crash شبیه‌سازی‌شده، memtable از روی WAL دوباره ساخته می‌شود و همه‌ی کلیدها درست خوانده می‌شوند.

## تمرین: نوشتن compaction

تابع `compact` در `exercise.py` چند segment مرتب را به یک segment تبدیل می‌کند (ص. ۱۲۱). قاعده‌ها در docstring همان فایل آمده‌اند؛ آن را بنویسید تا همه‌ی سنجش‌ها `pass` شوند. فایل‌های `lsm.py` و `check.py` بخشی از جواب را در خود دارند، پس تا حل نکرده‌اید بازشان نکنید.

```sh
python3 check.py
```

پیش از نوشتن تابع، خروجی این است:

```text
exercise.py is not written yet: write compact(), then run python3 check.py again.
```

برای برگشتن به نقطه‌ی شروع:

```sh
git checkout exercise.py
```

<details><summary>راهنمای ۱: کدام مقدار برنده است؟</summary>

ترتیب لیست `segments` تنها چیزی است که سن هر مقدار را می‌گوید. برای هر کلید فقط یک رکورد باید بماند، و خروجی هم خودش یک segment است.

</details>

<details><summary>راهنمای ۲: مفهوم tombstone</summary>

رکورد حذف هم یک مقدار است و مثل بقیه با مقدارهای قدیمی‌تر رقابت می‌کند. اگر زود کنارش بگذارید، مقدار قدیمی‌تر دوباره دیده می‌شود.

</details>

<details><summary>راهنمای ۳: کی می‌شود tombstone را دور ریخت؟</summary>

تنها کار tombstone پوشاندن مقدارهای قدیمی‌تر است. بپرسید آیا بیرون از این merge هنوز چیزی قدیمی‌تر هست؛ پارامتر `includes_oldest` همین را می‌گوید.

</details>

برای اجرای همین سنجش‌ها روی جوابی که در `check.py` آمده:

```sh
python3 check.py --solution
```

## پیوندها

- یادداشت فصل: [فصل ۴: ذخیره‌سازی و بازیابی](../../chapters/04-storage-and-retrieval.md)، بخش «ذخیره‌سازی log-structured»، صص. ۱۱۸–۱۲۵
- در مرورگر: [درون یک LSM-tree](../../widgets/04-lsm-tree.html)
