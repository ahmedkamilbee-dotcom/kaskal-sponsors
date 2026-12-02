# kaskal-sponsors

ملفات كاسكال العامة:
- `sponsors.json` + `sponsors.json.sig` — بطاقات "ممول". **كل تعديل لازم يتوقّع من جديد**:
  `python3 sign_feed.py kaskal_feed_signing_key.txt sponsors.json` وارفع الملفين سوا. بدون توقيع صحيح التطبيق يتجاهل التعديل.
- `feeds.json` (اختياري) + `feeds.json.sig` — نفس الشي.
- `privacy/` و `terms/` — سياسة الخصوصية وشروط الاستخدام (GitHub Pages).

⚠️ ملف المفتاح الخاص `kaskal_feed_signing_key.txt` لا ينرفع هنا أبداً.
