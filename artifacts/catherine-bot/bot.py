import os
import logging
from flask import Flask
from threading import Thread
from telegram import InlineQueryResultArticle, InputTextMessageContent, InlineKeyboardMarkup, InlineKeyboardButton, Update
from telegram.ext import ApplicationBuilder, InlineQueryHandler, CallbackQueryHandler, ContextTypes
from telegram.constants import ParseMode

app_flask = Flask('')

@app_flask.route('/')
def home():
    return "Бот жив!"

def run():
    app_flask.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
DOMAIN = os.environ.get("REPLIT_DOMAINS", "").split(",")[0].strip()
THUMBNAIL_URL = f"https://{DOMAIN}/api/static/heart.png" if DOMAIN else None

ACTIONS = [
    {
        "id": "0",
        "title": "Раздеть 👗",
        "description": "Предложить собеседнику раздеться",
        "offer": "хочет вас раздеть",
        "emoji": "👗",
        "accept": "раздел",
    },
    {
        "id": "1",
        "title": "Обнять 🤗",
        "description": "Предложить собеседнику обняться",
        "offer": "хочет вас обнять",
        "emoji": "🤗",
        "accept": "обнял",
    },
    {
        "id": "2",
        "title": "Обнять за талию 🫂",
        "description": "Предложить обняться за талию",
        "offer": "хочет вас обнять за талию",
        "emoji": "🫂",
        "accept": "обнял за талию",
    },
    {
        "id": "3",
        "title": "Обнять по-дружески 🫂",
        "description": "Предложить дружеские объятия",
        "offer": "хочет вас обнять по-дружески",
        "emoji": "🫂",
        "accept": "обнял по-дружески",
    },
    {
        "id": "4",
        "title": "Полапать за задницу 🍑🫲",
        "description": "Предложить потрогать попу",
        "offer": "хочет полапать вас за задницу",
        "emoji": "🍑🫲",
        "accept": "полапал за задницу",
    },
    {
        "id": "5",
        "title": "Потрогать сиськи 🍒",
        "description": "Предложить потрогать грудь",
        "offer": "хочет потрогать сиськи",
        "emoji": "🍒",
        "accept": "потрогал сиськи",
    },
    {
        "id": "6",
        "title": "Полапать сиськи 🍒",
        "description": "Предложить полапать грудь",
        "offer": "хочет полапать сиськи",
        "emoji": "🍒",
        "accept": "полапал сиськи",
    },
    {
        "id": "7",
        "title": "Выебать в киску 🔞",
        "description": "NSFW",
        "offer": "хочет вас выебать в киску",
        "emoji": "🔞",
        "accept": "выебал в киску",
    },
    {
        "id": "8",
        "title": "Выебать в попку 🔞🍑",
        "description": "NSFW",
        "offer": "хочет вас выебать в попку",
        "emoji": "🔞🍑",
        "accept": "выебал в попку",
    },
    {
        "id": "9",
        "title": "Подрочить член 🍆✊",
        "description": "NSFW",
        "offer": "хочет подрочить вам член",
        "emoji": "🍆✊",
        "accept": "подрочил член",
    },
    {
        "id": "10",
        "title": "Подрочить пизду 🍑👇",
        "description": "NSFW",
        "offer": "хочет подрочить вам пизду",
        "emoji": "🍑👇",
        "accept": "подрочил пизду",
    },
    {
        "id": "11",
        "title": "Отсосать член 👄🍆",
        "description": "NSFW",
        "offer": "хочет вам отсосать член",
        "emoji": "👄🍆",
        "accept": "отсосал член",
    },
    {
        "id": "12",
        "title": "Отлизать пизду 👅🍑",
        "description": "NSFW",
        "offer": "хочет отлизать вам пизду",
        "emoji": "👅🍑",
        "accept": "отлизал пизду",
    },
    {
        "id": "13",
        "title": "Сесть на колени 🛐",
        "description": "Предложить сесть на колени",
        "offer": "хочет сесть на колени перед вами",
        "emoji": "🛐",
        "accept": "сел на колени перед",
    },
    {
        "id": "14",
        "title": "Сесть на лицо 🍑😛",
        "description": "NSFW",
        "offer": "хочет сесть на лицо",
        "emoji": "🍑😛",
        "accept": "сел на лицо",
    },
    {
        "id": "15",
        "title": "Посадить на член 🪑🍆",
        "description": "NSFW",
        "offer": "хочет посадить на свой член",
        "emoji": "🪑🍆",
        "accept": "посадил на член",
    },
    {
        "id": "16",
        "title": "Поцеловать в губы 💋",
        "description": "Предложить поцелуй в губы",
        "offer": "хочет поцеловать вас в губы",
        "emoji": "💋",
        "accept": "поцеловал в губы",
    },
    {
        "id": "17",
        "title": "Поцеловать в засос 🫦💋",
        "description": "Предложить страстный поцелуй",
        "offer": "хочет поцеловать вас в засос",
        "emoji": "🫦💋",
        "accept": "поцеловал в засос",
    },
    {
        "id": "18",
        "title": "Укусить за шею 😬",
        "description": "Предложить укусить за шею",
        "offer": "хочет укусить вас за шею",
        "emoji": "😬",
        "accept": "укусил за шею",
    },
    {
        "id": "19",
        "title": "Поцеловать в шею 💋",
        "description": "Предложить поцелуй в шею",
        "offer": "хочет поцеловать вас в шею",
        "emoji": "💋",
        "accept": "поцеловал в шею",
    },
    {
        "id": "20",
        "title": "Шлёпнуть по попе 👋🍑",
        "description": "Предложить шлепок по попе",
        "offer": "хочет шлёпнуть вас по попе",
        "emoji": "👋🍑",
        "accept": "шлёпнул по попе",
    },
    {
        "id": "21",
        "title": "Потянуть за волосы ✊",
        "description": "NSFW",
        "offer": "хочет потянуть вас за волосы",
        "emoji": "✊",
        "accept": "потянул за волосы",
    },
    {
        "id": "22",
        "title": "Связать 🪢",
        "description": "NSFW",
        "offer": "хочет вас связать",
        "emoji": "🪢",
        "accept": "связал",
    },
    {
        "id": "23",
        "title": "Облизать соски 👅🍒",
        "description": "NSFW",
        "offer": "хочет облизать вам соски",
        "emoji": "👅🍒",
        "accept": "облизал соски",
    },
    {
        "id": "24",
        "title": "Кончить на лицо 💦",
        "description": "NSFW",
        "offer": "хочет кончить вам на лицо",
        "emoji": "💦",
        "accept": "кончил на лицо",
    },
    {
        "id": "25",
        "title": "Поставить раком 🔞",
        "description": "NSFW",
        "offer": "хочет поставить вас раком",
        "emoji": "🔞",
        "accept": "поставил раком",
    },
    {
        "id": "26",
        "title": "Надеть наручники ⛓️",
        "description": "NSFW",
        "offer": "хочет надеть на вас наручники",
        "emoji": "⛓️",
        "accept": "надел наручники",
    },
    {
        "id": "27",
        "title": "Заняться в душе 🚿🔞",
        "description": "NSFW",
        "offer": "хочет заняться с вами в душе",
        "emoji": "🚿🔞",
        "accept": "занялся с вами в душе",
    },
    {
        "id": "28",
        "title": "Завалить в постель 🛌",
        "description": "NSFW",
        "offer": "хочет завалить вас в постель",
        "emoji": "🛌",
        "accept": "завалил в постель",
    },
    {
        "id": "29",
        "title": "Кончить внутрь 💦🍆",
        "description": "NSFW",
        "offer": "хочет кончить вам внутрь",
        "emoji": "💦🍆",
        "accept": "кончил внутрь",
    },
    {
        "id": "30",
        "title": "Поцеловать в живот 👄",
        "description": "Предложить поцелуй в живот",
        "offer": "хочет поцеловать вас в живот",
        "emoji": "👄",
        "accept": "поцеловал в живот",
    },
    {
        "id": "31",
        "title": "Поцеловать в попку 💋🍑",
        "description": "NSFW",
        "offer": "хочет поцеловать вас в попку",
        "emoji": "💋🍑",
        "accept": "поцеловал в попку",
    },
    {
        "id": "116",
        "title": "Поцеловать в щеку 💋",
        "description": "Предложить поцелуй в щеку",
        "offer": "хочет поцеловать вас в щеку",
        "emoji": "💋",
        "accept": "поцеловал в щеку",
    },
    {
        "id": "117",
        "title": "Поцеловать в висок 💋",
        "description": "Предложить поцелуй в висок",
        "offer": "хочет поцеловать вас в висок",
        "emoji": "💋",
        "accept": "поцеловал в висок",
    },
    {
        "id": "118",
        "title": "Поцеловать в лоб 💋",
        "description": "Предложить поцелуй в лоб",
        "offer": "хочет поцеловать вас в лоб",
        "emoji": "💋",
        "accept": "поцеловал в лоб",
    },
    {
        "id": "119",
        "title": "Поцеловать в нос 💋",
        "description": "Предложить поцелуй в нос",
        "offer": "хочет поцеловать вас в нос",
        "emoji": "💋",
        "accept": "поцеловал в нос",
    },
    {
        "id": "120",
        "title": "Поцеловать в член 🍆💋",
        "description": "NSFW",
        "offer": "хочет поцеловать вас в член",
        "emoji": "🍆💋",
        "accept": "поцеловал в член",
    },
    {
        "id": "121",
        "title": "Поцеловать в киску 🍑💋",
        "description": "NSFW",
        "offer": "хочет поцеловать вас в киску",
        "emoji": "🍑💋",
        "accept": "поцеловал в киску",
    },
    {
        "id": "32",
        "title": "Попросить ню 🤳",
        "description": "NSFW",
        "offer": "хочет попросить вас прислать ню",
        "emoji": "🤳",
        "accept": "прислал ню",
    },
    {
        "id": "33",
        "title": "Поставить в позу 🔞🏋️",
        "description": "NSFW",
        "offer": "хочет поставить вас в позу",
        "emoji": "🔞🏋️",
        "accept": "поставил в позу",
    },
    {
        "id": "34",
        "title": "Поцеловать в ухо 👄",
        "description": "Предложить поцелуй в ухо",
        "offer": "хочет поцеловать вас в ухо",
        "emoji": "👄",
        "accept": "поцеловал в ухо",
    },
    {
        "id": "35",
        "title": "Раздеться перед вами 😏",
        "description": "NSFW",
        "offer": "хочет раздеться перед вами",
        "emoji": "😏",
        "accept": "разделся перед",
    },
    {
        "id": "36",
        "title": "Сделать стриптиз 💃",
        "description": "NSFW",
        "offer": "хочет сделать вам стриптиз",
        "emoji": "💃",
        "accept": "сделал стриптиз для",
    },
    {
        "id": "37",
        "title": "Прижать к стене 🧱",
        "description": "NSFW",
        "offer": "хочет прижать вас к стене",
        "emoji": "🧱",
        "accept": "прижал к стене",
    },
    {
        "id": "38",
        "title": "Засосать на шее 💋",
        "description": "NSFW",
        "offer": "хочет засосать вам на шее",
        "emoji": "💋",
        "accept": "засосал на шее",
    },
    {
        "id": "39",
        "title": "Покусать грудь 😬🍒",
        "description": "NSFW",
        "offer": "хочет покусать вашу грудь",
        "emoji": "😬🍒",
        "accept": "покусал грудь",
    },
    {
        "id": "40",
        "title": "Вылизать попку 👅🍑",
        "description": "NSFW",
        "offer": "хочет вылизать вашу попку",
        "emoji": "👅🍑",
        "accept": "вылизал попку",
    },
    {
        "id": "41",
        "title": "Подрочить ногами 🦵✊",
        "description": "NSFW",
        "offer": "хочет подрочить вам ногами",
        "emoji": "🦵✊",
        "accept": "подрочил ногами",
    },
    {
        "id": "42",
        "title": "Сделать массаж 💆",
        "description": "Предложить сделать массаж",
        "offer": "хочет сделать вам массаж",
        "emoji": "💆",
        "accept": "сделал массаж",
    },
    {
        "id": "43",
        "title": "Засунуть пальцы в попку 🍑🫵",
        "description": "NSFW",
        "offer": "хочет засунуть пальцы вам в попку",
        "emoji": "🍑🫵",
        "accept": "засунул пальцы в попку",
    },
    {
        "id": "44",
        "title": "Снять трусики 👙",
        "description": "NSFW",
        "offer": "хочет снять с вас трусики",
        "emoji": "👙",
        "accept": "снял трусики",
    },
    {
        "id": "45",
        "title": "Трахнуть в рот 🍆👄",
        "description": "NSFW",
        "offer": "хочет трахнуть вас в рот",
        "emoji": "🍆👄",
        "accept": "трахнул в рот",
    },
    {
        "id": "46",
        "title": "Потрахаться на улице 🌳🔞",
        "description": "NSFW",
        "offer": "хочет потрахаться с вами на улице",
        "emoji": "🌳🔞",
        "accept": "потрахался с вами на улице",
    },
    {
        "id": "47",
        "title": "Потрахаться в машине 🚗🔞",
        "description": "NSFW",
        "offer": "хочет потрахаться с вами в машине",
        "emoji": "🚗🔞",
        "accept": "потрахался с вами в машине",
    },
    {
        "id": "48",
        "title": "Кончить на грудь 💦🍒",
        "description": "NSFW",
        "offer": "хочет кончить вам на грудь",
        "emoji": "💦🍒",
        "accept": "кончил на грудь",
    },
    {
        "id": "49",
        "title": "Заняться в ванной 🛁🔞",
        "description": "NSFW",
        "offer": "хочет заняться с вами в ванной",
        "emoji": "🛁🔞",
        "accept": "занялся с вами в ванной",
    },
    {
        "id": "50",
        "title": "Трахнуться перед зеркалом 🪞🔞",
        "description": "NSFW",
        "offer": "хочет трахнуться с вами перед зеркалом",
        "emoji": "🪞🔞",
        "accept": "трахнулся с вами перед зеркалом",
    },
    {
        "id": "51",
        "title": "Помастурбировать вместе 💦😛",
        "description": "NSFW",
        "offer": "хочет помастурбировать вместе с вами",
        "emoji": "💦😛",
        "accept": "помастурбировал вместе с вами",
    },
    {
        "id": "52",
        "title": "Надеть ошейник 🎀",
        "description": "NSFW",
        "offer": "хочет надеть на вас ошейник",
        "emoji": "🎀",
        "accept": "надел ошейник",
    },
    {
        "id": "53",
        "title": "Подчинить себе 😈",
        "description": "NSFW",
        "offer": "хочет подчинить вас себе",
        "emoji": "😈",
        "accept": "подчинил себе",
    },
    {
        "id": "54",
        "title": "Трахнуться страстно 🔥",
        "description": "NSFW",
        "offer": "хочет трахнуться с вами страстно",
        "emoji": "🔥",
        "accept": "трахнулся страстно",
    },
    {
        "id": "55",
        "title": "Провести ночь вместе 🌙",
        "description": "NSFW",
        "offer": "хочет провести с вами ночь",
        "emoji": "🌙",
        "accept": "провёл ночь вместе с вами",
    },
    {
        "id": "56",
        "title": "Связать по рукам и ногам 🪢🔞",
        "description": "NSFW",
        "offer": "хочет связать вас по рукам и ногам",
        "emoji": "🪢🔞",
        "accept": "связал по рукам и ногам",
    },
    {
        "id": "57",
        "title": "Облизать губы 🫦",
        "description": "NSFW",
        "offer": "хочет облизать вам губы",
        "emoji": "🫦",
        "accept": "облизал губы",
    },
    {
        "id": "58",
        "title": "Довести до оргазма 💫",
        "description": "NSFW",
        "offer": "хочет довести вас до оргазма",
        "emoji": "💫",
        "accept": "довёл до оргазма",
    },
    {
        "id": "59",
        "title": "Поиграть с игрушками 🪤",
        "description": "NSFW",
        "offer": "хочет поиграть с вами с секс-игрушками",
        "emoji": "🪤",
        "accept": "поиграл с игрушками",
    },
    {
        "id": "60",
        "title": "Потрахаться в позе 69 🔞",
        "description": "NSFW",
        "offer": "хочет потрахаться с вами в позе 69",
        "emoji": "🔞",
        "accept": "потрахался в позе 69",
    },
    {
        "id": "61",
        "title": "Смотреть как вы мастурбируете 👁️",
        "description": "NSFW",
        "offer": "хочет смотреть как вы мастурбируете",
        "emoji": "👁️",
        "accept": "смотрел как вы мастурбируете",
    },
    {
        "id": "62",
        "title": "Остаться ночевать 💤",
        "description": "Предложить остаться ночевать",
        "offer": "хочет остаться у вас ночевать",
        "emoji": "💤",
        "accept": "остался у вас ночевать",
    },
    {
        "id": "63",
        "title": "Ролевые игры 🎭",
        "description": "NSFW",
        "offer": "хочет поиграть с вами в ролевые игры",
        "emoji": "🎭",
        "accept": "поиграл в ролевые игры",
    },
    {
        "id": "64",
        "title": "Сфоткать голой(ым) 📸",
        "description": "NSFW",
        "offer": "хочет сфотографировать вас голой(ым)",
        "emoji": "📸",
        "accept": "сфотографировал голой(ым)",
    },
    {
        "id": "65",
        "title": "Трахнуть очень грубо 🌶️",
        "description": "NSFW",
        "offer": "хочет очень грубо трахнуть вас",
        "emoji": "🌶️",
        "accept": "очень грубо трахнул",
    },
    {
        "id": "66",
        "title": "Поставить на четвереньки 🐾",
        "description": "NSFW",
        "offer": "хочет поставить вас на четвереньки",
        "emoji": "🐾",
        "accept": "поставил на четвереньки",
    },
    {
        "id": "67",
        "title": "Дать пощёчину 👋",
        "description": "NSFW",
        "offer": "хочет дать вам пощёчину",
        "emoji": "👋",
        "accept": "дал пощёчину",
    },
    {
        "id": "68",
        "title": "Взять за горло ✊",
        "description": "NSFW",
        "offer": "хочет взять вас за горло",
        "emoji": "✊",
        "accept": "взял за горло",
    },
    {
        "id": "69",
        "title": "Шлёпать до красноты 👋🍑",
        "description": "NSFW",
        "offer": "хочет шлёпать вас до красноты",
        "emoji": "👋🍑",
        "accept": "шлёпал до красноты",
    },
    {
        "id": "70",
        "title": "Привязать к кровати 🛌🪢",
        "description": "NSFW",
        "offer": "хочет привязать вас к кровати",
        "emoji": "🛌🪢",
        "accept": "привязал к кровати",
    },
    {
        "id": "71",
        "title": "Заставить попросить 🙏😈",
        "description": "NSFW",
        "offer": "хочет заставить вас попросить",
        "emoji": "🙏😈",
        "accept": "заставил попросить",
    },
    {
        "id": "72",
        "title": "Использовать как хочет 😈",
        "description": "NSFW",
        "offer": "хочет использовать вас как хочет",
        "emoji": "😈",
        "accept": "использовал как хотел",
    },
    {
        "id": "73",
        "title": "Снять лифчик 👙",
        "description": "NSFW",
        "offer": "хочет снять с вас лифчик",
        "emoji": "👙",
        "accept": "снял лифчик",
    },
    {
        "id": "74",
        "title": "Зажать между ног 🦵",
        "description": "NSFW",
        "offer": "хочет зажать вас между ног",
        "emoji": "🦵",
        "accept": "зажал между ног",
    },
    {
        "id": "75",
        "title": "Взять за волосы и нагнуть ✊💇",
        "description": "NSFW",
        "offer": "хочет взять вас за волосы и нагнуть",
        "emoji": "✊💇",
        "accept": "взял за волосы и нагнул",
    },
    {
        "id": "76",
        "title": "Загнуть через колено 🦵🍑",
        "description": "NSFW",
        "offer": "хочет загнуть вас через колено",
        "emoji": "🦵🍑",
        "accept": "загнул через колено",
    },
    {
        "id": "77",
        "title": "Сделать своей игрушкой 🎀😈",
        "description": "NSFW",
        "offer": "хочет сделать вас своей игрушкой",
        "emoji": "🎀😈",
        "accept": "сделал своей игрушкой",
    },
    {
        "id": "78",
        "title": "Завязать глаза 👁️😈",
        "description": "NSFW",
        "offer": "хочет завязать вам глаза",
        "emoji": "👁️😈",
        "accept": "завязал глаза",
    },
    {
        "id": "79",
        "title": "Пристегнуть к стулу 🔗",
        "description": "NSFW",
        "offer": "хочет пристегнуть вас к стулу",
        "emoji": "🔗",
        "accept": "пристегнул к стулу",
    },
    {
        "id": "80",
        "title": "Приказать молчать 🤐",
        "description": "NSFW",
        "offer": "хочет приказать вам молчать",
        "emoji": "🤐",
        "accept": "приказал молчать",
    },
    {
        "id": "81",
        "title": "Сорвать одежду 🩱",
        "description": "NSFW",
        "offer": "хочет сорвать с вас одежду",
        "emoji": "🩱",
        "accept": "сорвал одежду",
    },
    {
        "id": "82",
        "title": "Уложить и не отпускать 😈🛌",
        "description": "NSFW",
        "offer": "хочет уложить вас и не отпускать",
        "emoji": "😈🛌",
        "accept": "уложил и не отпустил",
    },
    {
        "id": "83",
        "title": "Сделать своей рабыней 🔞😈",
        "description": "NSFW",
        "offer": "хочет сделать вас своей рабыней",
        "emoji": "🔞😈",
        "accept": "сделал своей рабыней",
    },
    {
        "id": "84",
        "title": "Поставить на колени перед собой 🛐😈",
        "description": "NSFW",
        "offer": "хочет поставить вас на колени перед собой",
        "emoji": "🛐😈",
        "accept": "поставил на колени перед собой",
    },
    {
        "id": "85",
        "title": "Полностью подчинить 😈🔞",
        "description": "NSFW",
        "offer": "хочет полностью подчинить вас себе",
        "emoji": "😈🔞",
        "accept": "полностью подчинил себе",
    },
    {
        "id": "89",
        "title": "Подрочить пальцами (лесби) 🌸🫵",
        "description": "NSFW 18+",
        "offer": "хочет подрочить тебе пальцами по-лесбийски",
        "emoji": "🌸🫵",
        "accept": "подрочила пальцами по-лесбийски",
    },
    {
        "id": "91",
        "title": "Трахнуть страпоном (лесби) 🔞👭",
        "description": "NSFW 18+",
        "offer": "хочет трахнуть тебя страпоном",
        "emoji": "🔞👭",
        "accept": "трахнула страпоном",
    },
    {
        "id": "92",
        "title": "Надеть страпон (лесби) 🎀👭",
        "description": "NSFW 18+",
        "offer": "хочет надеть страпон и заняться с тобой",
        "emoji": "🎀👭",
        "accept": "надела страпон и занялась",
    },
]

async def inline_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.inline_query.from_user
    username = user.username or user.first_name
    user_id = user.id
    query_text = (update.inline_query.query or "").strip().lower()

    if query_text:
        filtered = [a for a in ACTIONS if query_text in a["title"].lower() or query_text in a["offer"].lower()]
    else:
        filtered = ACTIONS

    filtered = filtered[:50]

    results = []
    for action in filtered:
        text = f'{action["emoji"]} | <a href="tg://user?id={user_id}">@{username}</a> {action["offer"]}'
        keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("Принять", callback_data=f'yes:{action["id"]}:{user_id}:{username}'),
                InlineKeyboardButton("Отклонить", callback_data=f'no:{action["id"]}:{user_id}:{username}')
            ]
        ])
        results.append(InlineQueryResultArticle(
            id=action["id"],
            title=action["title"],
            description=action["description"],
            input_message_content=InputTextMessageContent(text, parse_mode=ParseMode.HTML),
            reply_markup=keyboard,
        ))

    await update.inline_query.answer(results, cache_time=0)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    parts = query.data.split(":")
    action_type = parts[0]
    action_id = parts[1]
    alice_id = parts[2]
    alice_name = parts[3]

    clicker = query.from_user
    clicker_name = clicker.username or clicker.first_name
    clicker_id = clicker.id

    action = next((a for a in ACTIONS if a["id"] == action_id), None)

    if action_type == "yes" and action:
        text = f'{action["emoji"]} | <a href="tg://user?id={alice_id}">@{alice_name}</a> {action["accept"]} <a href="tg://user?id={clicker_id}">@{clicker_name}</a>'
    else:
        text = f'❌ | <a href="tg://user?id={clicker_id}">@{clicker_name}</a> отказался'

    await query.edit_message_text(text, parse_mode=ParseMode.HTML)

if __name__ == '__main__':
    keep_alive()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(InlineQueryHandler(inline_query))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling(allowed_updates=["inline_query", "callback_query"])
