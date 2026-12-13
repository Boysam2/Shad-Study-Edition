# گزارش اجرای آزمون‌ها

تاریخ بررسی: 2026-12-13

## ابزار ممیزی APK

اسکریپت `tools/apk_integrity.py` به‌صورت read-only روی ورودی ممیزی‌شده اجرا شد.

| بررسی | نتیجه |
|---|---|
| اندازه | 85,207,825 bytes |
| SHA-256 | `23d0863207aea562a0586e8e9975a1a392be86a18006204ce9d023891ca62641` |
| ZIP entries | 13,511 |
| local header معتبر | 10,123 |
| local header نامعتبر | 3,388 |
| Manifest موجود در central directory | بله |
| local header مربوط به Manifest | نامعتبر |
| DEX entries | 6 |
| نتیجهٔ ممیزی | FAIL (خروجی مورد انتظار برای ورودی خراب) |
| exit code | 2 |

مقادیر با گزارش ممیزی قبلی تطبیق داشتند. اسکریپت فایل APK را تغییر نمی‌دهد.

## تست‌های خود پروژه

- `python -m compileall -q tools tests` — PASS
- `python -m unittest discover -s tests -v` — 2 tests PASS
- GitHub Actions Quality Gate — SUCCESS، run ID: `49106529057`
- بررسی `git diff --check` در GitHub Actions — PASS

این تست‌ها صحت ابزار ممیزی و اسکلت CI را می‌سنجند؛ سلامت برنامهٔ شاد یا عملکرد APK اصلاح‌شده را اثبات نمی‌کنند.
