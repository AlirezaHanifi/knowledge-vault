---
company: Chime Financial, Inc.
name: Chime
lang: fa
currency: USD
pages_from: 2026-q3
ir_url: https://investors.chime.com/
verified: 2026-11-29
lede: "نئوبانک آمریکایی برای درآمدهای متوسط: حساب جاری، کارت و اعتبار خیلی کوتاه‌مدت، با درآمدی که بیشتر از interchange می‌آید. منبع: ارائه‌ی نتایج Q3'26، چهل اسلاید."
description: "همه‌ی متریک‌های ارائه‌ی Q3'26 شرکت Chime، از سود تا عضو فعال، با تعریف، نمودار و رابطه‌شان با هم."
---

# Chime

این صفحه همه‌ی عددها و ادعاهای ارائه‌ی Q3'26 شرکت Chime را از بالا به پایین باز می‌کند. اول درخت متریک‌ها می‌آید: سود در ریشه، و زیر آن عضو فعال، درآمد هر عضو، حاشیه و هزینه. بعد هر شاخه یک بخش دارد با تعریف خود Chime، عدد و روند، رابطه با بقیه‌ی درخت، تصمیمی که عدد را جابه‌جا کرده، و برداشت vault از سلامت و دام تعریف.

## درخت متریک‌ها

درخت از سود خالص GAAP شروع می‌شود. زیر آن Adjusted EBITDA است و تعدیل‌هایی که Chime از آن کم می‌کند تا به سود خالص برسد. شاخه‌ی اصلی از transaction profit به سود ناخالص و درآمد می‌رسد و درآمد را دو بار می‌شکند: یک بار به عضو فعال × ARPAM و یک بار به payments و platform. شاخه‌های کناری محصول‌های نقدینگی، اقتصاد واحد، راهنما و خرید Stride را نشان می‌دهند. رابطه‌ها تعریف خود Chime است. علامت کنار هر گره می‌گوید آن گره چطور در پدرش می‌نشیند؛ هر گره به بخشی پیوند دارد که توضیحش می‌دهد.

```tree
net_income #سود-خالص-gaap
  > pbt_margin_est
  "Adjusted EBITDA و تعدیل‌هایی که از آن کم می‌شود"
    + adj_ebitda #سود-عملیاتی
      ~ tp_less_opex
        + transaction_profit #سود-پس-از-زیان
          + gross_profit #سود-ناخالص
            + revenue #درآمد-کل
              "میانگین عضو فعال × ARPAM ÷ ۴" #درآمد-هر-عضو
                × actives #عضو-فعال
                  > actives_growth
                  > net_adds_ltm
                  > net_adds_q3
                  ~ actives_cagr_check
                  ~ switch_share #جایگاه-در-بازار
                    ~ switch_share_next
                  ~ tam
                × arpam #درآمد-هر-عضو
                  > arpam_growth
                  > arpam_4y
                  ~ tenured_arpam #چند-محصول
                  ~ six_products_share
                    ~ six_products_arpam
                  ~ prime_arpam_x #عضو-اصلی
                  ~ txn_per_member #جایگاه-در-بازار
                    ~ txn_next_fintech
              + payments_rev #درآمد-payments
                "حجم خرید × نرخ مؤثر"
                  × pv
                    > pv_growth
                    ~ credit_mix
                  × take_rate
                ~ pv_oit
                  + pv
                  + oit
                  > pv_oit_growth
                > payments_growth
              + platform_rev #درآمد-platform
                > platform_share
                > platform_growth
                ~ mypay_rev #محصولهای-نقدینگی
                  > mypay_rev_share
                ~ il_revenue
              > revenue_growth #درآمد-کل
            > gross_margin
            > gross_profit_growth
          − txn_losses #زیان-تراکنش
            > loss_rate
            ~ mypay_tp #محصولهای-نقدینگی
              > mypay_margin
              > mypay_loss_check
              > mypay_loss_share
          > txn_margin #سود-پس-از-زیان
          > tp_growth
          ~ tp_growth_drivers
            ~ tp_q3_25
        − opex #هزینهی-عملیاتی
          + opex_sm
          + opex_mso
          + opex_td
          + opex_ga
          > opex_ratio
          > opex_growth
          ~ cts #هزینهی-خدمت
            > cts_change
            > arpam_less_cts
            > cts_vs_large
              ~ cts_large_banks
            > cts_vs_regional
              ~ cts_regional_banks
      > adj_ebitda_margin #سود-عملیاتی
      > adj_ebitda_growth
      > incremental_margin
    − da #سود-خالص-gaap
    − other_income
    − income_tax
    − sbc
      ~ sbc_total
        + sbc
        + charitable
        > sbc_pct
    − charitable
    − restructuring
  > net_margin
  > incremental_net_margin
  ~ diluted_shares
    + basic_shares
    + dilutive_shares
"محصول‌های نقدینگی: SpotMe، MyPay و Instant Loans" #محصولهای-نقدینگی
  = orig_annualized
    + spotme_orig
      ~ spotme_loss
    + mypay_orig
      ~ mypay_loss
      ~ mypay_limit
    + il_orig
      ~ il_loss
      ~ il_users
"اقتصاد واحد: LTV به CAC" #نسبت-ltv
  = ltv_cac
    + ltv #ارزش-طول-عمر
      × arpam
      × txn_margin
      ÷ ltv_churn
    ÷ cac_adj #هزینهی-جذب
      + cac
      ~ y1_churn
    ~ ltv_cac_ipo
    ~ payback_steady
"سال‌های کامل و راهنما" #راهنمای-q4
  ~ fy25_revenue
    ~ fy24_revenue
  ~ fy25_adj_ebitda
    ~ fy24_adj_ebitda
    ~ fy25_incremental
  ~ fy25_net_income
  = fy_guide_low
    + rev_q1_26
    + rev_q2_26
    + revenue
    + q4_guide_low
      ~ q4_guide_high
      > q4_growth_low
        ~ rev_q4_25
      ~ q4_adj_guide_low
        > q4_adj_margin_low
    > fy_growth
    ~ fy_guide_high
    ~ fy_guide_prior_low
  ~ fy_adj_guide_low
    > fy_adj_margin
    > fy_incremental
    ~ fy_adj_guide_prior_low
"خرید Stride Bank" #خرید-stride
  ~ stride_price
    > stride_tbv
      ~ stride_tbv_x
    > stride_payback
      ~ stride_synergies
  ~ pro_forma_assets
    ~ asset_ceiling
```

## مشتری‌ها

### عضو فعال: Active Members

**تعریف:** عضوی که در آخرین ماه تقویمی دوره دست‌کم یک جابه‌جایی پول را خودش شروع کرده باشد: خرید با کارت، شارژ حساب، برداشت از ATM، ارسال یا دریافت با Pay Anyone، یا گرفتن یا بازپرداخت MyPay و Instant Loan (p. 38).

**دام:** تعریف «فعال» فقط به ماه آخر فصل نگاه می‌کند و یک تراکنش کافی است. عضوی که فقط یک بار پول شارژ کرده با عضوی که حقوقش را در Chime می‌گیرد هم‌وزن است. برای عمق، عدد «primary» مهم‌تر است که گزارش فقط می‌گوید «اکثریت» (p. 4). برای منطق انتخاب تعریف فعال، [تحلیل engagement در Lean Analytics](../../../books/lean-analytics/chapters/09-model-two-software-as-a-service-saas.md#سنجش-engagement-پیش-از-churn) را ببینید.

### عضو اصلی و Chime Prime

**تعریف:** رابطه‌ی «اصلی» یعنی عضو در ماه گذشته دست‌کم یک واریز مستقیم ۲۰۰ دلاری یا بیشتر داشته، یا ۱۵ خرید یا بیشتر با کارت Chime انجام داده (p. 4). گزارش می‌گوید اکثریت عضوهای فعال در این گروه‌اند، ولی درصد نمی‌دهد.

**دام:** هزینه‌ی پاداش در کدام خط است؟ گزارش جزء «Additional Rewards Cost» را در waterfall نشان می‌دهد ولی عددش را نمی‌دهد. اگر پاداش به‌جای هزینه از درآمد کم شود، ARPAM خالص است و رشدش محافظه‌کارانه‌تر خوانده می‌شود.

### جایگاه در بازار

**دام:** هر دو عدد از منبع خود شرکت است. نظرسنجی را Chime طراحی کرده و تراکنش رقیب‌ها با روش‌های مختلف تخمین زده شده، مثلاً ضرب عدد هفتگی Cash App در ۴. این‌ها جهت را نشان می‌دهند، نه اندازه‌ی دقیق.

## درآمد

### درآمد کل و دو جزء آن

**تعریف:** درآمد payments کارمزد interchange خریدهای عضو با کارت دبیت و اعتباری Chime است. درآمد platform از بقیه‌ی محصول‌ها می‌آید: ATM، MyPay، پس‌انداز با سود بالا، همکاری با شرکت‌های دیگر، SpotMe، واریز نقدی و OIT (p. 12).

**دام:** «Annual Revenue Run Rate» در تعریف‌های Chime درآمد فصل × ۴ است (p. 38). با فصلی بودن Q1، run rate هر Q1 بیش از واقع نشان می‌دهد.

### درآمد هر عضو: ARPAM

**تعریف:** درآمد فصل × ۴، تقسیم بر میانگین تعداد عضو فعال در پایان فصل قبل و پایان فصل جاری (p. 38).

**دام:** مخرج، عضو فعال است نه همه‌ی حساب‌ها. درآمدی که از عضو غیرفعال می‌آید، مثل پس‌انداز بدون تراکنش، در صورت کسر هست ولی صاحبش در مخرج نیست.

### درآمد payments و حجم خرید

**تعریف:** Purchase Volume ارزش خریدهای عضوها با کارت‌های Chime است، پس از برگشتی‌ها. واریز، برداشت ATM، SpotMe و MyPay، Instant Loans، Pay Anyone، OIT و ACH در آن نیستند. OIT انتقال فوری پول به حساب بیرونی از روی ریل Visa است. credit mix سهم خرید با کارت اعتباری، یعنی Chime Card یا Credit Builder، از کل Purchase Volume است (pp. 15, 38).

**دام:** درآمد OIT در درآمد payments نیست. تعریف payments فقط interchange خرید است و OIT در فهرست platform آمده (p. 12). با این حال اسلاید ۱۵ عدد «درآمد payments و OIT» را کنار هم رشد می‌دهد.

### درآمد platform

**تعریف:** همه‌ی درآمد غیر از interchange: ATM، MyPay، پس‌انداز با سود بالا، شراکت‌ها، SpotMe، واریز نقدی و OIT (p. 12).

**دام:** درآمد بهره‌ی پس‌انداز عضو در این خط نیست. Chime بانک نیست و تا بستن خرید Stride، سپرده‌ها نزد بانک‌های شریک است (p. 28). بهره‌ی نقد خود شرکت هم در «سایر درآمد» است و از Adjusted EBITDA بیرون گذاشته می‌شود (p. 31).

### محصول‌های نقدینگی: SpotMe، MyPay و Instant Loans

**دام:** «نرخ زیان» و «حاشیه» دو مخرج متفاوت دارند. ۱٫۱٪ زیان روی originations، ۴۱٪ درآمد MyPay است. این عدد کوچک را با کیفیت بالای سبد اشتباه نگیرید.

## از درآمد تا سود

### سود ناخالص و هزینه‌ی درآمد

**تعریف:** سود ناخالص = درآمد منهای هزینه‌ی درآمد (p. 38). گزارش اجزای هزینه‌ی درآمد را جدا نمی‌کند.

### زیان تراکنش و ریسک

**تعریف:** زیان محصول‌های نقدینگی و زیان‌های تراکنشی مثل تقلب، که Chime آن را بین سود ناخالص و transaction profit کم می‌کند (p. 30). در هزینه‌ی عملیاتی non-GAAP نیست (p. 24).

**دام:** زیان محصول‌های اعتباری Chime به شکل «تراکنش» گزارش می‌شود، نه «provision» مثل بانک‌ها. با مدت چند روزه، تفاوت زمانی کم است، ولی مقایسه با cost of risk یک بانک باید با این تفاوت انجام شود.

### سود پس از زیان: transaction profit

**تعریف:** transaction profit = سود ناخالص منهای زیان تراکنش و ریسک؛ transaction margin = transaction profit ÷ درآمد. این متریک non-GAAP است (p. 38).

**دام:** transaction profit هزینه‌ی جذب و هزینه‌ی خدمت، مثل پشتیبانی، را کم نمی‌کند. «۷۴٪» حاشیه‌ی سهم مشارکت نیست.

### هزینه‌ی عملیاتی non-GAAP

**تعریف:** هزینه‌ی عملیاتی بدون SBC، بدون هزینه‌هایی که شرکت «غیرهسته‌ای» می‌داند (مثل تعدیل نیرو، impairment و برخی هزینه‌های حقوقی)، بدون زیان تراکنش و بدون استهلاک (p. 24). چهار بخش دارد: S&M یعنی بازاریابی و جذب؛ MS&O یعنی پشتیبانی عضو و عملیات؛ T&D یعنی فناوری؛ و G&A یعنی اداری.

**دام:** در Q2'25 هزینه‌ی GAAP به‌خاطر SBC زمان IPO چند برابر شد، مثلاً T&D ۶۲۲ میلیون دلار در برابر ۸۲ میلیون non-GAAP (p. 33). روند را فقط روی non-GAAP بخوانید و فاصله‌ی دو عدد را جداگانه در SBC ببینید.

### هزینه‌ی خدمت به هر عضو: cost-to-serve

**تعریف:** هزینه‌ی درآمد و هزینه‌ی عملیاتی، بدون زیان محصول‌های نقدینگی، بدون هزینه‌ی جذب، بدون استهلاک و بدون SBC، تقسیم بر میانگین عضو فعال ابتدا و انتهای فصل (p. 7). عدد بانک‌ها از گزارشی است که Chime سفارش داده و هزینه‌ی بازاریابی را بیرون گذاشته.

**دام:** دوره‌ها یکی نیستند: بانک‌ها ۲۰۲۳ و Chime ۲۰۲۶. سبد محصول هم یکی نیست، چون بانک‌ها وام مسکن و شعبه دارند.

### سود عملیاتی: Adjusted EBITDA

**تعریف:** سود خالص، به‌اضافه‌ی استهلاک، مالیات، SBC با مالیات حقوق مرتبط، و هزینه‌هایی مثل تعدیل نیرو، impairment، کمک خیریه با سهم و برخی هزینه‌های حقوقی؛ منهای «سایر درآمد» که بیشترش بهره‌ی نقد و اوراق خود شرکت است (pp. 31, 38). incremental margin، تغییر Adjusted EBITDA ÷ تغییر درآمد نسبت به همان دوره‌ی سال قبل است (p. 38).

**دام:** بهره‌ی نقد شرکت از این عدد بیرون است ولی در سود خالص هست. حدود ۱۰ میلیون دلار در فصل (p. 31).

### سود خالص GAAP و تعدیل‌ها

**دام:** «سود خالص GAAP» در Q3'26 با ۱۷٫۱ میلیون دلار هزینه‌ی تعدیل نیرو پایین آمده. بدون آن، سود حدود ۶۱ میلیون دلار می‌شد (برآورد vault، بدون اثر مالیات).

## اقتصاد واحد

### ارزش طول عمر: LTV

**تعریف:** LTV = ARPAM × transaction margin ÷ میانگین نرخ ریزش cohort از سال دوم به بعد (p. 38).

**دام:** LTV بدون تنزیل است و ARPAM امروز را برای همه‌ی عمر ثابت فرض می‌کند. با ۱۰٪ ریزش، عمر میانگین ۱۰ سال است. یک دلار سال دهم، امروز یک دلار نیست. از طرف دیگر ARPAM cohortها با سن بالا می‌رود (p. 19)، که LTV را کم‌برآورد می‌کند. دو خطا در دو جهت‌اند. برای دیدن نقش churn در عمر مشتری، [محاسبه‌ی churn در Lean Analytics](../../../books/lean-analytics/chapters/09-model-two-software-as-a-service-saas.md#بررسی-churn-و-محاسبهی-درست-آن) و [هشدار Levchuk درباره‌ی سقف درآمد](../../../articles/paul-levchuk-medium-posts/chapters/57-when-ltv-can-lie-to-you-asymptote-of-death.md) را بخوانید.

### هزینه‌ی جذب: CAC

**تعریف:** هزینه‌ی تبلیغات، برند، جایزه‌ی معرفی و دیگر مشوق‌های بازاریابی برای جذب، تقسیم بر عضو فعال تازه‌ی همان دوره (p. 38).

**دام:** CAC فقط هزینه‌ی بازاریابی مستقیم است. S&M کل ۱۶۱٫۵ میلیون دلار در Q3'26 بوده (p. 34). با حدود ۰٫۵ میلیون عضو خالص تازه در فصل، روشن است که همه‌ی S&M در CAC نیست. ولی عضو ناخالص تازه را گزارش نمی‌دهد و نمی‌شود دقیق حساب کرد.

### نسبت LTV به CAC

**دام:** نسبت با تعریف خود شرکت ساخته شده و هر شرکت LTV را جور دیگری می‌سازد. با Revolut قابل مقایسه نیست، چون Revolut این عدد را منتشر نمی‌کند. برای منطق خود این metric، [مقایسه‌ی دوره‌ی بازگشت CAC با LTV به CAC](../../../articles/paul-levchuk-medium-posts/chapters/44-cac-payback-period-vs-ltv-cac.md) و [نسبت CAC به CLV در Lean Analytics](../../../books/lean-analytics/chapters/21-am-i-good-enough.md#بررسی-churn-و-اقتصاد-جذب) را ببینید.

### نرخ retention سود در cohortها

**تعریف:** net dollar transaction profit retention = transaction profit دوره‌ی جاری از عضوهایی که دست‌کم یک سال پیش فعال شده‌اند، تقسیم بر transaction profit همان عضوها در دوره‌ی قبل، با احتساب کسانی که رفته‌اند. هر دوره ۳۶۵ روز گذشته است (p. 14).

برای این‌که چرا میانگین گرفتن از cohortهایی با سن‌های متفاوت گمراه می‌کند، [retention آمیخته](../../../articles/paul-levchuk-medium-posts/chapters/37-blended-retention-vs-cohort-retention.md#نرخ-retention-آمیخته-چیست) را ببینید.

## چشم‌انداز و Stride

### راهنمای Q4 و سال ۲۰۲۶

**دام:** درصد رشد Q4 روی Q4'25 حساب شده که خودش بالا بود. راهنمای رشد ۲۷٪ تا ۲۹٪، کندتر از ۳۲٪ Q3 است ولی به معنای کند شدن موتورها نیست.

### خرید Stride Bank

**دام:** بعد از بستن، سپرده‌ها روی ترازنامه‌ی خود گروه می‌آیند. درآمد بهره و هزینه‌ی سپرده می‌تواند خط‌های تازه‌ای در صورت سود باز کند و مقایسه‌ی ۲۰۲۷ با امروز را سخت کند.

## دام‌های تعریف

- **همه‌چیز non-GAAP:** transaction profit، Adjusted EBITDA و هزینه‌ی عملیاتی non-GAAP همه SBC را بیرون می‌گذارند. SBC هنوز ۱۱٪ درآمد است (p. 37).
- **سالانه‌سازی با ضرب در ۴:** ARPAM، run rate و originations سالانه‌شده همه × ۴ یک فصل‌اند. فصل Q1 را بالا نشان می‌دهد و Q2 را پایین (pp. 12, 38).
- **مخرج میانگین:** ARPAM و cost-to-serve بر میانگین ابتدا و انتهای فصل تقسیم می‌شوند، نه بر عدد پایان فصل (pp. 7, 38).
- **فعال یعنی یک تراکنش در ماه آخر فصل** (p. 38).
- **نرخ زیان روی originations، حاشیه روی درآمد:** ۱٫۱٪ زیان MyPay برابر ۴۱٪ درآمد آن است (p. 22).
- **منبع رقیب‌ها:** سهم بازار و تراکنش رقیب‌ها از نظرسنجی و تخمین خود شرکت است (pp. 5, 6).
- **بانک نبودن:** تا بستن Stride، سپرده‌ها و بهره‌شان در صورت سود Chime نیستند. نئوبانک‌های دارای مجوز درآمد بهره را در درآمد می‌آورند (p. 28).
