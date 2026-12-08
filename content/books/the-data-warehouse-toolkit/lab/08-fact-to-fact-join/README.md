# ترکیب دو fact: join هم‌زمان یا drill across

این آزمایش دو fact table با cardinality متفاوت، یعنی solicitation و response، را به یک customer dimension وصل می‌کند و نشان می‌دهد چرا یک SELECT many-to-one-to-many، با هر ترکیبی از inner و outer join، عدد غلط می‌دهد. سپس drill across، یعنی یک کوئری برای هر fact و full outer join دو پاسخ روی customer، همان مجموع‌های درست هر جدول را بازمی‌گرداند.

*تصویری از The Data Warehouse Toolkit، بخش‌های «Avoiding Fact-to-Fact Table Joins»، صص. ۲۵۹–۲۶۰، و «Drilling Across Fact Tables»، صص. ۱۳۰–۱۳۱. چهار مشتری و مبلغ‌ها داده‌ی آزمایشی vault‌اند و پیاده‌سازی مال خود vault است. خروجی ترمینال انگلیسی می‌ماند.*

## اجرا

```sh
python3 script.py
```

## خروجی مورد انتظار

```text
Each fact table on its own (the truth)
  solicitations: 6 rows, cost 12; responses: 4 rows, amount 120

1. One SELECT, inner joins through the customer  [wrong]
  customer  mailings   cost  replies  amount
  Ana              6     12        6     180
  Cara             1      2        1      20
  total            7     14        7     200

2. One SELECT, left outer joins from the customer  [wrong]
  customer  mailings   cost  replies  amount
  Ana              6     12        6     180
  Ben              2      4        0       0
  Cara             1      2        1      20
  Dev              0      0        1      40
  total            9     18        8     240

3. Same outer joins with COUNT(DISTINCT) and SUM(DISTINCT)  [counts right, sums wrong]
  customer  mailings   cost  replies  amount
  Ana              3      2        2      30
  Ben              2      2        0       0
  Cara             1      2        1      20
  Dev              0      0        1      40
  total            6      6        4      90

4. Drill across: two queries, then a full outer join on customer name  [right]
  customer  mailings   cost  replies  amount
  Ana              3      6        2      60
  Ben              2      4        0       0
  Cara             1      2        1      20
  Dev              0      0        1      40
  total            6     12        4     120

Totals: mailings, cost, replies, amount
  truth              6    12   4   120
  1 inner joins      7    14   7   200
  2 outer joins      9    18   8   240
  3 DISTINCT         6     6   4    90
  4 drill across     6    12   4   120

Interpretation
  Ana has 3 mailings x 2 replies = 6 joined rows, so every fact of hers counts 2 or 3 times.
  Inner joins also drop Ben (no reply) and Dev (no mailing).
  DISTINCT rescues the counts but collapses equal amounts: Ana's two $30 replies
  become one, and every customer's $2 mailings sum to $2.
  The customers and amounts are the vault's toy data, not figures from the book.
```

## به چه چیزی نگاه کنید

- برای Ana سه solicitation و دو response هست، پس join هم‌زمان ۳ × ۲ = ۶ ردیف می‌سازد: هر solicitation دو بار و هر response سه بار شمرده می‌شود. این همان خطای many-to-one-to-many کتاب است، در حالی که موتور پایگاه داده درست کار می‌کند (p. 259).
- با inner join، علاوه بر تکرار، Ben که response ندارد و Dev که بدون solicitation پاسخ داده حذف می‌شوند. با outer join هر دو برمی‌گردند ولی تکرار Ana می‌ماند؛ کتاب می‌گوید هیچ ترکیبی از inner و outer و left و right join این را درست نمی‌کند (p. 259).
- ترفند `DISTINCT` شمارش‌ها را نجات می‌دهد اما مبلغ‌های برابر را یکی می‌کند: دو پاسخ ۳۰ دلاری Ana یکی می‌شوند و مجموع amount به ۹۰ می‌رسد.
- در drill across هر فرایند جدا روی برچسب conformed مشتری aggregate می‌شود و دو پاسخ کوچک با full outer join کنار هم می‌نشینند؛ این join می‌تواند در جدول موقت، سرور برنامه یا گزارش انجام شود (pp. 131، 259–260).

## پیوندها

- [فصل ۸: مدیریت ارتباط با مشتری](../../chapters/08-customer-relationship-management.md)
- [فصل ۴: موجودی](../../chapters/04-inventory.md)
