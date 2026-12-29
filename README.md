Last updated: 2026-12-10

# مكتبة email_validator للغة APL

مكتبة email_validator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `email_validator`.

## التثبيت

```
عمار مكتبة تحميل email_validator
```

أو من داخل مشروعك:

```apl
استورد email_validator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `email_validator`، فلازم تكون متسطبة:

```
pip install email-validator
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 23، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يميل_فاليداتور_أنواع_فاليداتيد_يميل` | `email_validator.types.ValidatedEmail` | دالة |
| `يميل_فاليداتور_أنواع_فاليداتيد_يميل_اس_قاموس` | `email_validator.types.ValidatedEmail.as_dict` | دالة |
| `يميل_فاليداتور_أنواع_فاليداتيد_يميل_اس_كونستروكتور` | `email_validator.types.ValidatedEmail.as_constructor` | دالة |
| `يميل_فاليداتور_ديليفيرابيليتي_ديليفيرابيليتي_معلومات` | `email_validator.deliverability.DeliverabilityInfo` | دالة |
| `يميل_فاليداتور_ديليفيرابيليتي_فاليدات_يميل_ديليفيرابيليتي` | `email_validator.deliverability.validate_email_deliverability` | دالة |
| `يميل_فاليداتور_ديليفيرابيليتي_كاتشينج_ريسولفير` | `email_validator.deliverability.caching_resolver` | دالة |
| `يميل_فاليداتور_سينتاكس_تشيك_دوت_اتوم` | `email_validator.syntax.check_dot_atom` | دالة |
| `يميل_فاليداتور_سينتاكس_تشيك_ونساف_تشارس` | `email_validator.syntax.check_unsafe_chars` | دالة |
| `يميل_فاليداتور_سينتاكس_جلب_طول_ريسون` | `email_validator.syntax.get_length_reason` | دالة |
| `يميل_فاليداتور_سينتاكس_دومين_اسم_فاليداتيون_نتيجة` | `email_validator.syntax.DomainNameValidationResult` | دالة |
| `يميل_فاليداتور_سينتاكس_دومين_ليتيرال_فاليداتيون_نتيجة` | `email_validator.syntax.DomainLiteralValidationResult` | دالة |
| `يميل_فاليداتور_سينتاكس_ساف_تشاراكتير_ديسبلي` | `email_validator.syntax.safe_character_display` | دالة |
| `يميل_فاليداتور_سينتاكس_فاليدات_يميل_دومين_اسم` | `email_validator.syntax.validate_email_domain_name` | دالة |
| `يميل_فاليداتور_سينتاكس_فاليدات_يميل_دومين_ليتيرال` | `email_validator.syntax.validate_email_domain_literal` | دالة |
| `يميل_فاليداتور_سينتاكس_فاليدات_يميل_طول` | `email_validator.syntax.validate_email_length` | دالة |
| `يميل_فاليداتور_سينتاكس_فاليدات_يميل_لوكال_جزء` | `email_validator.syntax.validate_email_local_part` | دالة |
| `يميل_فاليداتور_سينتاكس_قسّم_يميل` | `email_validator.syntax.split_email` | دالة |
| `يميل_فاليداتور_سينتاكس_لوكال_جزء_فاليداتيون_نتيجة` | `email_validator.syntax.LocalPartValidationResult` | دالة |
| `يميل_فاليداتور_سينتاكس_وتس_46_فاليد_حرف` | `email_validator.syntax.uts46_valid_char` | دالة |
| `يميل_فاليداتور_كاتشينج_ريسولفير` | `email_validator.caching_resolver` | دالة |
| `يميل_فاليداتور_يكسيبتيونس_يميل_سينتاكس_خطأ` | `email_validator.exceptions.EmailSyntaxError` | دالة |
| `يميل_فاليداتور_يكسيبتيونس_يميل_نوت_فاليد_خطأ` | `email_validator.exceptions.EmailNotValidError` | دالة |
| `يميل_فاليداتور_يكسيبتيونس_يميل_ونديليفيرابل_خطأ` | `email_validator.exceptions.EmailUndeliverableError` | دالة |
| `يميل_فاليداتور_ALLOW_EMPTY_LOCAL` | `email_validator.ALLOW_EMPTY_LOCAL` | ثابت |
| `يميل_فاليداتور_ALLOW_دومين_ليتيرال` | `email_validator.ALLOW_DOMAIN_LITERAL` | ثابت |
| `يميل_فاليداتور_ALLOW_ديسبلي_NAME` | `email_validator.ALLOW_DISPLAY_NAME` | ثابت |
| `يميل_فاليداتور_ALLOW_سمتبوتف8` | `email_validator.ALLOW_SMTPUTF8` | ثابت |
| `يميل_فاليداتور_ALLOW_كوتيد_LOCAL` | `email_validator.ALLOW_QUOTED_LOCAL` | ثابت |
| `يميل_فاليداتور_CHECK_ديليفيرابيليتي` | `email_validator.CHECK_DELIVERABILITY` | ثابت |
| `يميل_فاليداتور_TEST_ينفيرونمينت` | `email_validator.TEST_ENVIRONMENT` | ثابت |
| `يميل_فاليداتور_TYPE_تشيكينج` | `email_validator.TYPE_CHECKING` | ثابت |
| `يميل_فاليداتور_افتراضي_مهلة` | `email_validator.DEFAULT_TIMEOUT` | ثابت |
| `يميل_فاليداتور_جلوبالي_ديليفيرابل` | `email_validator.GLOBALLY_DELIVERABLE` | ثابت |
| `يميل_فاليداتور_رفك_كونستانتس_ATEXT` | `email_validator.rfc_constants.ATEXT` | ثابت |
| `يميل_فاليداتور_رفك_كونستانتس_ATEXT_INTL` | `email_validator.rfc_constants.ATEXT_INTL` | ثابت |
| `يميل_فاليداتور_رفك_كونستانتس_DNS_LABEL_طول_LIMIT` | `email_validator.rfc_constants.DNS_LABEL_LENGTH_LIMIT` | ثابت |
| `يميل_فاليداتور_رفك_كونستانتس_EMAIL_MAX_طول` | `email_validator.rfc_constants.EMAIL_MAX_LENGTH` | ثابت |
| `يميل_فاليداتور_رفك_كونستانتس_LOCAL_PART_MAX_طول` | `email_validator.rfc_constants.LOCAL_PART_MAX_LENGTH` | ثابت |
| `يميل_فاليداتور_رفك_كونستانتس_دومين_MAX_طول` | `email_validator.rfc_constants.DOMAIN_MAX_LENGTH` | ثابت |
| `يميل_فاليداتور_رفك_كونستانتس_هوستنام_LABEL` | `email_validator.rfc_constants.HOSTNAME_LABEL` | ثابت |
| `يميل_فاليداتور_سينتاكس_DNS_LABEL_طول_LIMIT` | `email_validator.syntax.DNS_LABEL_LENGTH_LIMIT` | ثابت |
| `يميل_فاليداتور_سينتاكس_EMAIL_MAX_طول` | `email_validator.syntax.EMAIL_MAX_LENGTH` | ثابت |
| `يميل_فاليداتور_سينتاكس_LOCAL_PART_MAX_طول` | `email_validator.syntax.LOCAL_PART_MAX_LENGTH` | ثابت |
| `يميل_فاليداتور_سينتاكس_دومين_MAX_طول` | `email_validator.syntax.DOMAIN_MAX_LENGTH` | ثابت |
| `يميل_فاليداتور_صارم` | `email_validator.STRICT` | ثابت |
