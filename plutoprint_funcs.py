"""مولّد تلقائياً — مكتبة plutoprint لـ APL.

مكتبة plutoprint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plutoprint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLUTOPRINT_FUNCS = {
    "بلوتوبرينت_PDF_كانفاس": "plutoprint.PDFCanvas",
    "بلوتوبرينت_PDF_كانفاس_إنشاء_فور_تدفق": "plutoprint.PDFCanvas.create_for_stream",
    "بلوتوبرينت_PDF_كانفاس_شو_باج": "plutoprint.PDFCanvas.show_page",
    "بلوتوبرينت_PDF_كانفاس_ضبط_حجم": "plutoprint.PDFCanvas.set_size",
    "بلوتوبرينت_PDF_كانفاس_ضبط_ميتاداتا": "plutoprint.PDFCanvas.set_metadata",
    "بلوتوبرينت_PDF_ميتاداتا": "plutoprint.PDFMetadata",
    "بلوتوبرينت_افتراضي_ريساورك_فيتشير": "plutoprint.DefaultResourceFetcher",
    "بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_سل_فيريفي_بير": "plutoprint.DefaultResourceFetcher.set_ssl_verify_peer",
    "بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_سل_فيريفي_هوست": "plutoprint.DefaultResourceFetcher.set_ssl_verify_host",
    "بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_سل_كاباث": "plutoprint.DefaultResourceFetcher.set_ssl_capath",
    "بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_سل_كينفو": "plutoprint.DefaultResourceFetcher.set_ssl_cainfo",
    "بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_هتب_أقصى_ريديريكتس": "plutoprint.DefaultResourceFetcher.set_http_max_redirects",
    "بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_هتب_فولو_ريديريكتس": "plutoprint.DefaultResourceFetcher.set_http_follow_redirects",
    "بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_هتب_مهلة": "plutoprint.DefaultResourceFetcher.set_http_timeout",
    "بلوتوبرينت_باج_حجم": "plutoprint.PageSize",
    "بلوتوبرينت_باج_حجم_بورتريت": "plutoprint.PageSize.portrait",
    "بلوتوبرينت_باج_حجم_لاندسكاب": "plutoprint.PageSize.landscape",
    "بلوتوبرينت_باج_مارجينس": "plutoprint.PageMargins",
    "بلوتوبرينت_بلوتوبوك_بويلد_معلومات": "plutoprint.plutobook_build_info",
    "بلوتوبرينت_بلوتوبوك_ضبط_فونتكونفيج_مسار": "plutoprint.plutobook_set_fontconfig_path",
    "بلوتوبرينت_بلوتوبوك_فيرسيون": "plutoprint.plutobook_version",
    "بلوتوبرينت_بلوتوبوك_فيرسيون_نص": "plutoprint.plutobook_version_string",
    "بلوتوبرينت_بوك": "plutoprint.Book",
    "بلوتوبرينت_بوك_اكتب_إلى_بدف": "plutoprint.Book.write_to_pdf",
    "بلوتوبرينت_بوك_اكتب_إلى_بدف_تدفق": "plutoprint.Book.write_to_pdf_stream",
    "بلوتوبرينت_بوك_اكتب_إلى_بنج": "plutoprint.Book.write_to_png",
    "بلوتوبرينت_بوك_اكتب_إلى_بنج_تدفق": "plutoprint.Book.write_to_png_stream",
    "بلوتوبرينت_بوك_امسح_كونتينت": "plutoprint.Book.clear_content",
    "بلوتوبرينت_بوك_جلب_باج_حجم": "plutoprint.Book.get_page_size",
    "بلوتوبرينت_بوك_جلب_باج_حجم_عند": "plutoprint.Book.get_page_size_at",
    "بلوتوبرينت_بوك_جلب_باج_عدد": "plutoprint.Book.get_page_count",
    "بلوتوبرينت_بوك_جلب_باج_مارجينس": "plutoprint.Book.get_page_margins",
    "بلوتوبرينت_بوك_جلب_دوكومينت_هيغت": "plutoprint.Book.get_document_height",
    "بلوتوبرينت_بوك_جلب_دوكومينت_ويدث": "plutoprint.Book.get_document_width",
    "بلوتوبرينت_بوك_جلب_فيوبورت_هيغت": "plutoprint.Book.get_viewport_height",
    "بلوتوبرينت_بوك_جلب_فيوبورت_ويدث": "plutoprint.Book.get_viewport_width",
    "بلوتوبرينت_بوك_جلب_ميتاداتا": "plutoprint.Book.get_metadata",
    "بلوتوبرينت_بوك_جلب_ميديا_نوع": "plutoprint.Book.get_media_type",
    "بلوتوبرينت_بوك_حمّل_بيانات": "plutoprint.Book.load_data",
    "بلوتوبرينت_بوك_حمّل_كسمل": "plutoprint.Book.load_xml",
    "بلوتوبرينت_بوك_حمّل_هتمل": "plutoprint.Book.load_html",
    "بلوتوبرينت_بوك_حمّل_ورل": "plutoprint.Book.load_url",
    "بلوتوبرينت_بوك_حمّل_يماج": "plutoprint.Book.load_image",
    "بلوتوبرينت_بوك_ريندير_باج": "plutoprint.Book.render_page",
    "بلوتوبرينت_بوك_ريندير_دوكومينت": "plutoprint.Book.render_document",
    "بلوتوبرينت_بوك_ضبط_ميتاداتا": "plutoprint.Book.set_metadata",
    "بلوتوبرينت_خطأ": "plutoprint.Error",
    "بلوتوبرينت_ريساورك_بيانات": "plutoprint.ResourceData",
    "بلوتوبرينت_ريساورك_بيانات_جلب_كونتينت": "plutoprint.ResourceData.get_content",
    "بلوتوبرينت_ريساورك_بيانات_جلب_ميم_نوع": "plutoprint.ResourceData.get_mime_type",
    "بلوتوبرينت_ريساورك_بيانات_جلب_نص_ينكودينج": "plutoprint.ResourceData.get_text_encoding",
    "بلوتوبرينت_ريساورك_فيتشير": "plutoprint.ResourceFetcher",
    "بلوتوبرينت_ريساورك_فيتشير_فيتش_ورل": "plutoprint.ResourceFetcher.fetch_url",
    "بلوتوبرينت_كانفاس": "plutoprint.Canvas",
    "بلوتوبرينت_كانفاس_امسح_سورفاك": "plutoprint.Canvas.clear_surface",
    "بلوتوبرينت_كانفاس_ترانسفورم": "plutoprint.Canvas.transform",
    "بلوتوبرينت_كانفاس_ترانسلات": "plutoprint.Canvas.translate",
    "بلوتوبرينت_كانفاس_دوّر": "plutoprint.Canvas.rotate",
    "بلوتوبرينت_كانفاس_ريستور_حالة": "plutoprint.Canvas.restore_state",
    "بلوتوبرينت_كانفاس_ريسيت_ماتريكس": "plutoprint.Canvas.reset_matrix",
    "بلوتوبرينت_كانفاس_ساف_حالة": "plutoprint.Canvas.save_state",
    "بلوتوبرينت_كانفاس_سكال": "plutoprint.Canvas.scale",
    "بلوتوبرينت_كانفاس_ضبط_ماتريكس": "plutoprint.Canvas.set_matrix",
    "بلوتوبرينت_كانفاس_فلوش": "plutoprint.Canvas.flush",
    "بلوتوبرينت_كانفاس_فينيش": "plutoprint.Canvas.finish",
    "بلوتوبرينت_كانفاس_كليب_ريكت": "plutoprint.Canvas.clip_rect",
    "بلوتوبرينت_ميديا_نوع": "plutoprint.MediaType",
    "بلوتوبرينت_يماج_فورمات": "plutoprint.ImageFormat",
    "بلوتوبرينت_يماج_كانفاس": "plutoprint.ImageCanvas",
    "بلوتوبرينت_يماج_كانفاس_إنشاء_فور_بيانات": "plutoprint.ImageCanvas.create_for_data",
    "بلوتوبرينت_يماج_كانفاس_اكتب_إلى_بنج": "plutoprint.ImageCanvas.write_to_png",
    "بلوتوبرينت_يماج_كانفاس_اكتب_إلى_بنج_تدفق": "plutoprint.ImageCanvas.write_to_png_stream",
    "بلوتوبرينت_يماج_كانفاس_جلب_بيانات": "plutoprint.ImageCanvas.get_data",
    "بلوتوبرينت_يماج_كانفاس_جلب_ستريد": "plutoprint.ImageCanvas.get_stride",
    "بلوتوبرينت_يماج_كانفاس_جلب_فورمات": "plutoprint.ImageCanvas.get_format",
    "بلوتوبرينت_يماج_كانفاس_جلب_هيغت": "plutoprint.ImageCanvas.get_height",
    "بلوتوبرينت_يماج_كانفاس_جلب_ويدث": "plutoprint.ImageCanvas.get_width",
}

PLUTOPRINT_CONSTS = {
    "بلوتوبرينت_MAX_PAGE_COUNT": "plutoprint.MAX_PAGE_COUNT",
    "بلوتوبرينت_MIN_PAGE_COUNT": "plutoprint.MIN_PAGE_COUNT",
    "بلوتوبرينت_UNITS_CM": "plutoprint.UNITS_CM",
    "بلوتوبرينت_UNITS_IN": "plutoprint.UNITS_IN",
    "بلوتوبرينت_UNITS_MM": "plutoprint.UNITS_MM",
    "بلوتوبرينت_UNITS_PC": "plutoprint.UNITS_PC",
    "بلوتوبرينت_UNITS_PT": "plutoprint.UNITS_PT",
    "بلوتوبرينت_UNITS_PX": "plutoprint.UNITS_PX",
    "بلوتوبرينت_بلوتوبوك_فيرسيون_2": "plutoprint.PLUTOBOOK_VERSION",
    "بلوتوبرينت_بلوتوبوك_فيرسيون_MAJOR": "plutoprint.PLUTOBOOK_VERSION_MAJOR",
    "بلوتوبرينت_بلوتوبوك_فيرسيون_MICRO": "plutoprint.PLUTOBOOK_VERSION_MICRO",
    "بلوتوبرينت_بلوتوبوك_فيرسيون_MINOR": "plutoprint.PLUTOBOOK_VERSION_MINOR",
    "بلوتوبرينت_بلوتوبوك_فيرسيون_نص_2": "plutoprint.PLUTOBOOK_VERSION_STRING",
}

IMPORT_MODULES = ['plutoprint']
IMPORT_CHECK = r"(?<![\w.])(?:plutoprint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLUTOPRINT_HELP = [
    "# plutoprint - مكتبة plutoprint للغة APL",
]

_PLUTOPRINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plutoprint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLUTOPRINT_CONSTS:
        return PLUTOPRINT_CONSTS[word]
    if word in PLUTOPRINT_FUNCS:
        return PLUTOPRINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLUTOPRINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLUTOPRINT_TOKEN.sub(_plutoprint_replace, text)
