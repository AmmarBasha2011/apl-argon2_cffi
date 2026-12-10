# مكتبة argon2_cffi للغة APL

مكتبة argon2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `argon2`.

## التثبيت

```
عمار مكتبة تحميل argon2_cffi
```

أو من داخل مشروعك:

```apl
استورد argon2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `argon2`، فلازم تكون متسطبة:

```
pip install argon2-cffi
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 13، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ارجون_2_بروفيليس_جلب_افتراضي_باراميتيرس` | `argon2.profiles.get_default_parameters` | دالة |
| `ارجون_2_لو_ليفيل_خطأ_إلى_نص` | `argon2.low_level.error_to_str` | دالة |
| `ارجون_2_لو_ليفيل_فيريفي_سيكريت` | `argon2.low_level.verify_secret` | دالة |
| `ارجون_2_لو_ليفيل_كور` | `argon2.low_level.core` | دالة |
| `ارجون_2_لو_ليفيل_نوع` | `argon2.low_level.Type` | دالة |
| `ارجون_2_لو_ليفيل_هاش_سيكريت` | `argon2.low_level.hash_secret` | دالة |
| `ارجون_2_لو_ليفيل_هاش_سيكريت_راو` | `argon2.low_level.hash_secret_raw` | دالة |
| `ارجون_2_يكسيبتيونس_ارجون_2_خطأ` | `argon2.exceptions.Argon2Error` | دالة |
| `ارجون_2_يكسيبتيونس_فيريفي_ميسماتش_خطأ` | `argon2.exceptions.VerifyMismatchError` | دالة |
| `ارجون_2_يكسيبتيونس_فيريفيكاتيون_خطأ` | `argon2.exceptions.VerificationError` | دالة |
| `ارجون_2_يكسيبتيونس_هاشينج_خطأ` | `argon2.exceptions.HashingError` | دالة |
| `ارجون_2_يكسيبتيونس_ونسوبورتيد_باراميتيرس_خطأ` | `argon2.exceptions.UnsupportedParametersError` | دالة |
| `ارجون_2_يكسيبتيونس_ينفاليد_هاش_خطأ` | `argon2.exceptions.InvalidHashError` | دالة |
| `ارجون_2_افتراضي_HASH_طول` | `argon2.DEFAULT_HASH_LENGTH` | ثابت |
| `ارجون_2_افتراضي_TIME_COST` | `argon2.DEFAULT_TIME_COST` | ثابت |
| `ارجون_2_افتراضي_باراليليسم` | `argon2.DEFAULT_PARALLELISM` | ثابت |
| `ارجون_2_افتراضي_عشوائي_SALT_طول` | `argon2.DEFAULT_RANDOM_SALT_LENGTH` | ثابت |
| `ارجون_2_افتراضي_ميموري_COST` | `argon2.DEFAULT_MEMORY_COST` | ثابت |
| `ارجون_2_لو_ليفيل_ارجون2_فيرسيون` | `argon2.low_level.ARGON2_VERSION` | ثابت |
