# مكتبة sqlakeyset للغة APL

مكتبة sqlakeyset للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sqlakeyset`.

## التثبيت

```
عمار مكتبة تحميل sqlakeyset
```

أو من داخل مشروعك:

```apl
استورد sqlakeyset
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sqlakeyset`، فلازم تكون متسطبة:

```
pip install sqlakeyset
```

## الكلمات اللي بتضيفها

**93 عنصراً عربياً** (الدوال: 75، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سقلاكيسيت_أنواع_ماركير` | `sqlakeyset.types.Marker` | دالة |
| `سقلاكيسيت_اسينسيو_سيليكت_باج` | `sqlakeyset.asyncio.select_page` | دالة |
| `سقلاكيسيت_اسينسيو_كور_جلب_باج` | `sqlakeyset.asyncio.core_get_page` | دالة |
| `سقلاكيسيت_باجينج_بروسيس_ارجس` | `sqlakeyset.paging.process_args` | دالة |
| `سقلاكيسيت_باجينج_بريبار_باجينج` | `sqlakeyset.paging.prepare_paging` | دالة |
| `سقلاكيسيت_باجينج_جلب_باج` | `sqlakeyset.paging.get_page` | دالة |
| `سقلاكيسيت_باجينج_سيليكت_باج` | `sqlakeyset.paging.select_page` | دالة |
| `سقلاكيسيت_باجينج_كان_وس_ناتيف_توبليس` | `sqlakeyset.paging.can_use_native_tuples` | دالة |
| `سقلاكيسيت_باجينج_كور_باج_فروم_روس` | `sqlakeyset.paging.core_page_from_rows` | دالة |
| `سقلاكيسيت_باجينج_كور_جلب_باج` | `sqlakeyset.paging.core_get_page` | دالة |
| `سقلاكيسيت_باجينج_كومبار_توبليس` | `sqlakeyset.paging.compare_tuples` | دالة |
| `سقلاكيسيت_باجينج_ورم_باج_فروم_روس` | `sqlakeyset.paging.orm_page_from_rows` | دالة |
| `سقلاكيسيت_باجينج_ورم_جلب_باج` | `sqlakeyset.paging.orm_get_page` | دالة |
| `سقلاكيسيت_باجينج_وهير_شرط_فور_باج` | `sqlakeyset.paging.where_condition_for_page` | دالة |
| `سقلاكيسيت_ريسولتس_باج` | `sqlakeyset.results.Page` | دالة |
| `سقلاكيسيت_ريسولتس_باج_سكالار` | `sqlakeyset.results.Page.scalar` | دالة |
| `سقلاكيسيت_ريسولتس_باج_مفاتيح` | `sqlakeyset.results.Page.keys` | دالة |
| `سقلاكيسيت_ريسولتس_باج_واحد` | `sqlakeyset.results.Page.one` | دالة |
| `سقلاكيسيت_ريسولتس_باجينج` | `sqlakeyset.results.Paging` | دالة |
| `سقلاكيسيت_ريسولتس_باجينج_بوكمارك_عناصر` | `sqlakeyset.results.Paging.bookmark_items` | دالة |
| `سقلاكيسيت_ريسولتس_باجينج_جلب_بوكمارك_عند` | `sqlakeyset.results.Paging.get_bookmark_at` | دالة |
| `سقلاكيسيت_ريسولتس_باجينج_جلب_ماركير_عند` | `sqlakeyset.results.Paging.get_marker_at` | دالة |
| `سقلاكيسيت_ريسولتس_باجينج_عناصر` | `sqlakeyset.results.Paging.items` | دالة |
| `سقلاكيسيت_ريسولتس_سيرياليز_بوكمارك` | `sqlakeyset.results.serialize_bookmark` | دالة |
| `سقلاكيسيت_ريسولتس_كوستوم_بوكمارك_نوع` | `sqlakeyset.results.custom_bookmark_type` | دالة |
| `سقلاكيسيت_ريسولتس_ونسيرياليز_بوكمارك` | `sqlakeyset.results.unserialize_bookmark` | دالة |
| `سقلاكيسيت_سقلا_20_ترونكاتيد_رو` | `sqlakeyset.sqla20.TruncatedRow` | دالة |
| `سقلاكيسيت_سقلا_20_ترونكاتيد_رو_مفاتيح` | `sqlakeyset.sqla20.TruncatedRow.keys` | دالة |
| `سقلاكيسيت_سقلا_20_جمّع_حسب_كلاوسيس` | `sqlakeyset.sqla20.group_by_clauses` | دالة |
| `سقلاكيسيت_سقلا_20_كور_كويرك_رو` | `sqlakeyset.sqla20.core_coerce_row` | دالة |
| `سقلاكيسيت_سقلا_20_كور_نتيجة_نوع` | `sqlakeyset.sqla20.core_result_type` | دالة |
| `سقلاكيسيت_سقلا_20_نتيجة_مفاتيح` | `sqlakeyset.sqla20.result_keys` | دالة |
| `سقلاكيسيت_سقلا_20_وردير_حسب_كلاوسيس` | `sqlakeyset.sqla20.order_by_clauses` | دالة |
| `سقلاكيسيت_سقلا_20_ورم_إلى_سيليكتابل` | `sqlakeyset.sqla20.orm_to_selectable` | دالة |
| `سقلاكيسيت_سقلا_20_ورم_كويرك_رو` | `sqlakeyset.sqla20.orm_coerce_row` | دالة |
| `سقلاكيسيت_سقلا_20_ورم_كويري_مفاتيح` | `sqlakeyset.sqla20.orm_query_keys` | دالة |
| `سقلاكيسيت_سقلا_20_ورم_نتيجة_نوع` | `sqlakeyset.sqla20.orm_result_type` | دالة |
| `سقلاكيسيت_سقلا_جلب_بيند` | `sqlakeyset.sqla.get_bind` | دالة |
| `سقلاكيسيت_سقلا_جلب_سيسيون` | `sqlakeyset.sqla.get_session` | دالة |
| `سقلاكيسيت_سيريال_سيريال_باج_سيرياليزاتيون_خطأ` | `sqlakeyset.serial.serial.PageSerializationError` | دالة |
| `سقلاكيسيت_سيريال_سيريال_باد_بوكمارك` | `sqlakeyset.serial.serial.BadBookmark` | دالة |
| `سقلاكيسيت_سيريال_سيريال_بارسيدات` | `sqlakeyset.serial.serial.parsedate` | دالة |
| `سقلاكيسيت_سيريال_سيريال_بينديكود` | `sqlakeyset.serial.serial.bindecode` | دالة |
| `سقلاكيسيت_سيريال_سيريال_بينينكود` | `sqlakeyset.serial.serial.binencode` | دالة |
| `سقلاكيسيت_سيريال_سيريال_ديسيرياليز_صحيح` | `sqlakeyset.serial.serial.deserialize_int` | دالة |
| `سقلاكيسيت_سيريال_سيريال_سيريال` | `sqlakeyset.serial.serial.Serial` | دالة |
| `سقلاكيسيت_سيريال_سيريال_سيريال_اربط` | `sqlakeyset.serial.serial.Serial.join` | دالة |
| `سقلاكيسيت_سيريال_سيريال_سيريال_جلب_سيرياليزير` | `sqlakeyset.serial.serial.Serial.get_serializer` | دالة |
| `سقلاكيسيت_سيريال_سيريال_سيريال_ريجيستير_نوع` | `sqlakeyset.serial.serial.Serial.register_type` | دالة |
| `سقلاكيسيت_سيريال_سيريال_سيريال_سيرياليز_قيم` | `sqlakeyset.serial.serial.Serial.serialize_values` | دالة |
| `سقلاكيسيت_سيريال_سيريال_سيريال_سيرياليز_قيمة` | `sqlakeyset.serial.serial.Serial.serialize_value` | دالة |
| `سقلاكيسيت_سيريال_سيريال_سيريال_قسّم` | `sqlakeyset.serial.serial.Serial.split` | دالة |
| `سقلاكيسيت_سيريال_سيريال_سيريال_ونسيرياليز_قيم` | `sqlakeyset.serial.serial.Serial.unserialize_values` | دالة |
| `سقلاكيسيت_سيريال_سيريال_سيريال_ونسيرياليز_قيمة` | `sqlakeyset.serial.serial.Serial.unserialize_value` | دالة |
| `سقلاكيسيت_سيريال_سيريال_كونفيجوراتيون_خطأ` | `sqlakeyset.serial.serial.ConfigurationError` | دالة |
| `سقلاكيسيت_سيريال_سيريال_نوت_A_بويلتين` | `sqlakeyset.serial.serial.NotABuiltin` | دالة |
| `سقلاكيسيت_سيريال_سيريال_ونريجيستيريد_نوع` | `sqlakeyset.serial.serial.UnregisteredType` | دالة |
| `سقلاكيسيت_سيريال_سيريال_ونيسكاب` | `sqlakeyset.serial.serial.unescape` | دالة |
| `سقلاكيسيت_سيريال_سيريال_يسكاب` | `sqlakeyset.serial.serial.escape` | دالة |
| `سقلاكيسيت_سيريال_سيريال_ينفاليد_باج` | `sqlakeyset.serial.serial.InvalidPage` | دالة |
| `سقلاكيسيت_سيريال_سيريال_ينفيرت_بويلتين` | `sqlakeyset.serial.serial.invert_builtin` | دالة |
| `سقلاكيسيت_كولومنس_OC` | `sqlakeyset.columns.OC` | دالة |
| `سقلاكيسيت_كولومنس_OC_زوج_فور_كومباريسون` | `sqlakeyset.columns.OC.pair_for_comparison` | دالة |
| `سقلاكيسيت_كولومنس_ابينديد_كولومن` | `sqlakeyset.columns.AppendedColumn` | دالة |
| `سقلاكيسيت_كولومنس_ابينديد_كولومن_جلب_فروم_رو` | `sqlakeyset.columns.AppendedColumn.get_from_row` | دالة |
| `سقلاكيسيت_كولومنس_اتريبوت_كولومن` | `sqlakeyset.columns.AttributeColumn` | دالة |
| `سقلاكيسيت_كولومنس_اتريبوت_كولومن_جلب_فروم_رو` | `sqlakeyset.columns.AttributeColumn.get_from_row` | دالة |
| `سقلاكيسيت_كولومنس_بارس_وب_كلاوس` | `sqlakeyset.columns.parse_ob_clause` | دالة |
| `سقلاكيسيت_كولومنس_جد_وردير_مفتاح` | `sqlakeyset.columns.find_order_key` | دالة |
| `سقلاكيسيت_كولومنس_ديريف_وردير_مفتاح` | `sqlakeyset.columns.derive_order_key` | دالة |
| `سقلاكيسيت_كولومنس_ديريكت_كولومن` | `sqlakeyset.columns.DirectColumn` | دالة |
| `سقلاكيسيت_كولومنس_ديريكت_كولومن_جلب_فروم_رو` | `sqlakeyset.columns.DirectColumn.get_from_row` | دالة |
| `سقلاكيسيت_كولومنس_ستريب_لابيلس` | `sqlakeyset.columns.strip_labels` | دالة |
| `سقلاكيسيت_كولومنس_مابيد_وردير_كولومن` | `sqlakeyset.columns.MappedOrderColumn` | دالة |
| `سقلاكيسيت_كولومنس_مابيد_وردير_كولومن_جلب_فروم_رو` | `sqlakeyset.columns.MappedOrderColumn.get_from_row` | دالة |
| `سقلاكيسيت_اسينسيو_PER_PAGE_افتراضي` | `sqlakeyset.asyncio.PER_PAGE_DEFAULT` | ثابت |
| `سقلاكيسيت_باجينج_PER_PAGE_افتراضي` | `sqlakeyset.paging.PER_PAGE_DEFAULT` | ثابت |
| `سقلاكيسيت_سقلا_20_ORDER_COL_بريفيكس` | `sqlakeyset.sqla20.ORDER_COL_PREFIX` | ثابت |
| `سقلاكيسيت_سقلا_TYPE_تشيكينج` | `sqlakeyset.sqla.TYPE_CHECKING` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_DATE` | `sqlakeyset.serial.serial.DATE` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_FALSE` | `sqlakeyset.serial.serial.FALSE` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_FLOAT` | `sqlakeyset.serial.serial.FLOAT` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_NONE` | `sqlakeyset.serial.serial.NONE` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_TIME` | `sqlakeyset.serial.serial.TIME` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_TRUE` | `sqlakeyset.serial.serial.TRUE` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_UUID` | `sqlakeyset.serial.serial.UUID` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_بيناري` | `sqlakeyset.serial.serial.BINARY` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_تاريخ_ووقت` | `sqlakeyset.serial.serial.DATETIME` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_ديسيمال` | `sqlakeyset.serial.serial.DECIMAL` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_نص` | `sqlakeyset.serial.serial.STRING` | ثابت |
| `سقلاكيسيت_سيريال_سيريال_ينتيجير` | `sqlakeyset.serial.serial.INTEGER` | ثابت |
| `سقلاكيسيت_كولومنس_ORDER_COL_بريفيكس` | `sqlakeyset.columns.ORDER_COL_PREFIX` | ثابت |
| `سقلاكيسيت_كونستانتس_ORDER_COL_بريفيكس` | `sqlakeyset.constants.ORDER_COL_PREFIX` | ثابت |
