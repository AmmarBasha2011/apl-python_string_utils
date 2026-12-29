Last updated: 2026-12-05

# مكتبة python_string_utils للغة APL

مكتبة string_utils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `string_utils`.

## التثبيت

```
عمار مكتبة تحميل python_string_utils
```

أو من داخل مشروعك:

```apl
استورد string_utils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `string_utils`، فلازم تكون متسطبة:

```
pip install python-string-utils
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 43، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نص_وتيلس_جينيراتيون_رومان_مدى` | `string_utils.generation.roman_range` | دالة |
| `نص_وتيلس_جينيراتيون_سيكور_عشوائي_هيكس` | `string_utils.generation.secure_random_hex` | دالة |
| `نص_وتيلس_جينيراتيون_عشوائي_نص` | `string_utils.generation.random_string` | دالة |
| `نص_وتيلس_جينيراتيون_ويد` | `string_utils.generation.uuid` | دالة |
| `نص_وتيلس_فاليداتيون_كلمات_عدد` | `string_utils.validation.words_count` | دالة |
| `نص_وتيلس_فاليداتيون_هل_باليندروم` | `string_utils.validation.is_palindrome` | دالة |
| `نص_وتيلس_فاليداتيون_هل_بانجرام` | `string_utils.validation.is_pangram` | دالة |
| `نص_وتيلس_فاليداتيون_هل_جسون` | `string_utils.validation.is_json` | دالة |
| `نص_وتيلس_فاليداتيون_هل_ديسيمال` | `string_utils.validation.is_decimal` | دالة |
| `نص_وتيلس_فاليداتيون_هل_رقم` | `string_utils.validation.is_number` | دالة |
| `نص_وتيلس_فاليداتيون_هل_سلوج` | `string_utils.validation.is_slug` | دالة |
| `نص_وتيلس_فاليداتيون_هل_سناك_كاس` | `string_utils.validation.is_snake_case` | دالة |
| `نص_وتيلس_فاليداتيون_هل_فول_نص` | `string_utils.validation.is_full_string` | دالة |
| `نص_وتيلس_فاليداتيون_هل_كاميل_كاس` | `string_utils.validation.is_camel_case` | دالة |
| `نص_وتيلس_فاليداتيون_هل_كريديت_كارد` | `string_utils.validation.is_credit_card` | دالة |
| `نص_وتيلس_فاليداتيون_هل_نص` | `string_utils.validation.is_string` | دالة |
| `نص_وتيلس_فاليداتيون_هل_ورل` | `string_utils.validation.is_url` | دالة |
| `نص_وتيلس_فاليداتيون_هل_ويد` | `string_utils.validation.is_uuid` | دالة |
| `نص_وتيلس_فاليداتيون_هل_يب` | `string_utils.validation.is_ip` | دالة |
| `نص_وتيلس_فاليداتيون_هل_يب_ف_4` | `string_utils.validation.is_ip_v4` | دالة |
| `نص_وتيلس_فاليداتيون_هل_يب_ف_6` | `string_utils.validation.is_ip_v6` | دالة |
| `نص_وتيلس_فاليداتيون_هل_يسبن` | `string_utils.validation.is_isbn` | دالة |
| `نص_وتيلس_فاليداتيون_هل_يسبن_10` | `string_utils.validation.is_isbn_10` | دالة |
| `نص_وتيلس_فاليداتيون_هل_يسبن_13` | `string_utils.validation.is_isbn_13` | دالة |
| `نص_وتيلس_فاليداتيون_هل_يسوجرام` | `string_utils.validation.is_isogram` | دالة |
| `نص_وتيلس_فاليداتيون_هل_يميل` | `string_utils.validation.is_email` | دالة |
| `نص_وتيلس_فاليداتيون_هل_ينتيجير` | `string_utils.validation.is_integer` | دالة |
| `نص_وتيلس_فاليداتيون_يحتوي_هتمل` | `string_utils.validation.contains_html` | دالة |
| `نص_وتيلس_مانيبولاتيون_اسيفي` | `string_utils.manipulation.asciify` | دالة |
| `نص_وتيلس_مانيبولاتيون_اعكس` | `string_utils.manipulation.reverse` | دالة |
| `نص_وتيلس_مانيبولاتيون_بريتيفي` | `string_utils.manipulation.prettify` | دالة |
| `نص_وتيلس_مانيبولاتيون_بولينيز` | `string_utils.manipulation.booleanize` | دالة |
| `نص_وتيلس_مانيبولاتيون_ديكومبريس` | `string_utils.manipulation.decompress` | دالة |
| `نص_وتيلس_مانيبولاتيون_رومان_ديكود` | `string_utils.manipulation.roman_decode` | دالة |
| `نص_وتيلس_مانيبولاتيون_رومان_ينكود` | `string_utils.manipulation.roman_encode` | دالة |
| `نص_وتيلس_مانيبولاتيون_ستريب_مارجين` | `string_utils.manipulation.strip_margin` | دالة |
| `نص_وتيلس_مانيبولاتيون_ستريب_هتمل` | `string_utils.manipulation.strip_html` | دالة |
| `نص_وتيلس_مانيبولاتيون_سلوجيفي` | `string_utils.manipulation.slugify` | دالة |
| `نص_وتيلس_مانيبولاتيون_سناك_كاس_إلى_كاميل` | `string_utils.manipulation.snake_case_to_camel` | دالة |
| `نص_وتيلس_مانيبولاتيون_شوفل` | `string_utils.manipulation.shuffle` | دالة |
| `نص_وتيلس_مانيبولاتيون_كاميل_كاس_إلى_سناك` | `string_utils.manipulation.camel_case_to_snake` | دالة |
| `نص_وتيلس_مانيبولاتيون_كومبريس` | `string_utils.manipulation.compress` | دالة |
| `نص_وتيلس_يرورس_ينفاليد_ينبوت_خطأ` | `string_utils.errors.InvalidInputError` | دالة |
| `نص_وتيلس_فاليداتيون_URLS_RAW_نص` | `string_utils.validation.URLS_RAW_STRING` | ثابت |
| `نص_وتيلس_فاليداتيون_يميلس_RAW_نص` | `string_utils.validation.EMAILS_RAW_STRING` | ثابت |
| `نص_وتيلس_مانيبولاتيون_URLS_RAW_نص` | `string_utils.manipulation.URLS_RAW_STRING` | ثابت |
| `نص_وتيلس_مانيبولاتيون_يميلس_RAW_نص` | `string_utils.manipulation.EMAILS_RAW_STRING` | ثابت |
