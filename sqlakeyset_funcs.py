"""مولّد تلقائياً — مكتبة sqlakeyset لـ APL.

مكتبة sqlakeyset للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlakeyset، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLAKEYSET_FUNCS = {
    "سقلاكيسيت_أنواع_ماركير": "sqlakeyset.types.Marker",
    "سقلاكيسيت_اسينسيو_سيليكت_باج": "sqlakeyset.asyncio.select_page",
    "سقلاكيسيت_اسينسيو_كور_جلب_باج": "sqlakeyset.asyncio.core_get_page",
    "سقلاكيسيت_باجينج_بروسيس_ارجس": "sqlakeyset.paging.process_args",
    "سقلاكيسيت_باجينج_بريبار_باجينج": "sqlakeyset.paging.prepare_paging",
    "سقلاكيسيت_باجينج_جلب_باج": "sqlakeyset.paging.get_page",
    "سقلاكيسيت_باجينج_سيليكت_باج": "sqlakeyset.paging.select_page",
    "سقلاكيسيت_باجينج_كان_وس_ناتيف_توبليس": "sqlakeyset.paging.can_use_native_tuples",
    "سقلاكيسيت_باجينج_كور_باج_فروم_روس": "sqlakeyset.paging.core_page_from_rows",
    "سقلاكيسيت_باجينج_كور_جلب_باج": "sqlakeyset.paging.core_get_page",
    "سقلاكيسيت_باجينج_كومبار_توبليس": "sqlakeyset.paging.compare_tuples",
    "سقلاكيسيت_باجينج_ورم_باج_فروم_روس": "sqlakeyset.paging.orm_page_from_rows",
    "سقلاكيسيت_باجينج_ورم_جلب_باج": "sqlakeyset.paging.orm_get_page",
    "سقلاكيسيت_باجينج_وهير_شرط_فور_باج": "sqlakeyset.paging.where_condition_for_page",
    "سقلاكيسيت_ريسولتس_باج": "sqlakeyset.results.Page",
    "سقلاكيسيت_ريسولتس_باج_سكالار": "sqlakeyset.results.Page.scalar",
    "سقلاكيسيت_ريسولتس_باج_مفاتيح": "sqlakeyset.results.Page.keys",
    "سقلاكيسيت_ريسولتس_باج_واحد": "sqlakeyset.results.Page.one",
    "سقلاكيسيت_ريسولتس_باجينج": "sqlakeyset.results.Paging",
    "سقلاكيسيت_ريسولتس_باجينج_بوكمارك_عناصر": "sqlakeyset.results.Paging.bookmark_items",
    "سقلاكيسيت_ريسولتس_باجينج_جلب_بوكمارك_عند": "sqlakeyset.results.Paging.get_bookmark_at",
    "سقلاكيسيت_ريسولتس_باجينج_جلب_ماركير_عند": "sqlakeyset.results.Paging.get_marker_at",
    "سقلاكيسيت_ريسولتس_باجينج_عناصر": "sqlakeyset.results.Paging.items",
    "سقلاكيسيت_ريسولتس_سيرياليز_بوكمارك": "sqlakeyset.results.serialize_bookmark",
    "سقلاكيسيت_ريسولتس_كوستوم_بوكمارك_نوع": "sqlakeyset.results.custom_bookmark_type",
    "سقلاكيسيت_ريسولتس_ونسيرياليز_بوكمارك": "sqlakeyset.results.unserialize_bookmark",
    "سقلاكيسيت_سقلا_20_ترونكاتيد_رو": "sqlakeyset.sqla20.TruncatedRow",
    "سقلاكيسيت_سقلا_20_ترونكاتيد_رو_مفاتيح": "sqlakeyset.sqla20.TruncatedRow.keys",
    "سقلاكيسيت_سقلا_20_جمّع_حسب_كلاوسيس": "sqlakeyset.sqla20.group_by_clauses",
    "سقلاكيسيت_سقلا_20_كور_كويرك_رو": "sqlakeyset.sqla20.core_coerce_row",
    "سقلاكيسيت_سقلا_20_كور_نتيجة_نوع": "sqlakeyset.sqla20.core_result_type",
    "سقلاكيسيت_سقلا_20_نتيجة_مفاتيح": "sqlakeyset.sqla20.result_keys",
    "سقلاكيسيت_سقلا_20_وردير_حسب_كلاوسيس": "sqlakeyset.sqla20.order_by_clauses",
    "سقلاكيسيت_سقلا_20_ورم_إلى_سيليكتابل": "sqlakeyset.sqla20.orm_to_selectable",
    "سقلاكيسيت_سقلا_20_ورم_كويرك_رو": "sqlakeyset.sqla20.orm_coerce_row",
    "سقلاكيسيت_سقلا_20_ورم_كويري_مفاتيح": "sqlakeyset.sqla20.orm_query_keys",
    "سقلاكيسيت_سقلا_20_ورم_نتيجة_نوع": "sqlakeyset.sqla20.orm_result_type",
    "سقلاكيسيت_سقلا_جلب_بيند": "sqlakeyset.sqla.get_bind",
    "سقلاكيسيت_سقلا_جلب_سيسيون": "sqlakeyset.sqla.get_session",
    "سقلاكيسيت_سيريال_سيريال_باج_سيرياليزاتيون_خطأ": "sqlakeyset.serial.serial.PageSerializationError",
    "سقلاكيسيت_سيريال_سيريال_باد_بوكمارك": "sqlakeyset.serial.serial.BadBookmark",
    "سقلاكيسيت_سيريال_سيريال_بارسيدات": "sqlakeyset.serial.serial.parsedate",
    "سقلاكيسيت_سيريال_سيريال_بينديكود": "sqlakeyset.serial.serial.bindecode",
    "سقلاكيسيت_سيريال_سيريال_بينينكود": "sqlakeyset.serial.serial.binencode",
    "سقلاكيسيت_سيريال_سيريال_ديسيرياليز_صحيح": "sqlakeyset.serial.serial.deserialize_int",
    "سقلاكيسيت_سيريال_سيريال_سيريال": "sqlakeyset.serial.serial.Serial",
    "سقلاكيسيت_سيريال_سيريال_سيريال_اربط": "sqlakeyset.serial.serial.Serial.join",
    "سقلاكيسيت_سيريال_سيريال_سيريال_جلب_سيرياليزير": "sqlakeyset.serial.serial.Serial.get_serializer",
    "سقلاكيسيت_سيريال_سيريال_سيريال_ريجيستير_نوع": "sqlakeyset.serial.serial.Serial.register_type",
    "سقلاكيسيت_سيريال_سيريال_سيريال_سيرياليز_قيم": "sqlakeyset.serial.serial.Serial.serialize_values",
    "سقلاكيسيت_سيريال_سيريال_سيريال_سيرياليز_قيمة": "sqlakeyset.serial.serial.Serial.serialize_value",
    "سقلاكيسيت_سيريال_سيريال_سيريال_قسّم": "sqlakeyset.serial.serial.Serial.split",
    "سقلاكيسيت_سيريال_سيريال_سيريال_ونسيرياليز_قيم": "sqlakeyset.serial.serial.Serial.unserialize_values",
    "سقلاكيسيت_سيريال_سيريال_سيريال_ونسيرياليز_قيمة": "sqlakeyset.serial.serial.Serial.unserialize_value",
    "سقلاكيسيت_سيريال_سيريال_كونفيجوراتيون_خطأ": "sqlakeyset.serial.serial.ConfigurationError",
    "سقلاكيسيت_سيريال_سيريال_نوت_A_بويلتين": "sqlakeyset.serial.serial.NotABuiltin",
    "سقلاكيسيت_سيريال_سيريال_ونريجيستيريد_نوع": "sqlakeyset.serial.serial.UnregisteredType",
    "سقلاكيسيت_سيريال_سيريال_ونيسكاب": "sqlakeyset.serial.serial.unescape",
    "سقلاكيسيت_سيريال_سيريال_يسكاب": "sqlakeyset.serial.serial.escape",
    "سقلاكيسيت_سيريال_سيريال_ينفاليد_باج": "sqlakeyset.serial.serial.InvalidPage",
    "سقلاكيسيت_سيريال_سيريال_ينفيرت_بويلتين": "sqlakeyset.serial.serial.invert_builtin",
    "سقلاكيسيت_كولومنس_OC": "sqlakeyset.columns.OC",
    "سقلاكيسيت_كولومنس_OC_زوج_فور_كومباريسون": "sqlakeyset.columns.OC.pair_for_comparison",
    "سقلاكيسيت_كولومنس_ابينديد_كولومن": "sqlakeyset.columns.AppendedColumn",
    "سقلاكيسيت_كولومنس_ابينديد_كولومن_جلب_فروم_رو": "sqlakeyset.columns.AppendedColumn.get_from_row",
    "سقلاكيسيت_كولومنس_اتريبوت_كولومن": "sqlakeyset.columns.AttributeColumn",
    "سقلاكيسيت_كولومنس_اتريبوت_كولومن_جلب_فروم_رو": "sqlakeyset.columns.AttributeColumn.get_from_row",
    "سقلاكيسيت_كولومنس_بارس_وب_كلاوس": "sqlakeyset.columns.parse_ob_clause",
    "سقلاكيسيت_كولومنس_جد_وردير_مفتاح": "sqlakeyset.columns.find_order_key",
    "سقلاكيسيت_كولومنس_ديريف_وردير_مفتاح": "sqlakeyset.columns.derive_order_key",
    "سقلاكيسيت_كولومنس_ديريكت_كولومن": "sqlakeyset.columns.DirectColumn",
    "سقلاكيسيت_كولومنس_ديريكت_كولومن_جلب_فروم_رو": "sqlakeyset.columns.DirectColumn.get_from_row",
    "سقلاكيسيت_كولومنس_ستريب_لابيلس": "sqlakeyset.columns.strip_labels",
    "سقلاكيسيت_كولومنس_مابيد_وردير_كولومن": "sqlakeyset.columns.MappedOrderColumn",
    "سقلاكيسيت_كولومنس_مابيد_وردير_كولومن_جلب_فروم_رو": "sqlakeyset.columns.MappedOrderColumn.get_from_row",
}

SQLAKEYSET_CONSTS = {
    "سقلاكيسيت_اسينسيو_PER_PAGE_افتراضي": "sqlakeyset.asyncio.PER_PAGE_DEFAULT",
    "سقلاكيسيت_باجينج_PER_PAGE_افتراضي": "sqlakeyset.paging.PER_PAGE_DEFAULT",
    "سقلاكيسيت_سقلا_20_ORDER_COL_بريفيكس": "sqlakeyset.sqla20.ORDER_COL_PREFIX",
    "سقلاكيسيت_سقلا_TYPE_تشيكينج": "sqlakeyset.sqla.TYPE_CHECKING",
    "سقلاكيسيت_سيريال_سيريال_DATE": "sqlakeyset.serial.serial.DATE",
    "سقلاكيسيت_سيريال_سيريال_FALSE": "sqlakeyset.serial.serial.FALSE",
    "سقلاكيسيت_سيريال_سيريال_FLOAT": "sqlakeyset.serial.serial.FLOAT",
    "سقلاكيسيت_سيريال_سيريال_NONE": "sqlakeyset.serial.serial.NONE",
    "سقلاكيسيت_سيريال_سيريال_TIME": "sqlakeyset.serial.serial.TIME",
    "سقلاكيسيت_سيريال_سيريال_TRUE": "sqlakeyset.serial.serial.TRUE",
    "سقلاكيسيت_سيريال_سيريال_UUID": "sqlakeyset.serial.serial.UUID",
    "سقلاكيسيت_سيريال_سيريال_بيناري": "sqlakeyset.serial.serial.BINARY",
    "سقلاكيسيت_سيريال_سيريال_تاريخ_ووقت": "sqlakeyset.serial.serial.DATETIME",
    "سقلاكيسيت_سيريال_سيريال_ديسيمال": "sqlakeyset.serial.serial.DECIMAL",
    "سقلاكيسيت_سيريال_سيريال_نص": "sqlakeyset.serial.serial.STRING",
    "سقلاكيسيت_سيريال_سيريال_ينتيجير": "sqlakeyset.serial.serial.INTEGER",
    "سقلاكيسيت_كولومنس_ORDER_COL_بريفيكس": "sqlakeyset.columns.ORDER_COL_PREFIX",
    "سقلاكيسيت_كونستانتس_ORDER_COL_بريفيكس": "sqlakeyset.constants.ORDER_COL_PREFIX",
}

IMPORT_MODULES = ['sqlakeyset', 'sqlakeyset.asyncio', 'sqlakeyset.columns', 'sqlakeyset.constants', 'sqlakeyset.paging', 'sqlakeyset.results', 'sqlakeyset.serial.serial', 'sqlakeyset.sqla', 'sqlakeyset.sqla20', 'sqlakeyset.types']
IMPORT_CHECK = r"(?<![\w.])(?:sqlakeyset)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLAKEYSET_HELP = [
    "# sqlakeyset - مكتبة sqlakeyset للغة APL",
]

_SQLAKEYSET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlakeyset_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLAKEYSET_CONSTS:
        return SQLAKEYSET_CONSTS[word]
    if word in SQLAKEYSET_FUNCS:
        return SQLAKEYSET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLAKEYSET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLAKEYSET_TOKEN.sub(_sqlakeyset_replace, text)
