# کلاس text ویژه و عام

کلاس text در یک editor را دو بار می‌نویسیم: یک بار با یک متد برای هر عمل UI، یک بار با دو متد پایه‌ی `insert` و `delete` روی position. هر دو طراحی همان چهار عملیات UI را اجرا می‌کنند، یعنی backspace و delete و حذف selection و cut. اسکریپت شمار متدهای کلاس text و خط‌های کد را می‌شمارد. بعد یک ویژگی تازه، یعنی حذف کلمه‌ی چپ cursor، اضافه می‌کند و می‌شمارد چند جا باید عوض شود.

*این آزمایش بخش‌های ۶.۲ تا ۶.۴ کتاب A Philosophy of Software Design، صص. ۴۱–۴۴، را نشان می‌دهد. نام متدها از کتاب است. کد Python، عملیات، شمارش خط‌ها و ویژگی تازه مال خود vault است، و position در آن ساده‌شده و فقط یک offset است.*

خروجی انگلیسی می‌ماند، چون بیشتر ترمینال‌ها متن راست‌به‌چپ را بد نشان می‌دهند.

## اجرا

با Python نسخه‌ی ۳٫۱۰ به بالا، فقط کتابخانه‌ی استاندارد، و قطعی (بی هیچ randomness):

```sh
python3 text_api.py
```

## خروجی مورد انتظار

```text
start text: 'hello big world'
after the script, both designs give: 'llbworld' (clipboard 'he')

                              special  general
text-class public methods           5        4
text-class lines of code           20        8
UI lines of code (4 ops)            8       14
total lines                        28       22
methods named after a UI key        4        0

new feature: delete the word left of the cursor (ctrl+backspace)
                              special  general
text-class methods added            1        0
places that change                  2        1
text-class lines added              5        0
UI lines added                      2        5
result on 'alpha beta gamma': 'alpha beta '
```

## به چه چیزی نگاه کنید

- هر دو طراحی دقیقاً یک نتیجه می‌دهند؛ اسکریپت با `assert` همین را بررسی می‌کند.
- کد UI با API عام بلندتر است (۱۴ خط در برابر ۸)، همان چیزی که کتاب می‌گوید: «کمی بلندتر» ولی واضح‌تر (p. 42). کل کد ولی کمتر است، چون کلاس text کوچک می‌شود.
- چهار متد کلاس text در طراحی ویژه اسم کلیدهای UI را دارند؛ در طراحی عام هیچ‌کدام. این همان نشت اطلاعات بخش ۶.۲ است.
- ویژگی تازه در طراحی ویژه به متد تازه در کلاس text هم می‌خورد، پس دو جا عوض می‌شود. در طراحی عام کلاس text دست‌نخورده می‌ماند و فقط UI عوض می‌شود (p. 43).
- خطوط شمرده‌شده فقط تقریبی‌اند: خط‌های غیرخالی و غیر‌comment همان توابع. برای نتیجه‌گیری درباره‌ی پروژه‌های واقعی کافی نیست؛ جهت را نشان می‌دهد.

## پیوندها

- یادداشت فصل: [فصل ۶: ماژول‌های general-purpose عمیق‌ترند](../../chapters/06-general-purpose-modules-are-deeper.md) — بخش‌های ۶.۲ تا ۶.۴، صص. ۴۱–۴۴
