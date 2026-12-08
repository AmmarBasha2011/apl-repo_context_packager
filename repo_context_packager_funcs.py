"""مولّد تلقائياً — مكتبة repo_context_packager لـ APL.

مكتبة repo_context_packager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية repo_context_packager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REPO_CONTEXT_PACKAGER_FUNCS = {
    "ريبو_كونتيكست_باكاجير_ارج_بارسير_ارج_بارسير": "repo_context_packager.arg_parser.ArgParser",
    "ريبو_كونتيكست_باكاجير_ارج_بارسير_ارج_بارسير_جلب_ارجس": "repo_context_packager.arg_parser.ArgParser.get_args",
    "ريبو_كونتيكست_باكاجير_ارج_بارسير_ارج_بارسير_حمّل_إعداد": "repo_context_packager.arg_parser.ArgParser.load_config",
    "ريبو_كونتيكست_باكاجير_كونتينت_وريتير_كونتينت_وريتير": "repo_context_packager.content_writer.ContentWriter",
    "ريبو_كونتيكست_باكاجير_كونتينت_وريتير_كونتينت_وريتير_افتح_ملف": "repo_context_packager.content_writer.ContentWriter.open_file",
    "ريبو_كونتيكست_باكاجير_كونتينت_وريتير_كونتينت_وريتير_اكتب_جيت_معلومات": "repo_context_packager.content_writer.ContentWriter.write_git_info",
    "ريبو_كونتيكست_باكاجير_كونتينت_وريتير_كونتينت_وريتير_اكتب_ريسينت_تشانجيس_سوماري": "repo_context_packager.content_writer.ContentWriter.write_recent_changes_summary",
    "ريبو_كونتيكست_باكاجير_كونتينت_وريتير_كونتينت_وريتير_اكتب_ستروكت_تري": "repo_context_packager.content_writer.ContentWriter.write_struct_tree",
    "ريبو_كونتيكست_باكاجير_كونتينت_وريتير_كونتينت_وريتير_اكتب_سوماري": "repo_context_packager.content_writer.ContentWriter.write_summary",
    "ريبو_كونتيكست_باكاجير_كونتينت_وريتير_كونتينت_وريتير_اكتب_ملف_كونتينتس": "repo_context_packager.content_writer.ContentWriter.write_file_contents",
    "ريبو_كونتيكست_باكاجير_كونتينت_وريتير_كونتينت_وريتير_اكتب_ملف_لوكاتيون": "repo_context_packager.content_writer.ContentWriter.write_file_location",
    "ريبو_كونتيكست_باكاجير_كونتينت_وريتير_كونتينت_وريتير_هل_ريسينتلي_موديفيد": "repo_context_packager.content_writer.ContentWriter.is_recently_modified",
    "ريبو_كونتيكست_باكاجير_وتيل_تشيك_مسار_هل_دير": "repo_context_packager.util.check_path_is_dir",
    "ريبو_كونتيكست_باكاجير_وتيل_تشيك_يكستس_إلى_تضمين": "repo_context_packager.util.check_exts_to_include",
}

REPO_CONTEXT_PACKAGER_CONSTS = {
}

IMPORT_MODULES = ['repo_context_packager', 'repo_context_packager.arg_parser', 'repo_context_packager.content_writer', 'repo_context_packager.util']
IMPORT_CHECK = r"(?<![\w.])(?:repo_context_packager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REPO_CONTEXT_PACKAGER_HELP = [
    "# repo_context_packager - مكتبة repo_context_packager للغة APL",
]

_REPO_CONTEXT_PACKAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _repo_context_packager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REPO_CONTEXT_PACKAGER_CONSTS:
        return REPO_CONTEXT_PACKAGER_CONSTS[word]
    if word in REPO_CONTEXT_PACKAGER_FUNCS:
        return REPO_CONTEXT_PACKAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REPO_CONTEXT_PACKAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REPO_CONTEXT_PACKAGER_TOKEN.sub(_repo_context_packager_replace, text)
