"""مولّد تلقائياً — مكتبة pygameprogress لـ APL.

مكتبة pygameprogress للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygameprogress، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGAMEPROGRESS_FUNCS = {
    "بيجاميبروجريس_انيماتيون_انيماتيد_سبريت": "pygameprogress.animation.AnimatedSprite",
    "بيجاميبروجريس_انيماتيون_انيماتيد_سبريت_حدّث": "pygameprogress.animation.AnimatedSprite.update",
    "بيجاميبروجريس_انيماتيون_جينيرات_بيكسيل_فرام": "pygameprogress.animation.generate_pixel_frame",
    "بيجاميبروجريس_بارس_إنشاء_بار_سورفاك": "pygameprogress.bars.create_bar_surface",
    "بيجاميبروجريس_بارس_بروجريس_بار": "pygameprogress.bars.ProgressBar",
    "بيجاميبروجريس_بارس_بروجريس_بار_دراو": "pygameprogress.bars.ProgressBar.draw",
    "بيجاميبروجريس_بارس_بروجريس_بار_ضبط_بروجريس": "pygameprogress.bars.ProgressBar.set_progress",
    "بيجاميبروجريس_بارس_هيلث_بار": "pygameprogress.bars.HealthBar",
    "بيجاميبروجريس_بارس_هيلث_بار_داماج": "pygameprogress.bars.HealthBar.damage",
    "بيجاميبروجريس_بارس_هيلث_بار_دراو": "pygameprogress.bars.HealthBar.draw",
    "بيجاميبروجريس_بارس_هيلث_بار_هيل": "pygameprogress.bars.HealthBar.heal",
    "بيجاميبروجريس_سبريتيس_إنشاء_سبريت": "pygameprogress.sprites.create_sprite",
    "بيجاميبروجريس_سبريتيس_حمّل_بلير_سبريت": "pygameprogress.sprites.load_player_sprite",
    "بيجاميبروجريس_سبريتيس_حمّل_سبريت_شيت": "pygameprogress.sprites.load_sprite_sheet",
    "بيجاميبروجريس_سبريتيس_كوستوم_سبريت": "pygameprogress.sprites.custom_sprite",
}

PYGAMEPROGRESS_CONSTS = {
}

IMPORT_MODULES = ['pygameprogress', 'pygameprogress.animation', 'pygameprogress.bars', 'pygameprogress.sprites']
IMPORT_CHECK = r"(?<![\w.])(?:pygameprogress)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGAMEPROGRESS_HELP = [
    "# pygameprogress - مكتبة pygameprogress للغة APL",
]

_PYGAMEPROGRESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygameprogress_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGAMEPROGRESS_CONSTS:
        return PYGAMEPROGRESS_CONSTS[word]
    if word in PYGAMEPROGRESS_FUNCS:
        return PYGAMEPROGRESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGAMEPROGRESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGAMEPROGRESS_TOKEN.sub(_pygameprogress_replace, text)
