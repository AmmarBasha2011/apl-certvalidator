# مكتبة certvalidator للغة APL

مكتبة certvalidator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `certvalidator`.

## التثبيت

```
عمار مكتبة تحميل certvalidator
```

أو من داخل مشروعك:

```apl
استورد certvalidator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `certvalidator`، فلازم تكون متسطبة:

```
pip install certvalidator
```

## الكلمات اللي بتضيفها

**54 عنصراً عربياً** (الدوال: 54، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري` | `certvalidator.registry.CertificateRegistry` | دالة |
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_أضف_وثير_سيرت` | `certvalidator.registry.CertificateRegistry.add_other_cert` | دالة |
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_بويلد_باثس` | `certvalidator.registry.CertificateRegistry.build_paths` | دالة |
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_ريتريف_حسب_اسم` | `certvalidator.registry.CertificateRegistry.retrieve_by_name` | دالة |
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_ريتريف_حسب_مفتاح_يدينتيفير` | `certvalidator.registry.CertificateRegistry.retrieve_by_key_identifier` | دالة |
| `سيرتفاليداتور_ريجيستري_سيرتيفيكات_ريجيستري_هل_كا` | `certvalidator.registry.CertificateRegistry.is_ca` | دالة |
| `سيرتفاليداتور_سيرتيفيكات_فاليداتور` | `certvalidator.CertificateValidator` | دالة |
| `سيرتفاليداتور_سيرتيفيكات_فاليداتور_فاليدات_تلس` | `certvalidator.CertificateValidator.validate_tls` | دالة |
| `سيرتفاليداتور_سيرتيفيكات_فاليداتور_فاليدات_وساج` | `certvalidator.CertificateValidator.validate_usage` | دالة |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_روت` | `certvalidator.validate.PolicyTreeRoot` | دالة |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_روت_أضف_تشيلد` | `certvalidator.validate.PolicyTreeRoot.add_child` | دالة |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_روت_احذف_تشيلد` | `certvalidator.validate.PolicyTreeRoot.remove_child` | دالة |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_روت_عند_ديبث` | `certvalidator.validate.PolicyTreeRoot.at_depth` | دالة |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_روت_والك_وب` | `certvalidator.validate.PolicyTreeRoot.walk_up` | دالة |
| `سيرتفاليداتور_فاليدات_بوليسي_تري_نود` | `certvalidator.validate.PolicyTreeNode` | دالة |
| `سيرتفاليداتور_فاليدات_فاليدات_تلس_هوستنام` | `certvalidator.validate.validate_tls_hostname` | دالة |
| `سيرتفاليداتور_فاليدات_فاليدات_مسار` | `certvalidator.validate.validate_path` | دالة |
| `سيرتفاليداتور_فاليدات_فاليدات_وساج` | `certvalidator.validate.validate_usage` | دالة |
| `سيرتفاليداتور_فاليدات_فيريفي_كرل` | `certvalidator.validate.verify_crl` | دالة |
| `سيرتفاليداتور_فاليدات_فيريفي_وكسب_ريسبونس` | `certvalidator.validate.verify_ocsp_response` | دالة |
| `سيرتفاليداتور_كرل_كلينت_فيتش` | `certvalidator.crl_client.fetch` | دالة |
| `سيرتفاليداتور_كرل_كلينت_فيتش_سيرتس` | `certvalidator.crl_client.fetch_certs` | دالة |
| `سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست` | `certvalidator.context.ValidationContext` | دالة |
| `سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_امسح_فاليداتيون` | `certvalidator.context.ValidationContext.clear_validation` | دالة |
| `سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_تشيك_فاليداتيون` | `certvalidator.context.ValidationContext.check_validation` | دالة |
| `سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_تشيك_كرل_يسوير` | `certvalidator.context.ValidationContext.check_crl_issuer` | دالة |
| `سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_ريتريف_كرلس` | `certvalidator.context.ValidationContext.retrieve_crls` | دالة |
| `سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_ريتريف_وكسبس` | `certvalidator.context.ValidationContext.retrieve_ocsps` | دالة |
| `سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_ريكورد_فاليداتيون` | `certvalidator.context.ValidationContext.record_validation` | دالة |
| `سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_ريكورد_كرل_يسوير` | `certvalidator.context.ValidationContext.record_crl_issuer` | دالة |
| `سيرتفاليداتور_كونتيكست_فاليداتيون_كونتيكست_هل_وهيتيليستيد` | `certvalidator.context.ValidationContext.is_whitelisted` | دالة |
| `سيرتفاليداتور_مسار_فاليداتيون_مسار` | `certvalidator.path.ValidationPath` | دالة |
| `سيرتفاليداتور_مسار_فاليداتيون_مسار_ألحق` | `certvalidator.path.ValidationPath.append` | دالة |
| `سيرتفاليداتور_مسار_فاليداتيون_مسار_اسحب` | `certvalidator.path.ValidationPath.pop` | دالة |
| `سيرتفاليداتور_مسار_فاليداتيون_مسار_انسخ` | `certvalidator.path.ValidationPath.copy` | دالة |
| `سيرتفاليداتور_مسار_فاليداتيون_مسار_بريبيند` | `certvalidator.path.ValidationPath.prepend` | دالة |
| `سيرتفاليداتور_مسار_فاليداتيون_مسار_ترونكات_إلى` | `certvalidator.path.ValidationPath.truncate_to` | دالة |
| `سيرتفاليداتور_مسار_فاليداتيون_مسار_ترونكات_إلى_يسوير` | `certvalidator.path.ValidationPath.truncate_to_issuer` | دالة |
| `سيرتفاليداتور_مسار_فاليداتيون_مسار_جد_يسوير` | `certvalidator.path.ValidationPath.find_issuer` | دالة |
| `سيرتفاليداتور_وكسب_كلينت_فيتش` | `certvalidator.ocsp_client.fetch` | دالة |
| `سيرتفاليداتور_يرورس_CRL_فاليداتيون_خطأ` | `certvalidator.errors.CRLValidationError` | دالة |
| `سيرتفاليداتور_يرورس_CRL_فاليداتيون_ينديتيرمينات_خطأ` | `certvalidator.errors.CRLValidationIndeterminateError` | دالة |
| `سيرتفاليداتور_يرورس_CRL_نو_مطابقات_خطأ` | `certvalidator.errors.CRLNoMatchesError` | دالة |
| `سيرتفاليداتور_يرورس_OCSP_فاليداتيون_خطأ` | `certvalidator.errors.OCSPValidationError` | دالة |
| `سيرتفاليداتور_يرورس_OCSP_فاليداتيون_ينديتيرمينات_خطأ` | `certvalidator.errors.OCSPValidationIndeterminateError` | دالة |
| `سيرتفاليداتور_يرورس_OCSP_نو_مطابقات_خطأ` | `certvalidator.errors.OCSPNoMatchesError` | دالة |
| `سيرتفاليداتور_يرورس_دوبليكات_سيرتيفيكات_خطأ` | `certvalidator.errors.DuplicateCertificateError` | دالة |
| `سيرتفاليداتور_يرورس_ريفوكيد_خطأ` | `certvalidator.errors.RevokedError` | دالة |
| `سيرتفاليداتور_يرورس_سوفت_فيل_خطأ` | `certvalidator.errors.SoftFailError` | دالة |
| `سيرتفاليداتور_يرورس_فاليداتيون_خطأ` | `certvalidator.errors.ValidationError` | دالة |
| `سيرتفاليداتور_يرورس_مسار_بويلدينج_خطأ` | `certvalidator.errors.PathBuildingError` | دالة |
| `سيرتفاليداتور_يرورس_مسار_خطأ` | `certvalidator.errors.PathError` | دالة |
| `سيرتفاليداتور_يرورس_مسار_فاليداتيون_خطأ` | `certvalidator.errors.PathValidationError` | دالة |
| `سيرتفاليداتور_يرورس_ينفاليد_سيرتيفيكات_خطأ` | `certvalidator.errors.InvalidCertificateError` | دالة |
