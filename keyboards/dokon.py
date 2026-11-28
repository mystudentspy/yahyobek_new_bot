from aiogram.utils.keyboard import InlineKeyboardBuilder
kiyimlar = [
    "futbolka", "kurtka", "shim", "shapka"
]
ranglar = [
    "qora", "oq", "qizil", "yashil", "sariq"
]
narhlar = [
    "45 000 so'm", "80 000 so'm", "150 000 so'm"
]
def dokon_kiyim():
    b = InlineKeyboardBuilder()
    for kiyim in kiyimlar:
        b.button(text=kiyim, callback_data=f"kiyim: {kiyim}")
    b.adjust(3)
    return b.as_markup()
def dokon_rang():
    b = InlineKeyboardBuilder()
    for rang in ranglar:
        b.button(text=rang, callback_data=f"rang: {rang}")
    b.adjust(3)
    return b.as_markup()
def dokon_narh():
    b = InlineKeyboardBuilder()
    for narh in narhlar:
        b.button(text=narh, callback_data=f"narh: {narh}")
    b.adjust(3)
    return b.as_markup()