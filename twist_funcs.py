"""مولّد تلقائياً — مكتبة twist لـ APL.

مكتبة twist للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية twist، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TWIST_FUNCS = {
    "تويست_باتشينج_باتش_سيرفير": "twist.batching.BatchServer",
    "تويست_باتشينج_باتش_سيرفير_أغلق": "twist.batching.BatchServer.close",
    "تويست_باتشينج_باتش_سيرفير_إحصاءات": "twist.batching.BatchServer.stats",
    "تويست_باتشينج_باتش_سيرفير_بدء": "twist.batching.BatchServer.start",
    "تويست_باتشينج_باتش_سيرفير_بيند": "twist.batching.BatchServer.bind",
    "تويست_باتشينج_باتشير": "twist.batching.batcher",
    "تويست_باكليب_باك": "twist.packlib.pack",
    "تويست_باكليب_تري_سطّح": "twist.packlib.tree_flatten",
    "تويست_باكليب_تري_طبّق": "twist.packlib.tree_map",
    "تويست_باكليب_تري_ونفلاتين": "twist.packlib.tree_unflatten",
    "تويست_باكليب_تري_يكوالس": "twist.packlib.tree_equals",
    "تويست_باكليب_ونباك": "twist.packlib.unpack",
    "تويست_بروسيس_بروسيس": "twist.process.Process",
    "تويست_بروسيس_بروسيس_اربط": "twist.process.Process.join",
    "تويست_بروسيس_بروسيس_بدء": "twist.process.Process.start",
    "تويست_بروسيس_بروسيس_كيل": "twist.process.Process.kill",
    "تويست_بوفيرس_ريكف_بوفير": "twist.buffers.RecvBuffer",
    "تويست_بوفيرس_ريكف_بوفير_دون": "twist.buffers.RecvBuffer.done",
    "تويست_بوفيرس_ريكف_بوفير_ريكف": "twist.buffers.RecvBuffer.recv",
    "تويست_بوفيرس_ريكف_بوفير_نتيجة": "twist.buffers.RecvBuffer.result",
    "تويست_بوفيرس_سيند_بوفير": "twist.buffers.SendBuffer",
    "تويست_بوفيرس_سيند_بوفير_دون": "twist.buffers.SendBuffer.done",
    "تويست_بوفيرس_سيند_بوفير_ريسيت": "twist.buffers.SendBuffer.reset",
    "تويست_بوفيرس_سيند_بوفير_سيند": "twist.buffers.SendBuffer.send",
    "تويست_بوليب_ثريد_بول": "twist.poollib.ThreadPool",
    "تويست_بوليب_ثريد_بول_أغلق": "twist.poollib.ThreadPool.close",
    "تويست_بوليب_ثريد_بول_سوبميت": "twist.poollib.ThreadPool.submit",
    "تويست_ثريد_ثريد": "twist.thread.Thread",
    "تويست_ثريد_ثريد_اربط": "twist.thread.Thread.join",
    "تويست_ثريد_ثريد_بدء": "twist.thread.Thread.start",
    "تويست_ثريد_ثريد_كيل": "twist.thread.Thread.kill",
    "تويست_سيرفير_سوكيت_خيارات": "twist.server_socket.Options",
    "تويست_سيرفير_سوكيت_سيرفير_سوكيت": "twist.server_socket.ServerSocket",
    "تويست_سيرفير_سوكيت_سيرفير_سوكيت_أغلق": "twist.server_socket.ServerSocket.close",
    "تويست_سيرفير_سوكيت_سيرفير_سوكيت_ريكف": "twist.server_socket.ServerSocket.recv",
    "تويست_سيرفير_سوكيت_سيرفير_سوكيت_سيند": "twist.server_socket.ServerSocket.send",
    "تويست_سيرفير_سوكيت_سيرفير_سوكيت_شوتدون": "twist.server_socket.ServerSocket.shutdown",
    "تويست_سيرفير_سوكيت_كونيكتيون": "twist.server_socket.Connection",
    "تويست_سيرفير_سوكيت_كونيكتيون_فيلينو": "twist.server_socket.Connection.fileno",
    "تويست_سيرفير_سيرفير": "twist.server.Server",
    "تويست_سيرفير_سيرفير_أغلق": "twist.server.Server.close",
    "تويست_سيرفير_سيرفير_إحصاءات": "twist.server.Server.stats",
    "تويست_سيرفير_سيرفير_بدء": "twist.server.Server.start",
    "تويست_سيرفير_سيرفير_بيند": "twist.server.Server.bind",
    "تويست_شاري_شاريد_اري": "twist.sharray.SharedArray",
    "تويست_شاري_شاريد_اري_أغلق": "twist.sharray.SharedArray.close",
    "تويست_شاري_شاريد_اري_نتيجة": "twist.sharray.SharedArray.result",
    "تويست_كلينت_سوكيت_خيارات": "twist.client_socket.Options",
    "تويست_كلينت_سوكيت_ديسكونيكتيد": "twist.client_socket.Disconnected",
    "تويست_كلينت_سوكيت_كلينت_سوكيت": "twist.client_socket.ClientSocket",
    "تويست_كلينت_سوكيت_كلينت_سوكيت_أغلق": "twist.client_socket.ClientSocket.close",
    "تويست_كلينت_سوكيت_كلينت_سوكيت_بدء": "twist.client_socket.ClientSocket.start",
    "تويست_كلينت_سوكيت_كلينت_سوكيت_ريكف": "twist.client_socket.ClientSocket.recv",
    "تويست_كلينت_سوكيت_كلينت_سوكيت_ريكوير_كونيكتيون": "twist.client_socket.ClientSocket.require_connection",
    "تويست_كلينت_سوكيت_كلينت_سوكيت_سيند": "twist.client_socket.ClientSocket.send",
    "تويست_كلينت_سوكيت_كلينت_سوكيت_كونيكت": "twist.client_socket.ClientSocket.connect",
    "تويست_كلينت_فوتور": "twist.client.Future",
    "تويست_كلينت_فوتور_انتظار": "twist.client.Future.wait",
    "تويست_كلينت_فوتور_دون": "twist.client.Future.done",
    "تويست_كلينت_فوتور_ضبط_خطأ": "twist.client.Future.set_error",
    "تويست_كلينت_فوتور_ضبط_نتيجة": "twist.client.Future.set_result",
    "تويست_كلينت_فوتور_نتيجة": "twist.client.Future.result",
    "تويست_كلينت_كلينت": "twist.client.Client",
    "تويست_كلينت_كلينت_أغلق": "twist.client.Client.close",
    "تويست_كلينت_كلينت_إحصاءات": "twist.client.Client.stats",
    "تويست_كلينت_كلينت_استدعاء": "twist.client.Client.call",
    "تويست_كلينت_كلينت_كونيكت": "twist.client.Client.connect",
    "تويست_كونتيكستليب_ريسيت": "twist.contextlib.reset",
    "تويست_كونتيكستليب_سيتوب": "twist.contextlib.setup",
    "تويست_كونتيكستليب_كونتيكست": "twist.contextlib.Context",
    "تويست_كونتيكستليب_كونتيكست_أضف_وركير": "twist.contextlib.Context.add_worker",
    "تويست_كونتيكستليب_كونتيكست_أغلق": "twist.contextlib.Context.close",
    "تويست_كونتيكستليب_كونتيكست_برينت": "twist.contextlib.Context.print",
    "تويست_كونتيكستليب_كونتيكست_تشيلدرين": "twist.contextlib.Context.children",
    "تويست_كونتيكستليب_كونتيكست_خطأ": "twist.contextlib.Context.error",
    "تويست_كونتيكستليب_كونتيكست_خيارات": "twist.contextlib.Context.options",
    "تويست_كونتيكستليب_كونتيكست_سيتوب": "twist.contextlib.Context.setup",
    "تويست_كونتيكستليب_كونتيكست_شوتدون": "twist.contextlib.Context.shutdown",
    "تويست_كونتيكستليب_كونتيكست_ينيتفن": "twist.contextlib.Context.initfn",
    "تويست_كونتيكستليب_ينيتفن": "twist.contextlib.initfn",
    "تويست_وتيلس_بروك_اليف": "twist.utils.proc_alive",
    "تويست_وتيلس_ستيل": "twist.utils.style",
    "تويست_وتيلس_شغّل": "twist.utils.run",
    "تويست_وتيلس_فري_بورت": "twist.utils.free_port",
    "تويست_وتيلس_كيل_بروك": "twist.utils.kill_proc",
    "تويست_وتيلس_كيل_ثريد": "twist.utils.kill_thread",
}

TWIST_CONSTS = {
}

IMPORT_MODULES = ['twist', 'twist.batching', 'twist.buffers', 'twist.client', 'twist.client_socket', 'twist.contextlib', 'twist.packlib', 'twist.poollib', 'twist.process', 'twist.server', 'twist.server_socket', 'twist.sharray', 'twist.thread', 'twist.utils']
IMPORT_CHECK = r"(?<![\w.])(?:twist)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TWIST_HELP = [
    "# twist - مكتبة twist للغة APL",
]

_TWIST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _twist_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TWIST_CONSTS:
        return TWIST_CONSTS[word]
    if word in TWIST_FUNCS:
        return TWIST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TWIST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TWIST_TOKEN.sub(_twist_replace, text)
