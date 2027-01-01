---
title: "مدل در آزمایش ۹۴٪ بود و در production ۸۱٪"
lang: fa
order: 6
symptoms: "offline accuracy high but production low؛ model worse in production from day one؛ classifier wrong category؛ دقت مدل در production پایین است؛ مدل در notebook خوب بود؛ دسته‌ی تراکنش اشتباه؛ فاصله‌ی offline و online"
description: "مدل دسته‌بندی متن پذیرنده در آزمایش ۹۴٪ دقت داشت و از روز اول در production ۸۱٪. فاصله از کجاست؟"
---

# مدل در آزمایش ۹۴٪ بود و در production ۸۱٪

این پرونده ساخته‌ی vault است و عددهایش ساختگی‌اند. ماجرا روی [پلتفرم مرجع](../reference-stack.md) می‌گذرد.

## ماجرا

مدلی متن پذیرنده‌ی هر تراکنش را می‌گیرد و دسته‌ی خرج را برمی‌گرداند. مدل در notebook آموزش دیده، در registry ثبت شده و از ۲ نوامبر API پیش‌بینی آن را سرو می‌کند. دقت روی test set ۹۴٪ بود. دقت production، که از روی دسته‌های تأییدشده‌ی بعدی حساب می‌شود، از همان روز اول حدود ۸۱٪ است.

امروز ۳۰ نوامبر است. کسی می‌گوید مدل را دوباره آموزش بدهیم. پیش از آن می‌خواهید بدانید فاصله از کجاست.

## شاهدها

هر کدام را که لازم دارید باز کنید. ترتیبشان مهم نیست و بعضی‌ها فقط یک علت را کنار می‌گذارند.

### notebook آموزش و گزارش ارزیابی

```python
df["text"] = df["merchant_text"].map(normalize_text).str.strip().str.lower()
train = df[df.created_at < "2026-09-01"]
test  = df[df.created_at >= "2026-09-01"]
pipe  = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)),
                      LogisticRegression())
pipe.fit(train.text, train.category)
mlflow.sklearn.log_model(pipe, "model")
```

```text
test subset                      rows   correct  accuracy
all                             10000      9400     0.940
merchant also seen in train      7100      6744     0.950
merchant not seen in train       2900      2656     0.916
```

### وضع registry و سرویس

```text
version  alias       trained     test_accuracy
6        previous    2026-07-14         0.884
7        production  2026-10-26         0.940
8        candidate   2026-11-24         0.943
```

```text
$ curl -s http://predict-api/health
{"model": "merchant-category", "version": 7, "loaded_at": "2026-11-02T09:14:03Z"}
```

### دقت هفتگی و ترکیب دسته‌ها

```text
week starting  labelled_rows  accuracy
2026-11-02             12410     0.811
2026-11-09             12980     0.808
2026-11-16             12655     0.812
2026-11-23             12800     0.809
```

```text
category      test_share  prod_share  test_accuracy
groceries           0.34        0.29          0.962
restaurants         0.22        0.26          0.941
health              0.12        0.11          0.933
transport           0.18        0.19          0.948
other               0.14        0.15          0.877
```

### پنج هزار ردیف production از دو مسیر

یک نمونه‌ی ۵٬۰۰۰ تایی با برچسب تأییدشده. مسیر اول همان کد notebook با `models:/merchant-category/7` است و مسیر دوم `POST /predict`.

```text
channel          rows  notebook_correct  api_correct
pos              2000              1876         1320
online_gateway   2200              2070         2046
transfer          800               744          684
total            5000              4690         4050
```

```text
                 api correct  api wrong
notebook correct        4000        690
notebook wrong            50        260
```

### بازبینی برچسب‌ها

دو تحلیلگر، جدا از هم و بدون دیدن پیش‌بینی مدل، به ۲۰۰ ردیف دوباره برچسب زده‌اند:

```text
reviewer  same_as_stored_label  of
A                          197  200
B                          196  200
```

### کد سرویس پیش‌بینی

```python
model = mlflow.sklearn.load_model("models:/merchant-category@production")

@app.post("/predict")
def predict(request: Transaction):
    text = request.merchant_text.strip().lower()
    return {"category": model.predict([text])[0]}
```

### نویسه‌های متن خام به تفکیک کانال

سهم ردیف‌هایی که دست‌کم یک بار آن نویسه را دارند، در `merchant_text` خام:

```text
                     U+064A  U+06CC  U+0643  U+06A9  U+06F0-06F9
train period  pos      0.46    0.38    0.31    0.22         0.18
train period  gateway  0.01    0.72    0.01    0.44         0.02
train period  transfer 0.17    0.61    0.12    0.33         0.09
production    pos      0.47    0.37    0.30    0.23         0.18
production    gateway  0.01    0.73    0.01    0.43         0.02
production    transfer 0.16    0.62    0.12    0.34         0.09
```

## علت کدام است؟

1. **کدام علت با همه‌ی شاهدها می‌خواند؟**
   - [ ] جدا کردن train و test نشت داشته و عدد آزمایش خوش‌بینانه است
   - [ ] سرویس پیش‌بینی هنوز نسخه‌ی قبلی مدل را در حافظه دارد
   - [x] متن ورودی در سرویس مثل متن زمان آموزش آماده نمی‌شود
   - [ ] متن پذیرنده‌ها بعد از آموزش مدل عوض شده است
   - [ ] سهم دسته‌ها در production با test set فرق زیادی دارد
   - [ ] برچسب‌هایی که بعداً جمع شده‌اند در بخش زیادی غلط‌اند

   *Answer:* روی همان ردیف‌ها و همان نسخه‌ی ۷، مسیر notebook ۹۳٫۸٪ می‌گیرد و API ۸۱٪، پس فرق در مسیر است. notebook پیش از مدل `normalize_text` را صدا می‌زند و سرویس فقط `strip` و `lower` دارد. بیشترین افت در کانال `pos` است، همان‌جا که حرف‌های عربی در متن خام فراوان است. مدل آن‌ها را در آموزش ندیده، چون notebook پیش از آموزش یکدستشان کرده بود. این همان training/serving skew است.

2. **کدام شاهد به‌تنهایی «عدد آزمایش از اول خوش‌بینانه بود» را رد می‌کند؟**
   - [ ] بازبینی برچسب‌ها
   - [x] پنج هزار ردیف production از دو مسیر
   - [ ] دقت هفتگی و ترکیب دسته‌ها
   - [ ] وضع registry و سرویس

   *Answer:* ردیف‌های production بعد از آموزش ساخته شده‌اند و مدل آن‌ها را ندیده است. مسیر notebook روی همین ردیف‌ها ۹۳٫۸٪ می‌گیرد، نزدیک همان ۹۴٪. اگر نشت عدد را بالا برده بود، روی داده‌ی تازه می‌افتاد.

3. **کدام تغییر جلوی تکرارش را می‌گیرد؟**
   - [ ] تابع `normalize_text` از notebook در کد سرویس هم کپی شود
   - [ ] مدل روی متن خام آموزش ببیند تا به آماده‌سازی نیازی نباشد
   - [ ] دقت production هر روز رصد شود و افت آن هشدار بدهد
   - [x] آماده‌سازی جزو مدل ثبت‌شده شود و برابری دو مسیر تست شود

   *Answer:* وقتی آماده‌سازی داخل pipeline ثبت‌شده باشد، هر مصرف‌کننده همان را اجرا می‌کند؛ تست پیش از promote هم چند ردیف خام سخت را از هر دو مسیر می‌گذراند و برابری جواب را می‌خواهد. دو کپی از تابع با اولین تغییر از هم دور می‌شوند. آموزش روی متن خام مدل را وادار می‌کند دو شکل هر حرف را جدا یاد بگیرد و تضمینی نمی‌دهد کسی بعداً آماده‌سازی دیگری اضافه نکند. رصد دقت فقط بعد از رسیدن برچسب‌ها خبر می‌دهد.

4. **مدل دیگری در هفته‌ی اول ۹۳٪ بوده و در سه ماه کم‌کم به ۸۱٪ رسیده، و هر دو مسیر روی ردیف‌های تازه یک عدد می‌دهند. چه علتی محتمل‌تر است و اول چه چیزی را می‌پرسید؟**

   *Answer:* فرق دو مسیر دیگر نمی‌خواند، چون از روز اول دیده می‌شد و هر دو مسیر هم برابرند. حالا drift محتمل‌تر است: پذیرنده‌های تازه، قالب تازه‌ی متن از یک درگاه یا تغییر تعریف دسته‌ها. اول دقت را روی پذیرنده‌هایی که در داده‌ی آموزش بوده‌اند و پذیرنده‌های تازه جدا کنید، و ببینید افت کم‌کم آمده یا در یک روز.

## حل پرونده

| علت | شاهدی که تکلیفش را روشن می‌کند |
|---|---|
| نشت بین train و test | دو مسیر: notebook روی ردیف‌های ندیده‌ی production هم ۹۳٫۸٪ است؛ هم‌پوشانی پذیرنده‌ها طبیعی است و روی پذیرنده‌ی تازه هم ۹۱٫۶٪ است |
| نسخه‌ی قبلی مدل | وضع سرویس: نسخه‌ی ۷ بار شده؛ نسخه‌ی ۸ هنوز نامزد است |
| آماده‌سازی متفاوت متن | دو کد در کنار دو مسیر: همان مدل و همان ردیف‌ها، جواب متفاوت |
| drift بعد از آموزش | دقت هفتگی و نویسه‌ها: از هفته‌ی اول پایین و ثابت است و متن خام دو دوره یکی است |
| سهم متفاوت دسته‌ها | ترکیب دسته‌ها: دقت هر دسته با سهم production وزن شود حدود ۹۳٫۸٪ می‌دهد |
| برچسب غلط | بازبینی: دست‌کم ۹۸٪ برچسب‌ها تأیید شده‌اند |

**چرا هیچ‌چیز قرمز نشد؟** سرویس برای هر متنی یک دسته برمی‌گرداند و خطایی نمی‌دهد. ارزیابی پیش از deploy هم از مسیر notebook گذشت، پس چیزی را سنجید که در production اجرا نمی‌شود.

**در ادامه‌ی راه:**

- تعریف training-serving skew و جای feature store در [فصل ۱ از MLPE](../../content/books/machine-learning-platform-engineering/chapters/01-getting-started-with-mlops-and-ml-engineering.md#۱۳۳-ابزارهای-این-کتاب-pp-1217).
- دانشی که در دو جا نوشته می‌شود در [APOSD ۵](../../content/books/a-philosophy-of-software-design/chapters/05-information-hiding-and-leakage.md#۵۲-نشت-اطلاعات).
- همین مشکل وقتی آن دانش تعریف یک عدد است، در [مسئله‌ی یک متریک با چند تعریف](../problems/one-metric-many-definitions.md).
