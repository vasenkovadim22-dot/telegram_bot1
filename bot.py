import asyncio
import requests
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

API_TOKEN = "6878974070:AAHF_H_bE3Hs5IMJYUvjG_Hw4AFZIp3HFYM"
WEATHER_API_KEY = "4399b396123c6b149f217029ec357b0f"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


@dp.message(Command("pogoda_now"))
async def send_weather(message: Message):
    city = "Izium"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric&lang=ua"

    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        description = data["weather"][0]["description"]

        text = (
            f" Погода в Ізюмі:\n\n"
            f" Температура: {temp}°C\n"
            f" Відчувається як: {feels_like}°C\n"
            f" Опис: {description}"
        )

        await message.answer(text)
    else:
        await message.answer("Не вдалося отримати погоду")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())