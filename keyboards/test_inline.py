from aiogram.utils.keyboard import InlineKeyboardBuilder
def test_inline():
    b = InlineKeyboardBuilder()
    b.button(
        text="domla men 1 oy borolmayman",
        callback_data="gapir",
    )
    b.adjust(3)
    return b.as_markup()