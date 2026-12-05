"""مولّد تلقائياً — مكتبة ascii_magic لـ APL.

مكتبة ascii_magic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ascii_magic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASCII_MAGIC_FUNCS = {
    "اسي_ماجيك_اسي_ارت_اسي_ارت": "ascii_magic.ascii_art.AsciiArt",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_إلى_اسي": "ascii_magic.ascii_art.AsciiArt.to_ascii",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_إلى_تشاراكتير_قائمة": "ascii_magic.ascii_art.AsciiArt.to_character_list",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_إلى_تيرمينال": "ascii_magic.ascii_art.AsciiArt.to_terminal",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_إلى_ملف": "ascii_magic.ascii_art.AsciiArt.to_file",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_إلى_هتمل": "ascii_magic.ascii_art.AsciiArt.to_html",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_إلى_هتمل_ملف": "ascii_magic.ascii_art.AsciiArt.to_html_file",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_إلى_يماج_ملف": "ascii_magic.ascii_art.AsciiArt.to_image_file",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_برينت_باليت": "ascii_magic.ascii_art.AsciiArt.print_palette",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_جلب_بريغتنيس_قيمة": "ascii_magic.ascii_art.AsciiArt.get_brightness_value",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_جلب_تشاركود": "ascii_magic.ascii_art.AsciiArt.get_charcode",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_جلب_كولور_بيانات": "ascii_magic.ascii_art.AsciiArt.get_color_data",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_فروم_بيلو_يماج": "ascii_magic.ascii_art.AsciiArt.from_pillow_image",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_فروم_جيميني": "ascii_magic.ascii_art.AsciiArt.from_gemini",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_فروم_سوارموي": "ascii_magic.ascii_art.AsciiArt.from_swarmui",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_فروم_كليبورد": "ascii_magic.ascii_art.AsciiArt.from_clipboard",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_فروم_ورل": "ascii_magic.ascii_art.AsciiArt.from_url",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_فروم_يماج": "ascii_magic.ascii_art.AsciiArt.from_image",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_ك": "ascii_magic.ascii_art.AsciiArt.cc",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_كولور_إلى_هيكس": "ascii_magic.ascii_art.AsciiArt.color_to_hex",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_كويك_تيست": "ascii_magic.ascii_art.AsciiArt.quick_test",
    "اسي_ماجيك_اسي_ارت_اسي_ارت_ل_2_أدنى": "ascii_magic.ascii_art.AsciiArt.l2_min",
    "اسي_ماجيك_اسي_ارت_فونت_اسي_ارت_فونت": "ascii_magic.ascii_art_font.AsciiArtFont",
    "اسي_ماجيك_اسي_ارت_فونت_اسي_ارت_فونت_جلب_حرف_حجم": "ascii_magic.ascii_art_font.AsciiArtFont.get_char_size",
    "اسي_ماجيك_اسي_ارت_فونت_اسي_ارت_فونت_جلب_راتيو": "ascii_magic.ascii_art_font.AsciiArtFont.get_ratio",
    "اسي_ماجيك_اسي_ارت_فونت_اسي_ارت_فونت_جلب_فونت": "ascii_magic.ascii_art_font.AsciiArtFont.get_font",
    "اسي_ماجيك_فونكتيونس_فروم_بيلو_يماج": "ascii_magic.functions.from_pillow_image",
    "اسي_ماجيك_فونكتيونس_فروم_جيميني": "ascii_magic.functions.from_gemini",
    "اسي_ماجيك_فونكتيونس_فروم_سوارموي": "ascii_magic.functions.from_swarmui",
    "اسي_ماجيك_فونكتيونس_فروم_كليبورد": "ascii_magic.functions.from_clipboard",
    "اسي_ماجيك_فونكتيونس_فروم_ورل": "ascii_magic.functions.from_url",
    "اسي_ماجيك_فونكتيونس_فروم_يماج": "ascii_magic.functions.from_image",
    "اسي_ماجيك_فونكتيونس_كويك_تيست": "ascii_magic.functions.quick_test",
    "اسي_ماجيك_كولور_بيانات_كولور_بيانات": "ascii_magic.color_data.ColorData",
    "اسي_ماجيك_كونستانتس_باك": "ascii_magic.constants.Back",
    "اسي_ماجيك_كونستانتس_فرونت": "ascii_magic.constants.Front",
    "اسي_ماجيك_كونستانتس_موديس": "ascii_magic.constants.Modes",
}

ASCII_MAGIC_CONSTS = {
    "اسي_ماجيك_CHARS_BY_دينسيتي": "ascii_magic.CHARS_BY_DENSITY",
    "اسي_ماجيك_اسي_ارت_CHARS_BY_دينسيتي": "ascii_magic.ascii_art.CHARS_BY_DENSITY",
    "اسي_ماجيك_اسي_ارت_افتراضي_جيميني_MODEL": "ascii_magic.ascii_art.DEFAULT_GEMINI_MODEL",
    "اسي_ماجيك_اسي_ارت_افتراضي_ستيليس": "ascii_magic.ascii_art.DEFAULT_STYLES",
    "اسي_ماجيك_اسي_ارت_بيلو_فيرسيون": "ascii_magic.ascii_art.PILLOW_VERSION",
    "اسي_ماجيك_اسي_ارت_ريسامبلينج_ميثود": "ascii_magic.ascii_art.RESAMPLING_METHOD",
    "اسي_ماجيك_اسي_ارت_فونت_اسي_ارت_فونت_FONT_SIZE": "ascii_magic.ascii_art_font.AsciiArtFont.FONT_SIZE",
    "اسي_ماجيك_افتراضي_جيميني_MODEL": "ascii_magic.DEFAULT_GEMINI_MODEL",
    "اسي_ماجيك_فونكتيونس_افتراضي_جيميني_MODEL": "ascii_magic.functions.DEFAULT_GEMINI_MODEL",
    "اسي_ماجيك_كونستانتس_CHARS_BY_دينسيتي": "ascii_magic.constants.CHARS_BY_DENSITY",
    "اسي_ماجيك_كونستانتس_افتراضي_جيميني_MODEL": "ascii_magic.constants.DEFAULT_GEMINI_MODEL",
    "اسي_ماجيك_كونستانتس_افتراضي_ستيليس": "ascii_magic.constants.DEFAULT_STYLES",
    "اسي_ماجيك_كونستانتس_بيلو_فيرسيون": "ascii_magic.constants.PILLOW_VERSION",
    "اسي_ماجيك_كونستانتس_ريسامبلينج_ميثود": "ascii_magic.constants.RESAMPLING_METHOD",
}

IMPORT_MODULES = ['ascii_magic', 'ascii_magic.ascii_art', 'ascii_magic.ascii_art_font', 'ascii_magic.color_data', 'ascii_magic.constants', 'ascii_magic.functions']
IMPORT_CHECK = r"(?<![\w.])(?:ascii_magic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASCII_MAGIC_HELP = [
    "# ascii_magic - مكتبة ascii_magic للغة APL",
]

_ASCII_MAGIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ascii_magic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASCII_MAGIC_CONSTS:
        return ASCII_MAGIC_CONSTS[word]
    if word in ASCII_MAGIC_FUNCS:
        return ASCII_MAGIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASCII_MAGIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASCII_MAGIC_TOKEN.sub(_ascii_magic_replace, text)
