"""مولّد تلقائياً — مكتبة certvalidator لـ APL.

مكتبة certvalidator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية certvalidator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CERTVALIDATOR_FUNCS = {
    "سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري": "certvalidator.registry.CertificateRegistry",
    "سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_أضف_وثير_سيرت": "certvalidator.registry.CertificateRegistry.add_other_cert",
    "سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_بويلد_باثس": "certvalidator.registry.CertificateRegistry.build_paths",
    "سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_ريتريف_حسب_اسم": "certvalidator.registry.CertificateRegistry.retrieve_by_name",
    "سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_ريتريف_حسب_مفتاح_يدينتيفير": "certvalidator.registry.CertificateRegistry.retrieve_by_key_identifier",
    "سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_هل_كا": "certvalidator.registry.CertificateRegistry.is_ca",
    "سيرتفاليداتور_سيرتيفيكات_فاليداتور": "certvalidator.CertificateValidator",
    "سيرتفاليداتور_سيرتيفيكات_فاليداتور_فاليدات_تلس": "certvalidator.CertificateValidator.validate_tls",
    "سيرتفاليداتور_سيرتيفيكات_فاليداتور_فاليدات_وساج": "certvalidator.CertificateValidator.validate_usage",
    "سيرتفاليداتور_فاليدات_بوليسي_تري_روت": "certvalidator.validate.PolicyTreeRoot",
    "سيرتفاليداتور_فاليدات_بوليسي_تري_روت_أضف_تشيلد": "certvalidator.validate.PolicyTreeRoot.add_child",
    "سيرتفاليداتور_فاليدات_بوليسي_تري_روت_احذف_تشيلد": "certvalidator.validate.PolicyTreeRoot.remove_child",
    "سيرتفاليداتور_فاليدات_بوليسي_تري_روت_عند_ديبث": "certvalidator.validate.PolicyTreeRoot.at_depth",
    "سيرتفاليداتور_فاليدات_بوليسي_تري_روت_والك_وب": "certvalidator.validate.PolicyTreeRoot.walk_up",
    "سيرتفاليداتور_فاليدات_بوليسي_تري_نود": "certvalidator.validate.PolicyTreeNode",
    "سيرتفاليداتور_فاليدات_فاليدات_تلس_هوستنام": "certvalidator.validate.validate_tls_hostname",
    "سيرتفاليداتور_فاليدات_فاليدات_مسار": "certvalidator.validate.validate_path",
    "سيرتفاليداتور_فاليدات_فاليدات_وساج": "certvalidator.validate.validate_usage",
    "سيرتفاليداتور_فاليدات_فيريفي_كرل": "certvalidator.validate.verify_crl",
    "سيرتفاليداتور_فاليدات_فيريفي_وكسب_ريسبونس": "certvalidator.validate.verify_ocsp_response",
    "سيرتفاليداتور_كرل_كلينت_فيتش": "certvalidator.crl_client.fetch",
    "سيرتفاليداتور_كرل_كلينت_فيتش_سيرتس": "certvalidator.crl_client.fetch_certs",
    "سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست": "certvalidator.context.ValidationContext",
    "سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_امسح_فاليداتيون": "certvalidator.context.ValidationContext.clear_validation",
    "سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_تشيك_فاليداتيون": "certvalidator.context.ValidationContext.check_validation",
    "سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_تشيك_كرل_يسوير": "certvalidator.context.ValidationContext.check_crl_issuer",
    "سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_ريتريف_كرلس": "certvalidator.context.ValidationContext.retrieve_crls",
    "سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_ريتريف_وكسبس": "certvalidator.context.ValidationContext.retrieve_ocsps",
    "سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_ريكورد_فاليداتيون": "certvalidator.context.ValidationContext.record_validation",
    "سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_ريكورد_كرل_يسوير": "certvalidator.context.ValidationContext.record_crl_issuer",
    "سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_هل_وهيتيليستيد": "certvalidator.context.ValidationContext.is_whitelisted",
    "سيرتفاليداتور_مسار_فاليداتيون_مسار": "certvalidator.path.ValidationPath",
    "سيرتفاليداتور_مسار_فاليداتيون_مسار_ألحق": "certvalidator.path.ValidationPath.append",
    "سيرتفاليداتور_مسار_فاليداتيون_مسار_اسحب": "certvalidator.path.ValidationPath.pop",
    "سيرتفاليداتور_مسار_فاليداتيون_مسار_انسخ": "certvalidator.path.ValidationPath.copy",
    "سيرتفاليداتور_مسار_فاليداتيون_مسار_بريبيند": "certvalidator.path.ValidationPath.prepend",
    "سيرتفاليداتور_مسار_فاليداتيون_مسار_ترونكات_إلى": "certvalidator.path.ValidationPath.truncate_to",
    "سيرتفاليداتور_مسار_فاليداتيون_مسار_ترونكات_إلى_يسوير": "certvalidator.path.ValidationPath.truncate_to_issuer",
    "سيرتفاليداتور_مسار_فاليداتيون_مسار_جد_يسوير": "certvalidator.path.ValidationPath.find_issuer",
    "سيرتفاليداتور_وكسب_كلينت_فيتش": "certvalidator.ocsp_client.fetch",
    "سيرتفاليداتور_يرورس_CRL_فاليداتيون_خطأ": "certvalidator.errors.CRLValidationError",
    "سيرتفاليداتور_يرورس_CRL_فاليداتيون_ينديتيرمينات_خطأ": "certvalidator.errors.CRLValidationIndeterminateError",
    "سيرتفاليداتور_يرورس_CRL_نو_مطابقات_خطأ": "certvalidator.errors.CRLNoMatchesError",
    "سيرتفاليداتور_يرورس_OCSP_فاليداتيون_خطأ": "certvalidator.errors.OCSPValidationError",
    "سيرتفاليداتور_يرورس_OCSP_فاليداتيون_ينديتيرمينات_خطأ": "certvalidator.errors.OCSPValidationIndeterminateError",
    "سيرتفاليداتور_يرورس_OCSP_نو_مطابقات_خطأ": "certvalidator.errors.OCSPNoMatchesError",
    "سيرتفاليداتور_يرورس_دوبليكات_سيرتيفيكات_خطأ": "certvalidator.errors.DuplicateCertificateError",
    "سيرتفاليداتور_يرورس_ريفوكيد_خطأ": "certvalidator.errors.RevokedError",
    "سيرتفاليداتور_يرورس_سوفت_فيل_خطأ": "certvalidator.errors.SoftFailError",
    "سيرتفاليداتور_يرورس_فاليداتيون_خطأ": "certvalidator.errors.ValidationError",
    "سيرتفاليداتور_يرورس_مسار_بويلدينج_خطأ": "certvalidator.errors.PathBuildingError",
    "سيرتفاليداتور_يرورس_مسار_خطأ": "certvalidator.errors.PathError",
    "سيرتفاليداتور_يرورس_مسار_فاليداتيون_خطأ": "certvalidator.errors.PathValidationError",
    "سيرتفاليداتور_يرورس_ينفاليد_سيرتيفيكات_خطأ": "certvalidator.errors.InvalidCertificateError",
}

CERTVALIDATOR_CONSTS = {
}

IMPORT_MODULES = ['certvalidator', 'certvalidator.context', 'certvalidator.crl_client', 'certvalidator.errors', 'certvalidator.ocsp_client', 'certvalidator.path', 'certvalidator.registry', 'certvalidator.validate']
IMPORT_CHECK = r"(?<![\w.])(?:certvalidator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CERTVALIDATOR_HELP = [
    "# certvalidator - مكتبة certvalidator للغة APL",
]

_CERTVALIDATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _certvalidator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CERTVALIDATOR_CONSTS:
        return CERTVALIDATOR_CONSTS[word]
    if word in CERTVALIDATOR_FUNCS:
        return CERTVALIDATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CERTVALIDATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CERTVALIDATOR_TOKEN.sub(_certvalidator_replace, text)
