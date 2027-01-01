# مفهوم window بر اساس event time و late event

این آزمایش ۳٬۰۰۰ رویداد را در tumbling windowهای یک‌دقیقه‌ای می‌شمارد. رویدادها معمولاً حدود ۲ ثانیه بعد می‌رسند، ۳ درصدشان از دستگاه‌های آفلاین چند دقیقه بعد می‌آیند، و consumer یک دقیقه از کار می‌افتد و بعد عقب‌ماندگی را جبران می‌کند. windowهای processing time با windowهای event time مقایسه می‌شوند که بعد از مهلت ۵ یا ۶۰ ثانیه بسته می‌شوند و late eventها را یا دور می‌ریزند یا برایشان اصلاحیه منتشر می‌کنند.

*این آزمایش بخش «استدلال درباره‌ی زمان» از ویراست دوم DDIA را نشان می‌دهد (صص. ۵۱۸–۵۲۳). پیاده‌سازی مال خود vault است.*

## اجرا

با Python 3.10 یا جدیدتر، فقط کتابخانه‌ی استاندارد، و قطعی (با seed ثابت):

```sh
python3 windows.py
```

خروجی برنامه انگلیسی است، چون بیشتر ترمینال‌ها متن راست‌به‌چپ را درست نشان نمی‌دهند.

## خروجی مورد انتظار

```text
Per-minute counts (3,000 events; 3% from offline devices; consumer down 300-360 s)

minute   true  proc-time  ev-time+5s  ev-time+60s  +corrections
     0    302        278         290          292       302 (+12)
     1    309        301         299          300       309 (+10)
     2    299        295         289          290       299 (+10)
     3    327        323         318          319       327 (+9)
     4    297        305         282          282       297 (+15)
     5    306          0         253          300       306 (+53)
     6    265        572         259          261       265 (+6)
     7    295        297         287          288       295 (+8)
     8    321        321         314          315       321 (+7)
     9    279        308         272          274       279 (+7)

Total absolute error   processing time: 692   event time, 5 s grace: 137 (137 dropped)   60 s grace: 79 (79 dropped)   with corrections: 0
Waiting longer reduces dropped stragglers but delays every result by the grace period.
```

## به چه چیزی نگاه کنید

- در windowهای processing time دقیقه‌ی ۵ خالی و دقیقه‌ی ۶ دوبرابر است؛ این اثر قطعی consumer است، نه رفتار کاربران (شکل ۱۲-۸).
- مهلت طولانی‌تر late eventها کمتری دور می‌ریزد، اما همه‌ی نتیجه‌ها را دیرتر می‌کند.
- انتشار اصلاحیه به شمارش‌های واقعی می‌رسد، به این قیمت که نتیجه‌ها بعد از اولین انتشار عوض می‌شوند.

## تمرین: شمارش event time و late event

تابع `count_events` را در `exercise.py` بنویسید: هر رویداد را در window یک‌دقیقه‌ای خودش بشمارید و رویدادی را که بعد از بسته شدن window می‌رسد در شمارنده‌ی جدا ثبت کنید (صص. ۵۱۸–۵۲۳). اصطلاح watermark را کتاب برای این کار به کار نمی‌برد؛ این‌جا همان ساعت consumer منهای مهلت است. فایل `windows.py` همین کار را انجام می‌دهد، پس تا حل نکرده‌اید بازش نکنید.

```sh
python3 check.py
```

پیش از نوشتن تابع، خروجی این است:

```text
exercise.py is not written yet: write count_events(), then run python3 check.py again.
```

برای برگشتن به نقطه‌ی شروع:

```sh
git checkout exercise.py
```

<details><summary>راهنمای ۱: کدام ساعت؟</summary>

هر رویداد دو زمان دارد. یکی می‌گوید در کدام window است و دیگری می‌گوید آن window هنوز باز است یا نه.

</details>

<details><summary>راهنمای ۲: مرزها</summary>

ابتدای هر window را با گرد کردن `event_time` به پایین به دست بیاورید. رویداد ثانیه‌ی ۶۰ مال دقیقه‌ی دوم است.

</details>

<details><summary>راهنمای ۳: لحظه‌ی بسته شدن</summary>

پایان window برابر ابتدایش به‌علاوه‌ی `WINDOW` است. مقدار `arrival - grace` را با آن مقایسه کنید و مراقب حالت تساوی باشید.

</details>

برای اجرای همین سنجش‌ها روی سیاست drop در `windows.py`:

```sh
python3 check.py --solution
```

## پیوندها

- یادداشت فصل: [فصل ۱۲: پردازش stream](../../chapters/12-stream-processing.md)، بخش «استدلال درباره‌ی زمان»، صص. ۵۱۸–۵۲۳
- در مرورگر امتحان کنید: [مفهوم event time و late event](../../widgets/12-stream-time.html)
