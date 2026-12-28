"""مولّد تلقائياً — مكتبة bpcode لـ APL.

مكتبة bpcode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bpcode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BPCODE_FUNCS = {
    "بكود_باكوب_اوتو_باك_وب": "bpcode.backup.AutoBackUp",
    "بكود_باكوب_تشيكفيرسيون": "bpcode.backup.checkversion",
    "بكود_باكوب_جلب_كل_متيميس": "bpcode.backup.get_all_mtimes",
    "بكود_باكوب_سكان_ديرس": "bpcode.backup.scan_dirs",
    "بكود_باكوب_سيرتشسيرفير": "bpcode.backup.searchserver",
    "بكود_باكوب_لوجين": "bpcode.backup.login",
    "بكود_باكوب_ملف_هاش": "bpcode.backup.file_hash",
    "بكود_باكوب_وبلود_كل_ديرس": "bpcode.backup.upload_all_dirs",
    "بكود_باكوب_وبلودفيل": "bpcode.backup.uploadfile",
    "بكود_بدون_جيتفيليليست": "bpcode.bpdown.getfilelist",
    "بكود_بدون_دون": "bpcode.bpdown.down",
    "بكود_بدون_لوجين": "bpcode.bpdown.login",
    "بكود_بدون_مين": "bpcode.bpdown.main",
    "بكود_بسيرفير_اب_01_ابس_اب_01_إعداد": "bpcode.bpserver.app01.apps.App01Config",
    "بكود_بسيرفير_اب_01_عروض_باسيدير": "bpcode.bpserver.app01.views.basedir",
    "بكود_بسيرفير_اب_01_عروض_بروجيكتليست": "bpcode.bpserver.app01.views.projectlist",
    "بكود_بسيرفير_اب_01_عروض_بينج": "bpcode.bpserver.app01.views.ping",
    "بكود_بسيرفير_اب_01_عروض_تشيك_اكسيس": "bpcode.bpserver.app01.views.check_access",
    "بكود_بسيرفير_اب_01_عروض_تشيكفيرسيون": "bpcode.bpserver.app01.views.checkversion",
    "بكود_بسيرفير_اب_01_عروض_جيتديرس": "bpcode.bpserver.app01.views.getdirs",
    "بكود_بسيرفير_اب_01_عروض_ديرس": "bpcode.bpserver.app01.views.dirs",
    "بكود_بسيرفير_اب_01_عروض_فهرس": "bpcode.bpserver.app01.views.index",
    "بكود_بسيرفير_اب_01_عروض_كلينتجيتديرس": "bpcode.bpserver.app01.views.clientgetdirs",
    "بكود_بسيرفير_اب_01_عروض_لوجين": "bpcode.bpserver.app01.views.login",
    "بكود_بسيرفير_اب_01_عروض_ملف_هاش": "bpcode.bpserver.app01.views.file_hash",
    "بكود_بسيرفير_اب_01_عروض_هاش_تشيك": "bpcode.bpserver.app01.views.hashCheck",
    "بكود_بسيرفير_اب_01_عروض_وبلودفيل": "bpcode.bpserver.app01.views.uploadfile",
    "بكود_بسيرفير_اب_01_عروض_ويبلوجين": "bpcode.bpserver.app01.views.weblogin",
    "بكود_بسيرفير_اب_01_عروض_ويبينسور": "bpcode.bpserver.app01.views.webensure",
    "بكود_بسيرفير_اب_01_عروض_يسليف": "bpcode.bpserver.app01.views.islive",
    "بكود_بسيرفير_ماناج_مين": "bpcode.bpserver.manage.main",
    "بكود_ستارتناس_مين": "bpcode.startnas.main",
    "بكود_كلي_مين": "bpcode.cli.main",
    "بكود_ناس_إنشاء_فهرس": "bpcode.nas.create_index",
    "بكود_ناس_اكتب_سجل": "bpcode.nas.write_log",
    "بكود_ناس_جلب_بروجيكتليست": "bpcode.nas.get_projectlist",
    "بكود_ناس_جيتفيليليست": "bpcode.nas.getfilelist",
    "بكود_ناس_دون": "bpcode.nas.down",
    "بكود_ناس_ريدجسون": "bpcode.nas.readjson",
    "بكود_ناس_سيرتشسيرفير": "bpcode.nas.searchserver",
    "بكود_ناس_لوجين": "bpcode.nas.login",
    "بكود_ناس_مين": "bpcode.nas.main",
}

BPCODE_CONSTS = {
    "بكود_باكوب_CACHE_FILE": "bpcode.backup.CACHE_FILE",
    "بكود_بسيرفير_بسيرفير_سيتينجس_AUTH_باسورد_فاليداتورس": "bpcode.bpserver.bpserver.settings.AUTH_PASSWORD_VALIDATORS",
    "بكود_بسيرفير_بسيرفير_سيتينجس_CORS_ALLOW_ALL_وريجينس": "bpcode.bpserver.bpserver.settings.CORS_ALLOW_ALL_ORIGINS",
    "بكود_بسيرفير_بسيرفير_سيتينجس_DEBUG": "bpcode.bpserver.bpserver.settings.DEBUG",
    "بكود_بسيرفير_بسيرفير_سيتينجس_MEDIA_URL": "bpcode.bpserver.bpserver.settings.MEDIA_URL",
    "بكود_بسيرفير_بسيرفير_سيتينجس_ROOT_ورلكونف": "bpcode.bpserver.bpserver.settings.ROOT_URLCONF",
    "بكود_بسيرفير_بسيرفير_سيتينجس_TIME_ZONE": "bpcode.bpserver.bpserver.settings.TIME_ZONE",
    "بكود_بسيرفير_بسيرفير_سيتينجس_USE_I18N": "bpcode.bpserver.bpserver.settings.USE_I18N",
    "بكود_بسيرفير_بسيرفير_سيتينجس_USE_TZ": "bpcode.bpserver.bpserver.settings.USE_TZ",
    "بكود_بسيرفير_بسيرفير_سيتينجس_WSGI_ابليكاتيون": "bpcode.bpserver.bpserver.settings.WSGI_APPLICATION",
    "بكود_بسيرفير_بسيرفير_سيتينجس_افتراضي_AUTO_FIELD": "bpcode.bpserver.bpserver.settings.DEFAULT_AUTO_FIELD",
    "بكود_بسيرفير_بسيرفير_سيتينجس_الويد_HOSTS": "bpcode.bpserver.bpserver.settings.ALLOWED_HOSTS",
    "بكود_بسيرفير_بسيرفير_سيتينجس_ستاتيك_URL": "bpcode.bpserver.bpserver.settings.STATIC_URL",
    "بكود_بسيرفير_بسيرفير_سيتينجس_ستاتيكفيليس_ستوراج": "bpcode.bpserver.bpserver.settings.STATICFILES_STORAGE",
    "بكود_بسيرفير_بسيرفير_سيتينجس_سيكريت_KEY": "bpcode.bpserver.bpserver.settings.SECRET_KEY",
    "بكود_بسيرفير_بسيرفير_سيتينجس_لانجواج_CODE": "bpcode.bpserver.bpserver.settings.LANGUAGE_CODE",
    "بكود_بسيرفير_بسيرفير_سيتينجس_ميدليوار": "bpcode.bpserver.bpserver.settings.MIDDLEWARE",
    "بكود_بسيرفير_بسيرفير_سيتينجس_ينستاليد_APPS": "bpcode.bpserver.bpserver.settings.INSTALLED_APPS",
}

IMPORT_MODULES = ['bpcode', 'bpcode.backup', 'bpcode.bpdown', 'bpcode.bpserver.app01.apps', 'bpcode.bpserver.bpserver.settings', 'bpcode.bpserver.manage', 'bpcode.cli', 'bpcode.startnas']
IMPORT_CHECK = r"(?<![\w.])(?:bpcode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BPCODE_HELP = [
    "# bpcode - مكتبة bpcode للغة APL",
]

_BPCODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bpcode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BPCODE_CONSTS:
        return BPCODE_CONSTS[word]
    if word in BPCODE_FUNCS:
        return BPCODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BPCODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BPCODE_TOKEN.sub(_bpcode_replace, text)
