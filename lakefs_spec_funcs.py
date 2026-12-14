"""مولّد تلقائياً — مكتبة lakefs_spec لـ APL.

مكتبة lakefs_spec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lakefs_spec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAKEFS_SPEC_FUNCS = {
    "لاكيفس_سبيك_أنواع_ريكويست_إعداد": "lakefs_spec.types.RequestConfig",
    "لاكيفس_سبيك_أنواع_ميرج_كوارجس": "lakefs_spec.types.MergeKwargs",
    "لاكيفس_سبيك_أنواع_وبجيكت_معلومات_بيانات": "lakefs_spec.types.ObjectInfoData",
    "لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون": "lakefs_spec.transaction.LakeFSTransaction",
    "لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون_تاج": "lakefs_spec.transaction.LakeFSTransaction.tag",
    "لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون_ريف_بارس": "lakefs_spec.transaction.LakeFSTransaction.rev_parse",
    "لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون_ريفيرت": "lakefs_spec.transaction.LakeFSTransaction.revert",
    "لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون_كوميت": "lakefs_spec.transaction.LakeFSTransaction.commit",
    "لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون_ميرج": "lakefs_spec.transaction.LakeFSTransaction.merge",
    "لاكيفس_سبيك_سبيك_بريفيكس_ويث_ونديرسكور": "lakefs_spec.spec.prefix_with_underscore",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم": "lakefs_spec.spec.LakeFSFileSystem",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_افتح": "lakefs_spec.spec.LakeFSFileSystem.open",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_بوت_ملف": "lakefs_spec.spec.LakeFSFileSystem.put_file",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_تاوتش": "lakefs_spec.spec.LakeFSFileSystem.touch",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_تشيكسوم": "lakefs_spec.spec.LakeFSFileSystem.checksum",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_جلب_ملف": "lakefs_spec.spec.LakeFSFileSystem.get_file",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_ذيل": "lakefs_spec.spec.LakeFSFileSystem.tail",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_رم": "lakefs_spec.spec.LakeFSFileSystem.rm",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_رم_ملف": "lakefs_spec.spec.LakeFSFileSystem.rm_file",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_كب_ملف": "lakefs_spec.spec.LakeFSFileSystem.cp_file",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_كريتيد": "lakefs_spec.spec.LakeFSFileSystem.created",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_لس": "lakefs_spec.spec.LakeFSFileSystem.ls",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_معلومات": "lakefs_spec.spec.LakeFSFileSystem.info",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_موديفيد": "lakefs_spec.spec.LakeFSFileSystem.modified",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_ورابيد_ابي_استدعاء": "lakefs_spec.spec.LakeFSFileSystem.wrapped_api_call",
    "لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_يكسيستس": "lakefs_spec.spec.LakeFSFileSystem.exists",
    "لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_ريدير": "lakefs_spec.file.LakeFSObjectReader",
    "لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_ريدير_ابحث": "lakefs_spec.file.LakeFSObjectReader.seek",
    "لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_ريدير_اقرأ": "lakefs_spec.file.LakeFSObjectReader.read",
    "لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_ريدير_ريدلين": "lakefs_spec.file.LakeFSObjectReader.readline",
    "لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_وريتير": "lakefs_spec.file.LakeFSObjectWriter",
    "لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_وريتير_أغلق": "lakefs_spec.file.LakeFSObjectWriter.close",
    "لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_وريتير_اكتب": "lakefs_spec.file.LakeFSObjectWriter.write",
    "لاكيفس_سبيك_وتيل_باتشيد": "lakefs_spec.util.batched",
    "لاكيفس_سبيك_وتيل_باجيناتيد_ابي_ريسبونس": "lakefs_spec.util.PaginatedApiResponse",
    "لاكيفس_سبيك_وتيل_بارس": "lakefs_spec.util.parse",
    "لاكيفس_سبيك_وتيل_ديباجينات": "lakefs_spec.util.depaginate",
    "لاكيفس_سبيك_وتيل_مد_5_تشيكسوم": "lakefs_spec.util.md5_checksum",
    "لاكيفس_سبيك_يرورس_ترانسلات_لاكيفس_خطأ": "lakefs_spec.errors.translate_lakefs_error",
}

LAKEFS_SPEC_CONSTS = {
    "لاكيفس_سبيك_ترانساكتيون_TYPE_تشيكينج": "lakefs_spec.transaction.TYPE_CHECKING",
    "لاكيفس_سبيك_سبيك_MAX_احذف_OBJS": "lakefs_spec.spec.MAX_DELETE_OBJS",
}

IMPORT_MODULES = ['lakefs_spec', 'lakefs_spec.errors', 'lakefs_spec.file', 'lakefs_spec.spec', 'lakefs_spec.transaction', 'lakefs_spec.types', 'lakefs_spec.util']
IMPORT_CHECK = r"(?<![\w.])(?:lakefs_spec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAKEFS_SPEC_HELP = [
    "# lakefs_spec - مكتبة lakefs_spec للغة APL",
]

_LAKEFS_SPEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lakefs_spec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAKEFS_SPEC_CONSTS:
        return LAKEFS_SPEC_CONSTS[word]
    if word in LAKEFS_SPEC_FUNCS:
        return LAKEFS_SPEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAKEFS_SPEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAKEFS_SPEC_TOKEN.sub(_lakefs_spec_replace, text)
