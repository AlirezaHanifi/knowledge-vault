# اثر cycle time بر viral loop

این آزمایش invitation rate و acceptance rate و viral coefficient مثال کتاب را حساب می‌کند و سپس مثال David Skok را با جمع هندسی بازتولید می‌نماید: با coefficient ثابتِ دو، نصف‌کردن cycle time جمع کاربران بیست‌روزه را از ۲۰٬۴۷۰ به ۲۰٬۹۷۱٬۵۱۰ می‌برد.

*تصویری از Lean Analytics، بخش metricهای viral، صص. ۲۳۰–۲۳۱. بازسازی ده کاربر اولیه و پیاده‌سازی مال خود vault است. خروجی ترمینال انگلیسی می‌ماند.*

## اجرا

```sh
python3 script.py
```

## خروجی مورد انتظار

```text
Book invitation example (p. 230)
  existing users: 2,000
  invitations sent: 5,000
  accepted invitations: 500
  invitation rate: 2.50
  acceptance rate: 10.00%
  viral coefficient: 0.25

David Skok cycle-time example (p. 231; initial 10 reconstructed by the vault)
  cycle=2 day(s): generations=10, total users=20,470
  cycle=1 day(s): generations=20, total users=20,971,510
  one-day/two-day total ratio: 1024.50x

Model limits
  Constant coefficient, no churn, no saturation, and no overlapping networks.
  The initial 10 users are the vault's reconstruction of the printed totals.
```

## به چه چیزی نگاه کنید

- پنج‌هزار دعوت از دوهزار کاربر invitation rate برابر ۲٫۵ می‌سازد؛ پانصد پذیرش acceptance rate برابر ۱۰٪ می‌دهد و حاصل‌ضرب ۰٫۲۵ است.
- با coefficient دو و cycle دو روزه، تا روز بیست ده نسل کامل می‌آید. جمع هندسی با ده کاربر اولیه دقیقاً ۲۰٬۴۷۰ می‌شود.
- با cycle یک‌روزه، بیست نسل در همان بازه می‌آید و جمع ۲۰٬۹۷۱٬۵۱۰ می‌شود؛ coefficient عوض نشده است.
- ده کاربر اولیه از بازسازی عددهای چاپی به دست آمده و خود کتاب آن را در خلاصه‌ی این مثال جدا ننوشته است.
- مدل churn و saturation و هم‌پوشانی شبکه را ندارد؛ عدد بزرگ خروجی، پیش‌بینی رشد پایدار واقعی نیست.

## پیوندها

- [فصل ۱۷: مرحله‌ی virality](../../chapters/17-stage-three-virality.md)
- [شبیه‌سازی viral loop](../../widgets/17-viral-loop.html)
