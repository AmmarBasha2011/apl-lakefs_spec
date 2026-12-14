# مكتبة lakefs_spec للغة APL

مكتبة lakefs_spec للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lakefs_spec`.

## التثبيت

```
عمار مكتبة تحميل lakefs_spec
```

أو من داخل مشروعك:

```apl
استورد lakefs_spec
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lakefs_spec`، فلازم تكون متسطبة:

```
pip install lakefs-spec
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 39، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لاكيفس_سبيك_أنواع_ريكويست_إعداد` | `lakefs_spec.types.RequestConfig` | دالة |
| `لاكيفس_سبيك_أنواع_ميرج_كوارجس` | `lakefs_spec.types.MergeKwargs` | دالة |
| `لاكيفس_سبيك_أنواع_وبجيكت_معلومات_بيانات` | `lakefs_spec.types.ObjectInfoData` | دالة |
| `لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون` | `lakefs_spec.transaction.LakeFSTransaction` | دالة |
| `لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون_تاج` | `lakefs_spec.transaction.LakeFSTransaction.tag` | دالة |
| `لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون_ريف_بارس` | `lakefs_spec.transaction.LakeFSTransaction.rev_parse` | دالة |
| `لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون_ريفيرت` | `lakefs_spec.transaction.LakeFSTransaction.revert` | دالة |
| `لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون_كوميت` | `lakefs_spec.transaction.LakeFSTransaction.commit` | دالة |
| `لاكيفس_سبيك_ترانساكتيون_لاك_FS_ترانساكتيون_ميرج` | `lakefs_spec.transaction.LakeFSTransaction.merge` | دالة |
| `لاكيفس_سبيك_سبيك_بريفيكس_ويث_ونديرسكور` | `lakefs_spec.spec.prefix_with_underscore` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم` | `lakefs_spec.spec.LakeFSFileSystem` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_افتح` | `lakefs_spec.spec.LakeFSFileSystem.open` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_بوت_ملف` | `lakefs_spec.spec.LakeFSFileSystem.put_file` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_تاوتش` | `lakefs_spec.spec.LakeFSFileSystem.touch` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_تشيكسوم` | `lakefs_spec.spec.LakeFSFileSystem.checksum` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_جلب_ملف` | `lakefs_spec.spec.LakeFSFileSystem.get_file` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_ذيل` | `lakefs_spec.spec.LakeFSFileSystem.tail` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_رم` | `lakefs_spec.spec.LakeFSFileSystem.rm` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_رم_ملف` | `lakefs_spec.spec.LakeFSFileSystem.rm_file` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_كب_ملف` | `lakefs_spec.spec.LakeFSFileSystem.cp_file` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_كريتيد` | `lakefs_spec.spec.LakeFSFileSystem.created` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_لس` | `lakefs_spec.spec.LakeFSFileSystem.ls` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_معلومات` | `lakefs_spec.spec.LakeFSFileSystem.info` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_موديفيد` | `lakefs_spec.spec.LakeFSFileSystem.modified` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_ورابيد_ابي_استدعاء` | `lakefs_spec.spec.LakeFSFileSystem.wrapped_api_call` | دالة |
| `لاكيفس_سبيك_سبيك_لاك_FS_ملف_سيستيم_يكسيستس` | `lakefs_spec.spec.LakeFSFileSystem.exists` | دالة |
| `لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_ريدير` | `lakefs_spec.file.LakeFSObjectReader` | دالة |
| `لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_ريدير_ابحث` | `lakefs_spec.file.LakeFSObjectReader.seek` | دالة |
| `لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_ريدير_اقرأ` | `lakefs_spec.file.LakeFSObjectReader.read` | دالة |
| `لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_ريدير_ريدلين` | `lakefs_spec.file.LakeFSObjectReader.readline` | دالة |
| `لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_وريتير` | `lakefs_spec.file.LakeFSObjectWriter` | دالة |
| `لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_وريتير_أغلق` | `lakefs_spec.file.LakeFSObjectWriter.close` | دالة |
| `لاكيفس_سبيك_ملف_لاك_FS_وبجيكت_وريتير_اكتب` | `lakefs_spec.file.LakeFSObjectWriter.write` | دالة |
| `لاكيفس_سبيك_وتيل_باتشيد` | `lakefs_spec.util.batched` | دالة |
| `لاكيفس_سبيك_وتيل_باجيناتيد_ابي_ريسبونس` | `lakefs_spec.util.PaginatedApiResponse` | دالة |
| `لاكيفس_سبيك_وتيل_بارس` | `lakefs_spec.util.parse` | دالة |
| `لاكيفس_سبيك_وتيل_ديباجينات` | `lakefs_spec.util.depaginate` | دالة |
| `لاكيفس_سبيك_وتيل_مد_5_تشيكسوم` | `lakefs_spec.util.md5_checksum` | دالة |
| `لاكيفس_سبيك_يرورس_ترانسلات_لاكيفس_خطأ` | `lakefs_spec.errors.translate_lakefs_error` | دالة |
| `لاكيفس_سبيك_ترانساكتيون_TYPE_تشيكينج` | `lakefs_spec.transaction.TYPE_CHECKING` | ثابت |
| `لاكيفس_سبيك_سبيك_MAX_احذف_OBJS` | `lakefs_spec.spec.MAX_DELETE_OBJS` | ثابت |
