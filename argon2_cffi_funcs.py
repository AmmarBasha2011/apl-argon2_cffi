"""مولّد تلقائياً — مكتبة argon2_cffi لـ APL.

مكتبة argon2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية argon2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARGON2_CFFI_FUNCS = {
    "ارجون_2_بروفيليس_جلب_افتراضي_باراميتيرس": "argon2.profiles.get_default_parameters",
    "ارجون_2_لو_ليفيل_خطأ_إلى_نص": "argon2.low_level.error_to_str",
    "ارجون_2_لو_ليفيل_فيريفي_سيكريت": "argon2.low_level.verify_secret",
    "ارجون_2_لو_ليفيل_كور": "argon2.low_level.core",
    "ارجون_2_لو_ليفيل_نوع": "argon2.low_level.Type",
    "ارجون_2_لو_ليفيل_هاش_سيكريت": "argon2.low_level.hash_secret",
    "ارجون_2_لو_ليفيل_هاش_سيكريت_راو": "argon2.low_level.hash_secret_raw",
    "ارجون_2_يكسيبتيونس_ارجون_2_خطأ": "argon2.exceptions.Argon2Error",
    "ارجون_2_يكسيبتيونس_فيريفي_ميسماتش_خطأ": "argon2.exceptions.VerifyMismatchError",
    "ارجون_2_يكسيبتيونس_فيريفيكاتيون_خطأ": "argon2.exceptions.VerificationError",
    "ارجون_2_يكسيبتيونس_هاشينج_خطأ": "argon2.exceptions.HashingError",
    "ارجون_2_يكسيبتيونس_ونسوبورتيد_باراميتيرس_خطأ": "argon2.exceptions.UnsupportedParametersError",
    "ارجون_2_يكسيبتيونس_ينفاليد_هاش_خطأ": "argon2.exceptions.InvalidHashError",
}

ARGON2_CFFI_CONSTS = {
    "ارجون_2_افتراضي_HASH_طول": "argon2.DEFAULT_HASH_LENGTH",
    "ارجون_2_افتراضي_TIME_COST": "argon2.DEFAULT_TIME_COST",
    "ارجون_2_افتراضي_باراليليسم": "argon2.DEFAULT_PARALLELISM",
    "ارجون_2_افتراضي_عشوائي_SALT_طول": "argon2.DEFAULT_RANDOM_SALT_LENGTH",
    "ارجون_2_افتراضي_ميموري_COST": "argon2.DEFAULT_MEMORY_COST",
    "ارجون_2_لو_ليفيل_ارجون2_فيرسيون": "argon2.low_level.ARGON2_VERSION",
}

IMPORT_MODULES = ['argon2', 'argon2.exceptions', 'argon2.low_level', 'argon2.profiles']
IMPORT_CHECK = r"(?<![\w.])(?:argon2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARGON2_CFFI_HELP = [
    "# argon2_cffi - مكتبة argon2 للغة APL",
]

_ARGON2_CFFI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _argon2_cffi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARGON2_CFFI_CONSTS:
        return ARGON2_CFFI_CONSTS[word]
    if word in ARGON2_CFFI_FUNCS:
        return ARGON2_CFFI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARGON2_CFFI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARGON2_CFFI_TOKEN.sub(_argon2_cffi_replace, text)
