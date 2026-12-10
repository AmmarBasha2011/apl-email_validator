"""مولّد تلقائياً — مكتبة email_validator لـ APL.

مكتبة email_validator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية email_validator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EMAIL_VALIDATOR_FUNCS = {
    "يميل_فاليداتور_أنواع_فاليداتيد_يميل": "email_validator.types.ValidatedEmail",
    "يميل_فاليداتور_أنواع_فاليداتيد_يميل_اس_قاموس": "email_validator.types.ValidatedEmail.as_dict",
    "يميل_فاليداتور_أنواع_فاليداتيد_يميل_اس_كونستروكتور": "email_validator.types.ValidatedEmail.as_constructor",
    "يميل_فاليداتور_ديليفيرابيليتي_ديليفيرابيليتي_معلومات": "email_validator.deliverability.DeliverabilityInfo",
    "يميل_فاليداتور_ديليفيرابيليتي_فاليدات_يميل_ديليفيرابيليتي": "email_validator.deliverability.validate_email_deliverability",
    "يميل_فاليداتور_ديليفيرابيليتي_كاتشينج_ريسولفير": "email_validator.deliverability.caching_resolver",
    "يميل_فاليداتور_سينتاكس_تشيك_دوت_اتوم": "email_validator.syntax.check_dot_atom",
    "يميل_فاليداتور_سينتاكس_تشيك_ونساف_تشارس": "email_validator.syntax.check_unsafe_chars",
    "يميل_فاليداتور_سينتاكس_جلب_طول_ريسون": "email_validator.syntax.get_length_reason",
    "يميل_فاليداتور_سينتاكس_دومين_اسم_فاليداتيون_نتيجة": "email_validator.syntax.DomainNameValidationResult",
    "يميل_فاليداتور_سينتاكس_دومين_ليتيرال_فاليداتيون_نتيجة": "email_validator.syntax.DomainLiteralValidationResult",
    "يميل_فاليداتور_سينتاكس_ساف_تشاراكتير_ديسبلي": "email_validator.syntax.safe_character_display",
    "يميل_فاليداتور_سينتاكس_فاليدات_يميل_دومين_اسم": "email_validator.syntax.validate_email_domain_name",
    "يميل_فاليداتور_سينتاكس_فاليدات_يميل_دومين_ليتيرال": "email_validator.syntax.validate_email_domain_literal",
    "يميل_فاليداتور_سينتاكس_فاليدات_يميل_طول": "email_validator.syntax.validate_email_length",
    "يميل_فاليداتور_سينتاكس_فاليدات_يميل_لوكال_جزء": "email_validator.syntax.validate_email_local_part",
    "يميل_فاليداتور_سينتاكس_قسّم_يميل": "email_validator.syntax.split_email",
    "يميل_فاليداتور_سينتاكس_لوكال_جزء_فاليداتيون_نتيجة": "email_validator.syntax.LocalPartValidationResult",
    "يميل_فاليداتور_سينتاكس_وتس_46_فاليد_حرف": "email_validator.syntax.uts46_valid_char",
    "يميل_فاليداتور_كاتشينج_ريسولفير": "email_validator.caching_resolver",
    "يميل_فاليداتور_يكسيبتيونس_يميل_سينتاكس_خطأ": "email_validator.exceptions.EmailSyntaxError",
    "يميل_فاليداتور_يكسيبتيونس_يميل_نوت_فاليد_خطأ": "email_validator.exceptions.EmailNotValidError",
    "يميل_فاليداتور_يكسيبتيونس_يميل_ونديليفيرابل_خطأ": "email_validator.exceptions.EmailUndeliverableError",
}

EMAIL_VALIDATOR_CONSTS = {
    "يميل_فاليداتور_ALLOW_EMPTY_LOCAL": "email_validator.ALLOW_EMPTY_LOCAL",
    "يميل_فاليداتور_ALLOW_دومين_ليتيرال": "email_validator.ALLOW_DOMAIN_LITERAL",
    "يميل_فاليداتور_ALLOW_ديسبلي_NAME": "email_validator.ALLOW_DISPLAY_NAME",
    "يميل_فاليداتور_ALLOW_سمتبوتف8": "email_validator.ALLOW_SMTPUTF8",
    "يميل_فاليداتور_ALLOW_كوتيد_LOCAL": "email_validator.ALLOW_QUOTED_LOCAL",
    "يميل_فاليداتور_CHECK_ديليفيرابيليتي": "email_validator.CHECK_DELIVERABILITY",
    "يميل_فاليداتور_TEST_ينفيرونمينت": "email_validator.TEST_ENVIRONMENT",
    "يميل_فاليداتور_TYPE_تشيكينج": "email_validator.TYPE_CHECKING",
    "يميل_فاليداتور_افتراضي_مهلة": "email_validator.DEFAULT_TIMEOUT",
    "يميل_فاليداتور_جلوبالي_ديليفيرابل": "email_validator.GLOBALLY_DELIVERABLE",
    "يميل_فاليداتور_رفك_كونستانتس_ATEXT": "email_validator.rfc_constants.ATEXT",
    "يميل_فاليداتور_رفك_كونستانتس_ATEXT_INTL": "email_validator.rfc_constants.ATEXT_INTL",
    "يميل_فاليداتور_رفك_كونستانتس_DNS_LABEL_طول_LIMIT": "email_validator.rfc_constants.DNS_LABEL_LENGTH_LIMIT",
    "يميل_فاليداتور_رفك_كونستانتس_EMAIL_MAX_طول": "email_validator.rfc_constants.EMAIL_MAX_LENGTH",
    "يميل_فاليداتور_رفك_كونستانتس_LOCAL_PART_MAX_طول": "email_validator.rfc_constants.LOCAL_PART_MAX_LENGTH",
    "يميل_فاليداتور_رفك_كونستانتس_دومين_MAX_طول": "email_validator.rfc_constants.DOMAIN_MAX_LENGTH",
    "يميل_فاليداتور_رفك_كونستانتس_هوستنام_LABEL": "email_validator.rfc_constants.HOSTNAME_LABEL",
    "يميل_فاليداتور_سينتاكس_DNS_LABEL_طول_LIMIT": "email_validator.syntax.DNS_LABEL_LENGTH_LIMIT",
    "يميل_فاليداتور_سينتاكس_EMAIL_MAX_طول": "email_validator.syntax.EMAIL_MAX_LENGTH",
    "يميل_فاليداتور_سينتاكس_LOCAL_PART_MAX_طول": "email_validator.syntax.LOCAL_PART_MAX_LENGTH",
    "يميل_فاليداتور_سينتاكس_دومين_MAX_طول": "email_validator.syntax.DOMAIN_MAX_LENGTH",
    "يميل_فاليداتور_صارم": "email_validator.STRICT",
}

IMPORT_MODULES = ['email_validator', 'email_validator.deliverability', 'email_validator.exceptions', 'email_validator.rfc_constants', 'email_validator.syntax', 'email_validator.types', 'email_validator.validate_email']
IMPORT_CHECK = r"(?<![\w.])(?:email_validator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EMAIL_VALIDATOR_HELP = [
    "# email_validator - مكتبة email_validator للغة APL",
]

_EMAIL_VALIDATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _email_validator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EMAIL_VALIDATOR_CONSTS:
        return EMAIL_VALIDATOR_CONSTS[word]
    if word in EMAIL_VALIDATOR_FUNCS:
        return EMAIL_VALIDATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EMAIL_VALIDATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EMAIL_VALIDATOR_TOKEN.sub(_email_validator_replace, text)
