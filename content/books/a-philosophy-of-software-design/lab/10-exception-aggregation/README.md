# آزمایش exception aggregation در یک dispatcher

یک Web server کوچک سه URL دارد و پنج فراخوانی `getParameter`. نسخه‌ی الف مثل شکل ۱۰.۱ کتاب دور هر فراخوانی یک `try/except` می‌گذارد؛ نسخه‌ی ب مثل شکل ۱۰.۲ می‌گذارد `NoSuchParameter` تا dispatcher بالا برود و فقط آنجا گرفته شود. اسکریپت شمار `try` را با ماژول `ast` از خود کد می‌شمارد و چند درخواست را از هر دو نسخه می‌گذراند. بخش دوم متد `substring` را در دو تعریف می‌سنجد: یکی که اندیس بیرون بازه را خطا می‌داند و یکی که بازه را کلیپ می‌کند.

*این آزمایش بخش ۱۰.۷، exception aggregation (صص. ۸۴–۸۷)، و بخش ۱۰.۵، متد `substring` (صص. ۸۲–۸۳)، را نشان می‌دهد. دو URL و handlerها و درخواست‌ها مال خود vault است و کتاب فقط ساختار شکل‌ها را می‌دهد. خود کتاب `substring` را در Java می‌گوید و این اسکریپت معادل Python آن را می‌سنجد.*

خروجی انگلیسی می‌ماند، چون بیشتر ترمینال‌ها متن راست‌به‌چپ را بد نشان می‌دهند.

## اجرا

با Python نسخه‌ی ۳٫۹ به بالا، فقط کتابخانه‌ی استاندارد، و قطعی:

```sh
python3 exception_aggregation.py
```

## خروجی مورد انتظار

```text
== URL dispatcher: 3 handlers, 5 getParameter calls ==
version A (Figure 10.1): try/except sites = 5 (in handlers)
version B (Figure 10.2): try/except sites = 0 in handlers + 1 in dispatcher

request                          version A                                    version B
/photo message,photo_id          200 photo 7: hi                              200 photo 7: hi
/photo photo_id                  400 parameter 'message' not present in URL   400 parameter 'message' not present in URL
/user                            400 parameter 'user_id' not present in URL   400 parameter 'user_id' not present in URL
/login login                     400 parameter 'password' not present in URL  400 parameter 'password' not present in URL
identical behaviour: True

== substring: throws vs clips ==
begin,end  throws                                 clips    caller-side workaround
  1,3     'el'                                   'el'     'el'
 -2,3     IndexError: begin -2, end 3, length 5  'hel'    'hel'
  2,99    IndexError: begin 2, end 99, length 5  'llo'    'llo'
  4,1     IndexError: begin 4, end 1, length 5   ''       ''
 -5,-1    IndexError: begin -5, end -1, length 5 ''       ''
every caller of the throwing version needs the workaround; the clipping version needs none
```

## به چه چیزی نگاه کنید

- نسخه‌ی الف پنج جای اداره‌ی خطا دارد و نسخه‌ی ب یک جا، در dispatcher. شمار handlerها با شمار فراخوانی‌های `getParameter` بالا می‌رود، ولی در نسخه‌ی ب ثابت می‌ماند.
- رفتار هر دو نسخه برای هر چهار درخواست یکسان است: پاسخ خطا همان پیامی است که `get_parameter` هنگام پرتاب ساخته است.
- پیام در خود exception ساخته می‌شود، پس handler بالایی از خطای مشخص چیزی نمی‌داند؛ همین است که هر متد تازه‌ای با همان exception بی تغییر دیگری به dispatcher وصل می‌شود (صص. ۸۶–۸۷).
- در `substring` نسخه‌ی پرتاب‌کننده برای چهار ورودی از پنج ورودی خطا می‌دهد و نتیجه‌ی معنادار همه‌ی آن‌ها را caller باید با کد کمکی بسازد؛ نسخه‌ی کلیپ‌کننده همان نتیجه را بی هیچ کد اضافه می‌دهد و برای بازه‌ی وارونه رشته‌ی خالی برمی‌گرداند.
- کلیپ کردن فقط وقتی درست است که caller به اطلاعات «بازه بیرون بود» نیاز نداشته باشد؛ در غیر این صورت به زیاده‌روی بخش ۱۰.۹ می‌رسید (صص. ۸۹–۹۰).

## پیوندها

- یادداشت فصل: [فصل ۱۰: خطاها را با تعریف از میان بردارید](../../chapters/10-define-errors-out-of-existence.md) — بخش‌های ۱۰.۵ و ۱۰.۷، صص. ۸۲–۸۷
