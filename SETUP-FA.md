# راه‌اندازی پروفایل MR در GitHub

## پیش‌نیاز
- Git روی ویندوز نصب باشد.
- مخزن **Public** با نام دقیق `imohsenrahmi` در حساب GitHub وجود داشته باشد.
- فایل ZIP را استخراج کنید؛ سپس محتویات آن را داخل پوشه‌ای که مخزن را در آن Clone کرده‌اید کپی کنید.

## ۱. دریافت مخزن
در PowerShell اجرا کنید:

```powershell
cd $HOME\Desktop
git clone https://github.com/imohsenrahmi/imohsenrahmi.git
```

اگر مخزن را قبلاً Clone کرده‌اید، فقط وارد پوشه همان مخزن شوید.

## ۲. کپی فایل‌ها
محتویات ZIP را مستقیماً داخل پوشه `imohsenrahmi` استخراج کنید و در صورت درخواست، فایل‌های هم‌نام را جایگزین کنید. ساختار نهایی باید چنین باشد:

```text
imohsenrahmi/
├── README.md
├── README.fa.md
├── SETUP-FA.md
├── profile/
│   └── .gitkeep
└── .github/
    └── workflows/
        ├── profile-visuals.yml
        └── snake.yml
```

## ۳. ارسال فایل‌ها
در PowerShell:

```powershell
cd "$HOME\Desktop\imohsenrahmi"
git add .
git commit -m "Add bilingual MR profile and live visuals"
git push origin main
```

اگر شاخه اصلی مخزن شما `master` است، دستور آخر را این‌طور اجرا کنید:

```powershell
git push origin master
```

## ۴. اجازه نوشتن به GitHub Actions
در مخزن GitHub به مسیر زیر بروید:

**Settings → Actions → General → Workflow permissions**

گزینه **Read and write permissions** را فعال و ذخیره کنید.

## ۵. اجرای خودکار تصویرها
1. وارد تب **Actions** مخزن شوید.
2. Workflow با نام **Refresh Profile Visuals** را باز و روی **Run workflow** کلیک کنید.
3. Workflow با نام **Generate Contribution Animation** را نیز باز و دستی اجرا کنید.
4. پس از اجرای موفق، فایل‌های SVG آمار در پوشه `profile/` ساخته می‌شوند و شاخه `output` شامل انیمیشن Snake خواهد شد.

پس از آن پروفایل در این نشانی نمایش داده می‌شود:

https://github.com/imohsenrahmi

## نکته‌ها
- انتخاب زبان در بالای README از طریق دو لینک به `README.md` و `README.fa.md` انجام می‌شود.
- آمار و انیمیشن لحظه‌ای نیستند؛ Workflowها طبق زمان‌بندی روزانه به‌روزرسانی می‌شوند و امکان اجرای دستی دارند.
- اگر مخزن `LanEst` یا هر یک از پروژه‌های Pin شده در حساب شما وجود نداشته یا خصوصی باشد، مرحله ساخت کارت همان پروژه ممکن است خطا بدهد. نام مخزن را در فایل `.github/workflows/profile-visuals.yml` با نام واقعی آن تطبیق دهید یا مرحله مربوط را حذف کنید.
- اگر نام شاخه اصلی مخزن `main` نیست، دستور Push را مطابق نام شاخه خود تغییر دهید.
