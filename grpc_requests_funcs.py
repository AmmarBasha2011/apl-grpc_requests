"""مولّد تلقائياً — مكتبة grpc_requests لـ APL.

مكتبة grpc_requests للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية grpc_requests، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRPC_REQUESTS_FUNCS = {
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت": "grpc_requests.client.BaseGrpcClient",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_تدفق_تدفق": "grpc_requests.client.BaseGrpcClient.stream_stream",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_تدفق_وناري": "grpc_requests.client.BaseGrpcClient.stream_unary",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_تشيك_ميثود_افيلابل": "grpc_requests.client.BaseGrpcClient.check_method_available",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_جلب_سيرفيك_ديسكريبتور": "grpc_requests.client.BaseGrpcClient.get_service_descriptor",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_جلب_ميثود_ديسكريبتور": "grpc_requests.client.BaseGrpcClient.get_method_descriptor",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_جلب_ميثود_ميتا": "grpc_requests.client.BaseGrpcClient.get_method_meta",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_جلب_ميثودس_ميتا": "grpc_requests.client.BaseGrpcClient.get_methods_meta",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_ديسكريب_ريسبونس": "grpc_requests.client.BaseGrpcClient.describe_response",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_ديسكريب_ريكويست": "grpc_requests.client.BaseGrpcClient.describe_request",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_ريجيستير_سيرفيك": "grpc_requests.client.BaseGrpcClient.register_service",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_ريجيستير_كل_سيرفيك": "grpc_requests.client.BaseGrpcClient.register_all_service",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_ريكويست": "grpc_requests.client.BaseGrpcClient.request",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_سيرفيك": "grpc_requests.client.BaseGrpcClient.service",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_ماك_هاندلير_ارجومينت": "grpc_requests.client.BaseGrpcClient.make_handler_argument",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_وناري_تدفق": "grpc_requests.client.BaseGrpcClient.unary_stream",
    "جربك_ريكويستس_كلينت_أساس_جربك_كلينت_وناري_وناري": "grpc_requests.client.BaseGrpcClient.unary_unary",
    "جربك_ريكويستس_كلينت_أساس_كلينت": "grpc_requests.client.BaseClient",
    "جربك_ريكويستس_كلينت_أساس_كلينت_جلب_حسب_يندبوينت": "grpc_requests.client.BaseClient.get_by_endpoint",
    "جربك_ريكويستس_كلينت_جلب_حسب_يندبوينت": "grpc_requests.client.get_by_endpoint",
    "جربك_ريكويستس_كلينت_جلب_ميتاداتا": "grpc_requests.client.get_metadata",
    "جربك_ريكويستس_كلينت_ديسكريبتور_يمبورت": "grpc_requests.client.DescriptorImport",
    "جربك_ريكويستس_كلينت_ريسيت_مخزّن_كلينت": "grpc_requests.client.reset_cached_client",
    "جربك_ريكويستس_كلينت_ريفليكتيون_ريكويست": "grpc_requests.client.reflection_request",
    "جربك_ريكويستس_كلينت_ريفليكتيون_كلينت": "grpc_requests.client.ReflectionClient",
    "جربك_ريكويستس_كلينت_ريفليكتيون_كلينت_جلب_ملف_ديسكريبتورس_حسب_اسم": "grpc_requests.client.ReflectionClient.get_file_descriptors_by_name",
    "جربك_ريكويستس_كلينت_ريفليكتيون_كلينت_جلب_ملف_ديسكريبتورس_حسب_سيمبول": "grpc_requests.client.ReflectionClient.get_file_descriptors_by_symbol",
    "جربك_ريكويستس_كلينت_ريفليكتيون_كلينت_ريجيستير_سيرفيك": "grpc_requests.client.ReflectionClient.register_service",
    "جربك_ريكويستس_كلينت_ريفليكتيون_كلينت_ريجيستير_ملف_ديسكريبتورس": "grpc_requests.client.ReflectionClient.register_file_descriptors",
    "جربك_ريكويستس_كلينت_ستوب_كلينت": "grpc_requests.client.StubClient",
    "جربك_ريكويستس_كلينت_سيرفيك_كلينت": "grpc_requests.client.ServiceClient",
    "جربك_ريكويستس_كلينت_كريدينتيالس_معلومات": "grpc_requests.client.CredentialsInfo",
    "جربك_ريكويستس_كلينت_كوستوم_ارجومينت_بارسيرس": "grpc_requests.client.CustomArgumentParsers",
    "جربك_ريكويستس_كلينت_كوستوم_ارجومينت_بارسيرس_بارس_تدفق_ريسبونسيس": "grpc_requests.client.CustomArgumentParsers.parse_stream_responses",
    "جربك_ريكويستس_كلينت_كوستوم_ارجومينت_بارسيرس_بارس_تدفق_ريكويستس": "grpc_requests.client.CustomArgumentParsers.parse_stream_requests",
    "جربك_ريكويستس_كلينت_كوستوم_ارجومينت_بارسيرس_بارس_ريسبونس": "grpc_requests.client.CustomArgumentParsers.parse_response",
    "جربك_ريكويستس_كلينت_كوستوم_ارجومينت_بارسيرس_بارس_ريكويست_بيانات": "grpc_requests.client.CustomArgumentParsers.parse_request_data",
    "جربك_ريكويستس_كلينت_ماك_ريكويست": "grpc_requests.client.make_request",
    "جربك_ريكويستس_كلينت_ميثود_ميتا_بيانات": "grpc_requests.client.MethodMetaData",
    "جربك_ريكويستس_كلينت_ميثود_نوع": "grpc_requests.client.MethodType",
    "جربك_ريكويستس_كلينت_ميساج_بارسيرس": "grpc_requests.client.MessageParsers",
    "جربك_ريكويستس_كلينت_ميساج_بارسيرس_بارس_تدفق_ريسبونسيس": "grpc_requests.client.MessageParsers.parse_stream_responses",
    "جربك_ريكويستس_كلينت_ميساج_بارسيرس_بارس_تدفق_ريكويستس": "grpc_requests.client.MessageParsers.parse_stream_requests",
    "جربك_ريكويستس_كلينت_ميساج_بارسيرس_بارس_ريسبونس": "grpc_requests.client.MessageParsers.parse_response",
    "جربك_ريكويستس_كلينت_ميساج_بارسيرس_بارس_ريكويست_بيانات": "grpc_requests.client.MessageParsers.parse_request_data",
    "جربك_ريكويستس_كلينت_ميساج_بارسيرس_بروتوكول": "grpc_requests.client.MessageParsersProtocol",
    "جربك_ريكويستس_كلينت_ميساج_بارسيرس_بروتوكول_بارس_تدفق_ريسبونسيس": "grpc_requests.client.MessageParsersProtocol.parse_stream_responses",
    "جربك_ريكويستس_كلينت_ميساج_بارسيرس_بروتوكول_بارس_تدفق_ريكويستس": "grpc_requests.client.MessageParsersProtocol.parse_stream_requests",
    "جربك_ريكويستس_كلينت_ميساج_بارسيرس_بروتوكول_بارس_ريسبونس": "grpc_requests.client.MessageParsersProtocol.parse_response",
    "جربك_ريكويستس_كلينت_ميساج_بارسيرس_بروتوكول_بارس_ريكويست_بيانات": "grpc_requests.client.MessageParsersProtocol.parse_request_data",
    "جربك_ريكويستس_وتيلس_حمّل_بيانات": "grpc_requests.utils.load_data",
    "جربك_ريكويستس_وتيلس_ديسكريب_ديسكريبتور": "grpc_requests.utils.describe_descriptor",
    "جربك_ريكويستس_وتيلس_ديسكريب_ونيوف_ديسكريبتور": "grpc_requests.utils.describe_oneof_descriptor",
    "جربك_ريكويستس_وتيلس_ديسكريب_ينوم_ديسكريبتور": "grpc_requests.utils.describe_enum_descriptor",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت": "grpc_requests.aio.BaseAsyncGrpcClient",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_إنشاء": "grpc_requests.aio.BaseAsyncGrpcClient.create",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_تدفق_تدفق": "grpc_requests.aio.BaseAsyncGrpcClient.stream_stream",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_تدفق_وناري": "grpc_requests.aio.BaseAsyncGrpcClient.stream_unary",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_تشيك_ميثود_افيلابل": "grpc_requests.aio.BaseAsyncGrpcClient.check_method_available",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_جلب_سيرفيك_ديسكريبتور": "grpc_requests.aio.BaseAsyncGrpcClient.get_service_descriptor",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_جلب_ميثود_ديسكريبتور": "grpc_requests.aio.BaseAsyncGrpcClient.get_method_descriptor",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_جلب_ميثود_ميتا": "grpc_requests.aio.BaseAsyncGrpcClient.get_method_meta",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_جلب_ميثودس_ميتا": "grpc_requests.aio.BaseAsyncGrpcClient.get_methods_meta",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_ريجيستير_سيرفيك": "grpc_requests.aio.BaseAsyncGrpcClient.register_service",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_ريجيستير_كل_سيرفيك": "grpc_requests.aio.BaseAsyncGrpcClient.register_all_service",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_ريكويست": "grpc_requests.aio.BaseAsyncGrpcClient.request",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_سيرفيك": "grpc_requests.aio.BaseAsyncGrpcClient.service",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_سيرفيك_ناميس": "grpc_requests.aio.BaseAsyncGrpcClient.service_names",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_ماك_هاندلير_ارجومينت": "grpc_requests.aio.BaseAsyncGrpcClient.make_handler_argument",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_وناري_تدفق": "grpc_requests.aio.BaseAsyncGrpcClient.unary_stream",
    "جربك_ريكويستس_يو_أساس_اسينك_جربك_كلينت_وناري_وناري": "grpc_requests.aio.BaseAsyncGrpcClient.unary_unary",
    "جربك_ريكويستس_يو_أساس_اسينك_كلينت": "grpc_requests.aio.BaseAsyncClient",
    "جربك_ريكويستس_يو_أساس_اسينك_كلينت_جلب_حسب_يندبوينت": "grpc_requests.aio.BaseAsyncClient.get_by_endpoint",
    "جربك_ريكويستس_يو_جلب_حسب_يندبوينت": "grpc_requests.aio.get_by_endpoint",
    "جربك_ريكويستس_يو_جلب_ميتاداتا": "grpc_requests.aio.get_metadata",
    "جربك_ريكويستس_يو_ديسكريبتور_يمبورت": "grpc_requests.aio.DescriptorImport",
    "جربك_ريكويستس_يو_ريسيت_مخزّن_اسينك_كلينت": "grpc_requests.aio.reset_cached_async_client",
    "جربك_ريكويستس_يو_ريفليكتيون_اسينك_كلينت": "grpc_requests.aio.ReflectionAsyncClient",
    "جربك_ريكويستس_يو_ريفليكتيون_اسينك_كلينت_إنشاء": "grpc_requests.aio.ReflectionAsyncClient.create",
    "جربك_ريكويستس_يو_ريفليكتيون_اسينك_كلينت_جلب_ملف_ديسكريبتورس_حسب_اسم": "grpc_requests.aio.ReflectionAsyncClient.get_file_descriptors_by_name",
    "جربك_ريكويستس_يو_ريفليكتيون_اسينك_كلينت_جلب_ملف_ديسكريبتورس_حسب_سيمبول": "grpc_requests.aio.ReflectionAsyncClient.get_file_descriptors_by_symbol",
    "جربك_ريكويستس_يو_ريفليكتيون_اسينك_كلينت_ريجيستير_سيرفيك": "grpc_requests.aio.ReflectionAsyncClient.register_service",
    "جربك_ريكويستس_يو_ريفليكتيون_اسينك_كلينت_ريجيستير_ملف_ديسكريبتورس": "grpc_requests.aio.ReflectionAsyncClient.register_file_descriptors",
    "جربك_ريكويستس_يو_ريفليكتيون_ريكويست": "grpc_requests.aio.reflection_request",
    "جربك_ريكويستس_يو_ستوب_اسينك_كلينت": "grpc_requests.aio.StubAsyncClient",
    "جربك_ريكويستس_يو_سيرفيك_كلينت": "grpc_requests.aio.ServiceClient",
    "جربك_ريكويستس_يو_سيرفيك_كلينت_إنشاء": "grpc_requests.aio.ServiceClient.create",
    "جربك_ريكويستس_يو_سيرفيك_كلينت_ريجيستير": "grpc_requests.aio.ServiceClient.register",
    "جربك_ريكويستس_يو_كوستوم_ارجومينت_بارسيرس": "grpc_requests.aio.CustomArgumentParsers",
    "جربك_ريكويستس_يو_كوستوم_ارجومينت_بارسيرس_بارس_تدفق_ريسبونسيس": "grpc_requests.aio.CustomArgumentParsers.parse_stream_responses",
    "جربك_ريكويستس_يو_كوستوم_ارجومينت_بارسيرس_بارس_تدفق_ريكويستس": "grpc_requests.aio.CustomArgumentParsers.parse_stream_requests",
    "جربك_ريكويستس_يو_كوستوم_ارجومينت_بارسيرس_بارس_ريسبونس": "grpc_requests.aio.CustomArgumentParsers.parse_response",
    "جربك_ريكويستس_يو_كوستوم_ارجومينت_بارسيرس_بارس_ريكويست_بيانات": "grpc_requests.aio.CustomArgumentParsers.parse_request_data",
    "جربك_ريكويستس_يو_ماك_ريكويست": "grpc_requests.aio.make_request",
    "جربك_ريكويستس_يو_ميثود_ميتا_بيانات": "grpc_requests.aio.MethodMetaData",
    "جربك_ريكويستس_يو_ميثود_نوع": "grpc_requests.aio.MethodType",
    "جربك_ريكويستس_يو_ميساج_بارسيرس": "grpc_requests.aio.MessageParsers",
    "جربك_ريكويستس_يو_ميساج_بارسيرس_بارس_تدفق_ريسبونسيس": "grpc_requests.aio.MessageParsers.parse_stream_responses",
    "جربك_ريكويستس_يو_ميساج_بارسيرس_بارس_تدفق_ريكويستس": "grpc_requests.aio.MessageParsers.parse_stream_requests",
    "جربك_ريكويستس_يو_ميساج_بارسيرس_بارس_ريسبونس": "grpc_requests.aio.MessageParsers.parse_response",
    "جربك_ريكويستس_يو_ميساج_بارسيرس_بارس_ريكويست_بيانات": "grpc_requests.aio.MessageParsers.parse_request_data",
    "جربك_ريكويستس_يو_ميساج_بارسيرس_بروتوكول": "grpc_requests.aio.MessageParsersProtocol",
    "جربك_ريكويستس_يو_ميساج_بارسيرس_بروتوكول_بارس_تدفق_ريسبونسيس": "grpc_requests.aio.MessageParsersProtocol.parse_stream_responses",
    "جربك_ريكويستس_يو_ميساج_بارسيرس_بروتوكول_بارس_تدفق_ريكويستس": "grpc_requests.aio.MessageParsersProtocol.parse_stream_requests",
    "جربك_ريكويستس_يو_ميساج_بارسيرس_بروتوكول_بارس_ريسبونس": "grpc_requests.aio.MessageParsersProtocol.parse_response",
    "جربك_ريكويستس_يو_ميساج_بارسيرس_بروتوكول_بارس_ريكويست_بيانات": "grpc_requests.aio.MessageParsersProtocol.parse_request_data",
}

GRPC_REQUESTS_CONSTS = {
}

IMPORT_MODULES = ['grpc_requests', 'grpc_requests.aio', 'grpc_requests.client', 'grpc_requests.utils']
IMPORT_CHECK = r"(?<![\w.])(?:grpc_requests)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRPC_REQUESTS_HELP = [
    "# grpc_requests - مكتبة grpc_requests للغة APL",
]

_GRPC_REQUESTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _grpc_requests_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRPC_REQUESTS_CONSTS:
        return GRPC_REQUESTS_CONSTS[word]
    if word in GRPC_REQUESTS_FUNCS:
        return GRPC_REQUESTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRPC_REQUESTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRPC_REQUESTS_TOKEN.sub(_grpc_requests_replace, text)
