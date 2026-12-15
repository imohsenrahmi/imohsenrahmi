# راهنمای راه‌اندازی پروفایل

این مخزن، مخزن ویژه پروفایل گیت‌هاب برای کاربر **`imohsenrahmi`** است. وقتی مخزن عمومی باشد و نام آن با نام کاربری یکسان باشد، گیت‌هاب فایل `README.md` را در صفحه پروفایل نمایش می‌دهد.

## ساختار فایل‌ها

```text
.
├── README.md                 # نسخه انگلیسی و پیش‌فرض
├── README.fa.md              # نسخه فارسی با چیدمان RTL
├── BRAND-GUIDE.md            # راهنمای هویت بصری
├── PROJECT-REVIEW.md         # گزارش بازبینی و محدوده اعتبارسنجی
├── SETUP.md                  # راهنمای انگلیسی
├── SETUP-FA.md               # همین راهنما
├── profile/
│   ├── hero-en-dark.svg
│   ├── hero-en-light.svg
│   ├── hero-fa-dark.svg
│   ├── hero-fa-light.svg
│   ├── mr-mark-dark.svg
│   ├── mr-mark-light.svg
│   └── mr-monogram-concept.png
├── scripts/
│   └── validate_profile.py
├── tests/
│   └── test_profile.py
└── .github/workflows/
    └── validate-profile.yml
```

## اعمال بازطراحی

۱. مخزن پروفایل را دریافت کنید:

```bash
git clone https://github.com/imohsenrahmi/imohsenrahmi.git
cd imohsenrahmi
```

۲. فایل‌های این آرشیو را با حفظ ساختار پوشه‌ها جایگزین محتوای مخزن کنید.

۳. هر دو فایل README را بررسی و اطلاعات حرفه‌ای تغییرکرده را به‌روزرسانی کنید.

۴. تغییرات را ثبت و ارسال کنید:

```bash
git add .
git commit -m "Redesign bilingual GitHub profile"
git push origin main
```

۵. پروفایل را در [گیت‌هاب](https://github.com/imohsenrahmi) باز کنید و نمایش نهایی را در هر دو تم روشن و تیره بررسی کنید.

## سازوکار زبان

README پروفایل در گیت‌هاب یک سند ایستای Markdown است و امکان اجرای JavaScript سفارشی در آن وجود ندارد. به همین دلیل، انتخاب زبان به‌صورت پیوند مستقیم و در دسترس میان دو فایل پیاده‌سازی شده است:

- `README.md` — نسخه انگلیسی با چیدمان چپ‌به‌راست و نمای پیش‌فرض پروفایل.
- `README.fa.md` — نسخه فارسی با چیدمان راست‌به‌چپ.

ساختار محتوایی هر دو نسخه یکسان است و تصویر سربرگ با توجه به تم گیت‌هاب تغییر می‌کند.

## اعتبارسنجی

با Python 3 و بدون نیاز به نصب کتابخانه خارجی اجرا کنید:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_profile.py
```

گردش‌کار `Validate profile README` در GitHub Actions همین بررسی‌ها را هنگام Push و Pull Request اجرا می‌کند. این گردش‌کار فقط به دسترسی خواندن مخزن نیاز دارد و به Secret یا مجوز نوشتن احتیاج ندارد.

## تصاویر و هویت بصری

تمام تصاویر سربرگ و نسخه‌های لوگو به‌صورت محلی در پوشه `profile/` قرار دارند. تگ‌های `<picture>` بر اساس تم گیت‌هاب، نسخه روشن یا تیره را انتخاب می‌کنند. برای نمایش پروفایل به سرویس خارجی Badge، آمار، آیکون یا انیمیشن مشارکت وابسته نیستیم.

برای تغییر هویت بصری، فایل‌های SVG را ویرایش کنید. هر SVG باید مستقل باشد و نباید شامل اسکریپت، stylesheet خارجی، تصویر remote یا فونت وب تعبیه‌شده باشد.
