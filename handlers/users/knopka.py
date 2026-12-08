from aiogram import types, filters, Router, F
from keyboards.reply_keyboard import tugma
rt = Router()
@rt.message(filters.Command("tugma"))
async def tugma_handler(msg: types.Message):
    await msg.answer("xohlagan tugmangizni tanlang", reply_markup=tugma())
@rt.message()
async def tugma_handler2(msg: types.Message):
    data = msg.chat_shared
    # kanal_id = data.chat_id
    # title = data.title
    # username = data.username
    # rasm = data.photo[-1].file_id
    # n = f"kanal id: {kanal_id}\n"
    # n += f"title: {title}\n"
    # n += f"username: @{username}\n"
    # await msg.answer(n)
    # await msg.answer_photo(rasm)