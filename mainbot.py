from datetime import date

from ai import travelget_advice, nedvizhget_advice, questget_advice
import truststore
truststore.inject_into_ssl()

import os
from dotenv import load_dotenv
from vkbottle.bot import Bot, Message
from vkbottle import Keyboard, KeyboardButtonColor, Text, BaseStateGroup, EMPTY_KEYBOARD, API

load_dotenv()
bot = Bot(token=os.getenv("VK_TOKEN"))
today = date.today()

################################КНОПКИ_start################################################

KBMENU = (
    Keyboard(one_time=False, inline=False)
        .add(Text('📃 Подобрать страховку', payload={'cmd':'strah'}))
        .add(Text('❓ Вопрос ИИ-консультанту',payload={'cmd':'qststrah'}))
        .row()
        .add(Text('📧 Обратная связь', payload={'cmd':'feedback'}))
)

KBSTRAHMENU = (
    Keyboard(one_time=False, inline=False)
    .add(Text('🏠 Недвижимость', payload={'cmd':'nedvizh'}))
    .add(Text('🚗 Транспорт', payload={'cmd':'dvizh'}))
    .add(Text('➕ Медицина', payload={'cmd': 'med'}))
    .row()
    .add(Text('✈️ Путешествие', payload={'cmd': 'travel'}))
    .add(Text('🏀 Спорт', payload= {'cmd': 'sport'}))
    .row()
    .add(Text('Вернуться в главное меню', payload={'cmd':'back'}))


)



KBBACK = (
    Keyboard(one_time=False, inline=False)
    .add(Text('Вернуться в главное меню', payload={'cmd':'back'}))
)

#--------------------------NEDVIZH------------------

KBNEDVIZHDAYS = (
    Keyboard(one_time=False, inline=False)
    .add(Text('30 дн.'))
    .add(Text('90 дн.'))
    .add(Text('120 дн.'))
    .row()
    .add(Text('180 дн.'))
    .add(Text('365 дн.'))
    .row()
    .add(Text('Вернуться в главное меню', payload={'cmd': 'back'}))
)



KBNEDVIZHBUDGET = (
    Keyboard(one_time=False, inline=False)
    .add(Text('500 000 ₽'))
    .add(Text('1 000 000 ₽'))
    .add(Text('3 000 000 ₽'))
    .row()
    .add(Text('5 000 000 ₽'))
    .add(Text('10 000 000 ₽'))
    .row()
    .add(Text('Вернуться в главное меню', payload={'cmd':'back'}))
)

#---------------------------------------------------

KBTRAVELDAYS = (
    Keyboard(one_time=False, inline=False)
    .add(Text('3 дн.'))
    .add(Text('7 дн.'))
    .add(Text('14 дн.'))
    .row()
    .add(Text('30 дн.'))
    .add(Text('90 дн.'))
    .row()
    .add(Text('Вернуться в главное меню', payload={'cmd': 'back'}))
)

KBTRAVELBUDGET = (
    Keyboard(one_time=False, inline=False)
    .add(Text('30 000 $'))
    .add(Text('50 000 $'))
    .add(Text('100 000 $'))
    .row()
    .add(Text('300 000 $'))
    .row()
    .add(Text('Вернуться в главное меню', payload={'cmd':'back'}))
)

#---------------------------------------------------

KBDVIZHDAYS = (
    Keyboard(one_time=False, inline=False)
    .add(Text('30 дн.'))
    .add(Text('90 дн.'))
    .add(Text('120 дн.'))
    .row()
    .add(Text('180 дн.'))
    .add(Text('365 дн.'))
    .row()
    .add(Text('Вернуться в главное меню', payload={'cmd':'back'}))
)

KBDVIZHBUDGET = (
    Keyboard(one_time=False, inline=False)
    .add(Text('500 000 ₽'))
    .add(Text('1 000 000 ₽'))
    .add(Text('1 500 000 ₽'))
    .row()
    .add(Text('3 000 000 ₽'))
    .add(Text('5 000 000 ₽'))
    .row()
    .add(Text('Вернуться в главное меню', payload={'cmd':'back'}))
)


#---------------------------------------------------

#################################КНОПКИ_end##########################################


@bot.on.message(payload={'cmd':'back'})
async def back_handler(message: Message):
    await bot.state_dispenser.delete(message.peer_id)
    await message.answer('Главное меню', keyboard=KBMENU)



@bot.on.message(text=['Начать', 'начать'])
async def hi_handler(message: Message):
    user = await message.get_user()
    await message.answer(f'Привет, {user.first_name}.', keyboard=KBMENU)

@bot.on.message(payload={'cmd':'strah'})
async def strah_handler(message: Message):
    await message.answer('📚 Выберите категорию страхования.', keyboard=KBSTRAHMENU)


################################## NEDVIZH_start ##############################################
class Nedvizh(BaseStateGroup):
        DAYS = 'days'
        BUDGET = 'budget'



@bot.on.message(payload={'cmd':'nedvizh'})
async def nedvizh_handler(message: Message):
    await bot.state_dispenser.set(message.peer_id, Nedvizh.DAYS, kind='Недвижимость')
    await message.answer('📅 Выберите срок страхования:', keyboard=KBNEDVIZHDAYS)

@bot.on.message(state=Nedvizh.DAYS)
async def nedvizhdays_handler(message: Message):
    text = message.text.strip()
    text = text.replace(" ", "")
    text = text.replace("дн.", "")
    if not text.isdigit() or not 1 <= int(text) <= 365:
        await message.answer('Введите число дней от  1 до 365. Пример: 14')
        return

    data = message.state_peer.payload
    await bot.state_dispenser.set(message.peer_id, Nedvizh.BUDGET, **data, days=text)
    await message.answer('Введите сумму страхования.', keyboard=KBNEDVIZHBUDGET)
@bot.on.message(state=Nedvizh.BUDGET)
async def nedvizhbudget_handler(message: Message):
    text = message.text.strip()
    text = text.replace(" ","")
    text = text.replace("₽", "")

    if not text.isdigit():
        await message.answer('Введите число. Пример: 14')
        return
    data = message.state_peer.payload
    kind = data.get('kind')
    days = data.get('days')
    budget = int(text)
    await message.answer(f'Объект: {data['kind']}\nСрок: {data['days']} дн.\nБюджет: {budget} руб.', keyboard=EMPTY_KEYBOARD)
    await message.answer('Ожидайте ответа...')

    input_dict = {
        "kind": kind,
        "days": days,
        "budget": budget
    }




    try:
        ai_response = await nedvizhget_advice(input_dict)
        await message.answer(ai_response, keyboard=KBMENU)
        await bot.state_dispenser.delete(message.peer_id)

    except Exception as e:
        await bot.state_dispenser.delete(message.peer_id)
        await message.answer("Произошла ошибка при обращении к ИИ. Попробуйте позже.", keyboard=KBMENU)
        print(f"Ошибка вызова GigaChat в боте: {e}")











################################## NEDVIZH_end ##############################################

################################## DVIZH_start ##############################################
class dvizh(BaseStateGroup):
        DAYS = 'days'
        BUDGET = 'budget'



@bot.on.message(payload={'cmd':'dvizh'})
async def dvizh_handler(message: Message):
    await bot.state_dispenser.set(message.peer_id, dvizh.DAYS, kind='Транспорт')
    await message.answer('📅 Выберите срок страхования:', keyboard=KBDVIZHDAYS)

@bot.on.message(state=dvizh.DAYS)
async def dvizhdays_handler(message: Message):
    text = message.text.strip()
    text = text.replace(" ", "")
    text = text.replace("дн.", "")
    if not text.isdigit() or not 1 <= int(text) <= 365:
        await message.answer('Введите число дней от  1 до 365. Пример: 14')
        return

    data = message.state_peer.payload
    await bot.state_dispenser.set(message.peer_id, dvizh.BUDGET, **data, days=text)
    await message.answer('Введите сумму страхования.',keyboard=KBDVIZHBUDGET)
@bot.on.message(state=dvizh.BUDGET)
async def dvizhbudget_handler(message: Message):
    text = message.text.strip()
    text = text.replace(" ", "")
    text = text.replace("₽", "")
    if not text.isdigit():

        await message.answer('Введите число. Пример: 14')
        return
    data = message.state_peer.payload
    await bot.state_dispenser.set(message.peer_id, **data, budget=text)
    kind = data.get('kind')
    days = data.get('days')
    budget = int(text)
    await message.answer(f'Объект: {data['kind']}\nСрок: {data['days']} дн.\nБюджет: {budget} руб.',keyboard=EMPTY_KEYBOARD)
    await message.answer('Ожидайте ответа...')

    input_dict = {
        "kind": kind,
        "days": days,
        "budget": budget


    }


    #try:
    #    ai_response = await dvizhget_advice(input_dict)
    #    await message.answer(ai_response, keyboard=KBMENU)
    #    await bot.state_dispenser.delete(message.peer_id)
#
    #except Exception as e:
    #    await bot.state_dispenser.delete(message.peer_id)
    #    await message.answer("Произошла ошибка при обращении к ИИ. Попробуйте позже.", keyboard=KBMENU)
    #    print(f"Ошибка вызова GigaChat в боте: {e}")

################################## DVIZH_end ##############################################

################################## TRAVEL_start ##############################################
class travel(BaseStateGroup):
        DAYS = 'days'
        BUDGET = 'budget'



@bot.on.message(payload={'cmd':'travel'})
async def travel_handler(message: Message):
    await bot.state_dispenser.set(message.peer_id, travel.DAYS, kind='Путешествие')
    await message.answer('📅 Выберите срок страхования.',keyboard=KBTRAVELDAYS)

@bot.on.message(state=travel.DAYS)
async def traveldays_handler(message: Message):
    text = message.text.strip()
    text = text.replace(" ", "")
    text = text.replace("дн.", "")
    if not text.isdigit() or not 1 <= int(text) <= 365:
        await message.answer('Введите число дней от  1 до 365. Пример: 14')
        return

    data = message.state_peer.payload
    await bot.state_dispenser.set(message.peer_id, travel.BUDGET, **data, days=text)
    await message.answer('Введите сумму страхования.', keyboard=KBTRAVELBUDGET)
@bot.on.message(state=travel.BUDGET)
async def travelbudget_handler(message: Message):
    text = message.text.strip()
    text = text.replace(" ", "")
    text = text.replace("$", "")
    if not text.isdigit():
        await message.answer('Введите число. Пример: 14')
        return
    data = message.state_peer.payload
    await bot.state_dispenser.set(message.peer_id, travel.BUDGET, **data, budget=text)

    kind = data.get('kind')
    days = data.get('days')
    budget = int(text)

    await message.answer(f'Объект: {data['kind']}\nСрок: {data['days']} дн.\nБюджет: {budget} $.', keyboard=EMPTY_KEYBOARD)
    await message.answer('Ожидайте ответа')

    input_dict = {
       "kind": kind,
       "days": days,
       "budget": budget
    }

    try:
        ai_response = await travelget_advice(input_dict)
        await message.answer(ai_response, keyboard=KBMENU)
        await bot.state_dispenser.delete(message.peer_id)

    except Exception as e:
        await bot.state_dispenser.delete(message.peer_id)
        await message.answer("Произошла ошибка при обращении к ИИ. Попробуйте позже.", keyboard=KBMENU)
        print(f"Ошибка вызова GigaChat в боте: {e}")

################################## TRAVEL_end ##############################################



################################## QUEST_start ##############################################

class quest(BaseStateGroup):
    prompt = 'prompt'

@bot.on.message(payload = {'cmd':'qststrah'})
async def qststrah_handler(message: Message):
    await bot.state_dispenser.set(message.peer_id, quest.prompt)
    await message.answer('Напишите вопрос связанный с страхованием.\nP.S. Вопросы не связанные со страхованнием отклоняются.', keyboard = KBBACK)




@bot.on.message(state=quest.prompt)
async def qststrah_answer_handler(message: Message):
    sent_message = await message.answer('Ожидайте ответа...')

    prompt = message.text

    user_prompt = {"user_id": message.peer_id, "prompt": prompt}

    try:
        ai_response = await questget_advice(user_prompt)
        await message.ctx_api.messages.delete(message_ids=sent_message.message_id, delete_for_all=True)
        await message.answer(ai_response, keyboard=KBBACK)
        await bot.state_dispenser.set(message.peer_id, quest.prompt)

    except Exception as e:
        await bot.state_dispenser.delete(message.peer_id)
        await message.answer("Произошла ошибка при обращении к ИИ. Попробуйте позже.", keyboard=KBMENU)
        print(f"Ошибка вызова GigaChat в боте: {e}")










################################## QUEST_end ##############################################



class idea(BaseStateGroup):
    idea = 'idea'



@bot.on.message(payload={'cmd':'feedback'}) #ОБРАТНАЯ СВЯЗЬ
async def idea_handler(message: Message):
    await bot.state_dispenser.set(message.peer_id, idea.idea, idea = message.text)
    await message.answer('Напишите жалобу или предложение по поводу нашего сервиса (не больше 300 символов) :')

@bot.on.message(state=idea.idea)
async def idea_answer_handler(message: Message):
    user_id = (await message.get_user(fields=["screen_name"])).screen_name
    text = message.text


    if len(text) <= 300:
       with open("feedback.txt", "a", encoding="utf-8") as file:
           file.write(f'{today} https://vk.ru/{user_id}: {text}' + "\n")
           await message.answer('Спасибо! 😊')
           await bot.state_dispenser.delete(message.peer_id)

    else:
        await message.answer('Сообщение превышает лимит сообщений.\nСократите его до 300 символов.')
        return


@bot.on.message()
async def unknowmess_handler(message: Message):
    await message.answer('Я вас не понял.\nВыберите приведенные ниже варианты.')




async def set_bot_status(status_line: str):
    await bot.api.groups.edit(
        group_id=242486547,
        description=f"{status_line}\n\nПервичный ИИ-консультант в сфере страхования"
    )

async def on_startup():
    await set_bot_status("🟢 Статус бота: Включен")

async def on_shutdown():
    await set_bot_status("🔴 Статус бота: Выключен")

bot.loop_wrapper.on_startup.append(on_startup())
bot.loop_wrapper.on_shutdown.append(on_shutdown())


if __name__ == "__main__":
    bot.run()