"""مولّد تلقائياً — مكتبة simple_image_gallery لـ APL.

مكتبة simple_image_gallery للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simple_image_gallery، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLE_IMAGE_GALLERY_FUNCS = {
    "سيمبل_يماج_جاليري_إنشاء_اب": "simple_image_gallery.create_app",
    "سيمبل_يماج_جاليري_سيرفيسيس_أساس_أساس_سيرفيك": "simple_image_gallery.services.base.BaseService",
    "سيمبل_يماج_جاليري_سيرفيسيس_يماجيس_يماج_سيرفيك": "simple_image_gallery.services.images.ImageService",
    "سيمبل_يماج_جاليري_سيرفيسيس_يماجيس_يماج_سيرفيك_إنشاء_يماج_ارتشيف": "simple_image_gallery.services.images.ImageService.create_image_archive",
    "سيمبل_يماج_جاليري_سيرفيسيس_يماجيس_يماج_سيرفيك_اقرأ_يماج": "simple_image_gallery.services.images.ImageService.read_image",
    "سيمبل_يماج_جاليري_سيرفيسيس_يماجيس_يماج_سيرفيك_باجينات_يماج_باثس": "simple_image_gallery.services.images.ImageService.paginate_image_paths",
    "سيمبل_يماج_جاليري_سيرفيسيس_يماجيس_يماج_سيرفيك_جد_يماج_مسار": "simple_image_gallery.services.images.ImageService.find_image_path",
    "سيمبل_يماج_جاليري_سيرفيسيس_يماجيس_يماج_سيرفيك_جلب_يماج_باثس": "simple_image_gallery.services.images.ImageService.get_image_paths",
    "سيمبل_يماج_جاليري_كونترولير_سليديشو_سليديشو": "simple_image_gallery.controller.slideshow.slideshow",
    "سيمبل_يماج_جاليري_كونترولير_فهرس_فهرس": "simple_image_gallery.controller.index.index",
    "سيمبل_يماج_جاليري_كونترولير_يماجيس_دونلود_يماجيس": "simple_image_gallery.controller.images.download_images",
    "سيمبل_يماج_جاليري_كونترولير_يماجيس_كويري_افتراضي_يماج": "simple_image_gallery.controller.images.query_default_image",
    "سيمبل_يماج_جاليري_كونترولير_يماجيس_كويري_يماج": "simple_image_gallery.controller.images.query_image",
    "سيمبل_يماج_جاليري_كونترولير_يماجيس_كويري_يماج_باثس": "simple_image_gallery.controller.images.query_image_paths",
    "سيمبل_يماج_جاليري_كونفيجوراتيون_إعداد_جاليري_إعداد": "simple_image_gallery.configuration.config.GalleryConfig",
    "سيمبل_يماج_جاليري_كونفيجوراتيون_مودوليس_سيرفيك_مودول": "simple_image_gallery.configuration.modules.ServiceModule",
    "سيمبل_يماج_جاليري_كونفيجوراتيون_مودوليس_سيرفيك_مودول_بروفيد_يماجيس_سيرفيك": "simple_image_gallery.configuration.modules.ServiceModule.provide_images_service",
    "سيمبل_يماج_جاليري_وتيلس_وقت_فورمات_كتيم": "simple_image_gallery.utils.time.format_ctime",
}

SIMPLE_IMAGE_GALLERY_CONSTS = {
    "سيمبل_يماج_جاليري_سيرفيسيس_يماجيس_ZIP_ديفلاتيد": "simple_image_gallery.services.images.ZIP_DEFLATED",
}

IMPORT_MODULES = ['simple_image_gallery', 'simple_image_gallery.configuration.config', 'simple_image_gallery.configuration.modules', 'simple_image_gallery.controller.images', 'simple_image_gallery.controller.index', 'simple_image_gallery.controller.slideshow', 'simple_image_gallery.services.base', 'simple_image_gallery.services.images', 'simple_image_gallery.utils.time']
IMPORT_CHECK = r"(?<![\w.])(?:simple_image_gallery)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLE_IMAGE_GALLERY_HELP = [
    "# simple_image_gallery - مكتبة simple_image_gallery للغة APL",
]

_SIMPLE_IMAGE_GALLERY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simple_image_gallery_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLE_IMAGE_GALLERY_CONSTS:
        return SIMPLE_IMAGE_GALLERY_CONSTS[word]
    if word in SIMPLE_IMAGE_GALLERY_FUNCS:
        return SIMPLE_IMAGE_GALLERY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLE_IMAGE_GALLERY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLE_IMAGE_GALLERY_TOKEN.sub(_simple_image_gallery_replace, text)
