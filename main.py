import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart

API_TOKEN = "8271547649:AAEdMVpcRoQlTv8-6D4fswXrYw8A4iStK-0"

PDP_LOGO_URL = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRtNey6gXpK051jvKfN1E16iiXdZZE1LAyuNw&s"
KAMPANIYA_IMG_URL = "https://avatars.mds.yandex.net/get-altay/8377501/2a0000018d7cd4ff6dd6fad14263929d9a18/L_height"

MENTOR1_IMG_URL = "https://optim.tildacdn.one/tild3130-3231-4439-a336-316532643238/-/resize/415x/-/format/webp/1.png.webp"
MENTOR2_IMG_URL = "https://optim.tildacdn.one/tild3962-3063-4863-a162-333561323262/-/resize/415x/-/format/webp/123333338.png.webp"

FRONTEND_IMG_URL = "https://cdn-icons-png.flaticon.com/512/5968/5968292.png"
PYTHON_IMG_URL = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSBgY4Wfy9hXIn-GOD3xvwiisF8GM97MiktoA&s"
ROBOTEXNIKA_IMG_URL = "https://bilgi.uz/upload/resize_cache/iblock/ed9/cwr0pes703w93bkdd4izf9n6nlo8q09h/0_350_2/robototexnika%20(2).png"
SCRATCH_IMG_URL = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRcW4pMU83n5PvrWsS4_gBUlzBFubaour3Olw&s"

CONTACT_IMG_URL = "https://media.istockphoto.com/id/1308342065/vector/folded-location-map-with-marker-city-map-with-pin-pointer-gps-navigation-map-with-city.jpg?s=612x612&w=0&k=20&c=E9DP4dIwSdwaveNwcYU2LzBeKuBoKLa7nsTxTWDHObw="

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="📢 Kampaniya haqida"),
            KeyboardButton(text="👨‍🏫 Bizning mentorlar")
        ],
        [KeyboardButton(text="📚 Kurslarimiz")],
        [
            KeyboardButton(text="📍 Kontaktlar / Manzil"),
            KeyboardButton(text="🌐 🇺🇿 / 🇷🇺 Til")
        ]
    ],
    resize_keyboard=True
)

courses_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Frontend"),
            KeyboardButton(text="Python")
        ],
        [
            KeyboardButton(text="Robatatexnika"),
            KeyboardButton(text="Scratch")
        ],
        [
            KeyboardButton(text="🔙 Orqaga")
        ]
    ],
    resize_keyboard=True
)

@dp.message(CommandStart())
async def start_handler(message: types.Message):
    await message.answer_photo(
        photo=PDP_LOGO_URL,
        caption="👋 Assalomu alaykum!\nPDP Junior botimizga xush kelibsiz!"
    )
    await message.answer("Quyidagi menyudan tanlang 👇", reply_markup=main_keyboard)

@dp.message()
async def menu_handler(message: types.Message):
    text = message.text

    if text == "📢 Kampaniya haqida":
        await message.answer_photo(
            photo=KAMPANIYA_IMG_URL,
            caption="PDP Junior eng zo'ri"
        )

    elif text == "👨‍🏫 Bizning mentorlar":
        await message.answer_photo(
            photo=MENTOR1_IMG_URL,
            caption="Shohruh Abdurahmon\nPython mentori"
        )
        await message.answer_photo(
            photo=MENTOR2_IMG_URL,
            caption="Asliddin Abdullayev\nFrontend mentori"
        )

    elif text == "📚 Kurslarimiz":
        await message.answer("Kurslarimizdan birini tanlang:", reply_markup=courses_keyboard)

    elif text == "Frontend":
        await message.answer_photo(
            photo=FRONTEND_IMG_URL,
            caption="Frontend - mantiqiy fikirlash"
        )

    elif text == "Python":
        await message.answer_photo(
            photo=PYTHON_IMG_URL,
            caption="Python - telegram botlar yaratish"
        )

    elif text == "Robatatexnika":
        await message.answer_photo(
            photo=ROBOTEXNIKA_IMG_URL,
            caption="Robatatexnika - texnik qurilmalar yasash"
        )

    elif text == "Scratch":
        await message.answer_photo(
            photo=SCRATCH_IMG_URL,
            caption="Scratch - vizual dasturlash"
        )

    elif text == "🔙 Orqaga":
        await message.answer("Asosiy menyuga qaytildi", reply_markup=main_keyboard)

    elif text == "📍 Kontaktlar / Manzil":
        await message.answer_photo(
            photo=CONTACT_IMG_URL,
            caption="📞 +998 93-123-45-67\n📍 Toshkent shahri, Shayhontoxur tumani\nChorsu, Hadra, Zarqaynar 3-uy"
        )

    elif text == "🌐 🇺🇿 / 🇷🇺 Til":
        await message.answer("Tilni tanlash funksiyasi hozircha yo'q, tez orada qo'shiladi.")

    else:
        await message.answer("Iltimos, menyudan tugmani tanlang.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())