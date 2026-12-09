from aiogram import Bot, Dispatcher, F
from aiogram.types import Message

TOKEN = "9259465516:AAHMjaUTmADQxK74_zP4aLU8BLv7wUiQDqE"
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Удаление сообщения о входе
@dp.message(F.new_chat_members)
async def delete_join(message: Message):
    try:
        await message.delete()
    except Exception as e:
        print(f"Ошибка удаления: {e}")

# Удаление сообщения о выходе
@dp.message(F.left_chat_member)
async def delete_leave(message: Message):
    try:
        await message.delete()
    except Exception as e:
        print(f"Ошибка удаления: {e}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
