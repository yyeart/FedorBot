from aiogram import Router, html
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from bot.services.chat_service import ChatService
from bot.config import config


router = Router()

@router.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(
        f'Привет, {html.bold(message.from_user.full_name)}!\n'
        f'Я робот Федор (можно Федя или федёк), обладаю некоторым интеллектом.\n'
        f'Напиши мне че-нить и я попробую побеседовать'
    )

@router.message(Command('clear'))
async def command_clear_handler(message: Message, chat_service: ChatService) -> None:
    await chat_service.reset_chat(message.from_user.id)
    await message.answer('Наш диалог полностью вылетел из моей памяти...')

@router.message()
async def message_handler(message: Message, chat_service: ChatService) -> None:
    if not message.text:
        await message.answer('Я понимаю только текстовые сообщения')
        return
    if len(message.text) > config.MAX_USER_MESSAGE_LENGTH:
        await message.answer("Gng I ain't readin all that shi")
        return
    await message.bot.send_chat_action(chat_id=message.chat.id, action='typing')
    response = await chat_service.handle_user_request(message.from_user.id, message.text)
    await message.answer(response)
