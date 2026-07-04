from aiogram import Router,F
from aiogram.types import Message
from aiogram.fsm.state import State,StatesGroup
from aiogram.fsm.context import FSMContext

from config import CHANNEL_ID, bot
from states import IshKerakState

from buttons import start_button ,phone_button, tasdiq_button

i_router=Router()





@i_router.message(F.text=="Ish joyi kerak")
async def ish_joyi_start_func(message: Message,state:FSMContext):
    await message.answer("""Ish joyi topish uchun ariza berish\n
Hozir sizga birnecha savollar beriladi. 
Har biriga javob bering. 
Oxirida agar hammasi to`g`ri bo`lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.""")
    await message.answer("Ism, familiyangizni kiriting?")
    await state.set_state(IshKerakState.xodim)

@i_router.message(IshKerakState.xodim)
async def ish_joyi(message:Message,state:FSMContext):
    await state.update_data(xodim=message.text)
    await message.answer("""🕑 Yosh:\n
Yoshingizni kiriting?\nMasalan, 19
""")
    await state.set_state(IshKerakState.yosh)

@i_router.message(IshKerakState.yosh)
async def yosh(message:Message,state:FSMContext):
    await state.update_data(yosh=message.text)
    await message.answer("""📚 Texnologiya:\n
Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan,\n
Java, C++, C#""")
    await state.set_state(IshKerakState.texnologiya)


@i_router.message(IshKerakState.texnologiya)
async def texnologiya(message:Message,state:FSMContext):
    await state.update_data(texnologiya=message.text)
    await message.answer("""📞 Aloqa:\n
Bog`lanish uchun raqamingizni kiriting?
Masalan, +998 90 123 45 67""",reply_markup=phone_button)
    await state.set_state(IshKerakState.aloqa)

@i_router.message(IshKerakState.aloqa)
async def aloqa(message: Message, state: FSMContext):
    if message.contact:
        phone = message.contact.phone_number
    elif message.text:
        phone = message.text
    else:
        await message.answer("Iltimos, telefon raqamingizni pastdagi tugma orqali yuboring yoki matn shaklida yozing!")
        return

    await state.update_data(aloqa=phone)
    await message.answer("""🌐 Hudud:\n
Qaysi hududdansiz?
Viloyat nomi, Toshkent shahar yoki Respublikani kiriting.""")
    await state.set_state(IshKerakState.hudud)


@i_router.message(IshKerakState.hudud)
async def hudud(message:Message,state:FSMContext):
    await state.update_data(hudud=message.text)
    await message.answer("""💰 Narxi:\n
Tolov qilasizmi yoki Tekinmi?
Kerak bo`lsa, Summani kiriting?""")
    await state.set_state(IshKerakState.narx)


@i_router.message(IshKerakState.narx)
async def narx(message:Message,state:FSMContext):
    await state.update_data(narx=message.text)
    await message.answer("""👨🏻‍💻 Kasbi:\n
Ishlaysizmi yoki o'qiysizmi?
Masalan, Talaba""")
    await state.set_state(IshKerakState.kasb)

@i_router.message(IshKerakState.kasb)
async def kasb(message:Message,state:FSMContext):
    await state.update_data(kasb=message.text)
    await message.answer("""🕰 Murojaat qilish vaqti:\n
Qaysi vaqtda murojaat qilish mumkin?
Masalan, 9:00 - 18:00""")
    await state.set_state(IshKerakState.vaqt)

@i_router.message(IshKerakState.vaqt)
async def vaqt(message:Message,state:FSMContext):
    await state.update_data(vaqt=message.text)
    await message.answer("""🔎 Maqsad:\n
Maqsadingizni qisqacha yozib bering.""")
    await state.set_state(IshKerakState.maqsad)
    
@i_router.message(IshKerakState.maqsad)
async def maqsad(message:Message,state:FSMContext):
    await state.update_data(maqsad=message.text)  
    malumotlar=await state.get_data()
    text=f"""
👨‍💼 Xodim:{malumotlar.get('xodim')}
🕑 Yosh:{malumotlar.get('yosh')}
📚 Texnologiya:{malumotlar.get('texnologiya')}
📞 Aloqa:{malumotlar.get('aloqa')}
🌐 Hudud:{malumotlar.get('hudud')}
💰 Narxi:{malumotlar.get('narx')}
👨🏻‍💻 Kasbi:{malumotlar.get('kasb')}
🕰 Murojaat qilish vaqti:{malumotlar.get('vaqt')}
🔎 Maqsad:{malumotlar.get('maqsad')}
"""
    await message.answer(text)
    await message.answer("Barcha ma'lumotlar to'g'rimi?",reply_markup=tasdiq_button)
    await state.set_state(IshKerakState.tasdiqlash)

@i_router.message(IshKerakState.tasdiqlash)
async def tasdiqlash(message:Message,state:FSMContext):
    await state.update_data(tasdiqlash=message.text)  
    data = await state.get_data()
    if data['tasdiqlash'] == "HA":
    
        malumotlar=await state.get_data()
        text=f"""
👨‍💼 Xodim:{malumotlar.get('xodim')}
🕑 Yosh:{malumotlar.get('yosh')}
📚 Texnologiya:{malumotlar.get('texnologiya')}
📞 Aloqa:{malumotlar.get('aloqa')}
🌐 Hudud:{malumotlar.get('hudud')}
💰 Narxi:{malumotlar.get('narx')}
👨🏻‍💻 Kasbi:{malumotlar.get('kasb')}
🕰 Murojaat qilish vaqti:{malumotlar.get('vaqt')}
🔎 Maqsad:{malumotlar.get('maqsad')}
    """
        await bot.send_message(CHANNEL_ID, text)
        await message.answer("""📪 So`rovingiz tekshirish uchun adminga jo`natildi!\n
E'lon 24-48 soat ichida kanalda chiqariladi.""",reply_markup=start_button)
        await state.clear()
    elif data['tasdiqlash'] == "YO'Q":
        await message.answer("Ma'lumotlar qabul qilinmadi.",reply_markup=start_button)
        await state.clear()
    else:
        await message.answer("Iltimos HA yoki YO'Q deb yozing yoki bitta tugmani bosing:",reply_markup=tasdiq_button)
        return
