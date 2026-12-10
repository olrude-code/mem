import telebot
from telebot import types

bot = telebot.TeleBot('9177796985:AAHiFYUekjNmXkfm56bfNEVm_6jRxhwxfCs')

# ================= ВОПРОСЫ =================
questions = [
    {
        "text": "Как ты реагируешь, когда всё идёт не по плану?",
        "options": [
            {"text": "Улыбаюсь и ловлю волну", "score": 11},
            {"text": "Ухожу в абсурд и свои мысли", "score": 12},
            {"text": "Стойко терплю и иду дальше", "score": 23},
            {"text": "Кричу что-то бессмысленное", "score": 0},
        ]
    },
    {
        "text": "Как ты знакомишься с новыми людьми?",
        "options": [
            {"text": "Громко: «Данил Колбасенко!»", "score": 2},
            {"text": "С иронией: «Муся, это ты?»", "score": 9},
            {"text": "Уверенно: «Я тебя могну»", "score": 19},
            {"text": "Молча иду своей дорогой", "score": 1},
        ]
    },
    {
        "text": "Что для тебя главное в интернете?",
        "options": [
            {"text": "Трогательные истории", "score": 7},
            {"text": "Позитив и эстетика", "score": 11},
            {"text": "Абсурд и ностальгия", "score": 12},
            {"text": "Странные теории и загадки", "score": 20},
        ]
    },
    {
        "text": "Твой девиз по жизни?",
        "options": [
            {"text": "Главное — не оставаться одному", "score": 7},
            {"text": "Just the Way You Are", "score": 11},
            {"text": "Тихо, не спеша, без суеты", "score": 12},
            {"text": "Я на вершине, Эверест — ничто", "score": 13},
        ]
    },
    {
        "text": "Как ты ведёшь себя в компании?",
        "options": [
            {"text": "Я звезда и душа компании", "score": 2},
            {"text": "Подшучиваю над всеми с иронией", "score": 9},
            {"text": "Уверенно заявляю о себе", "score": 19},
            {"text": "Стою в сторонке и наблюдаю", "score": 1},
        ]
    },
    {
        "text": "Что тебя мотивирует?",
        "options": [
            {"text": "Поддержка близких", "score": 7},
            {"text": "Мелочи вроде кофе и круассана", "score": 11},
            {"text": "Странные теории и абсурд", "score": 12},
            {"text": "Желание всё преодолеть", "score": 23},
        ]
    },
    {
        "text": "Как ты относишься к трендам?",
        "options": [
            {"text": "Кричу «сикс-севен» без повода", "score": 25},
            {"text": "Превращаю всё в мем", "score": 9},
            {"text": "Я сам тренд", "score": 19},
            {"text": "Мне всё равно, у меня своя гора", "score": 1},
        ]
    },
    {
        "text": "Твой идеальный вечер?",
        "options": [
            {"text": "Обниматься с плюшевым орангутаном", "score": 7},
            {"text": "Серфить под Just the Way You Are", "score": 11},
            {"text": "Смотреть советскую кинохронику про Черемшу", "score": 12},
            {"text": "Стоять под дождём с мечом", "score": 23},
        ]
    },
    {
        "text": "Как ты относишься к футболу?",
        "options": [
            {"text": "Боюсь Холанда", "score": 14},
            {"text": "Считаю Мбаппе диктатором", "score": 15},
            {"text": "Мне важнее Человек-паук vs Колобок", "score": 16},
            {"text": "Футбол — это про эмоции, как у Пиббла", "score": 11},
        ]
    },
    {
        "text": "Какой жанр контента тебе ближе?",
        "options": [
            {"text": "ИИ-сериалы про фрукты", "score": 10},
            {"text": "Ретро-игры и Зазеркалье", "score": 20},
            {"text": "Странные научные факты", "score": 22},
            {"text": "Мемы с пухососами", "score": 26},
        ]
    },
    {
        "text": "Что ты думаешь о нейросетях?",
        "options": [
            {"text": "Higgsfield-тренды — топ", "score": 22},
            {"text": "Обожаю ИИ-фрукты", "score": 10},
            {"text": "ИИ уже рисует мне кружочки", "score": 3},
            {"text": "Главное — мемы, а не технологии", "score": 9},
        ]
    },
    {
        "text": "Как ты закончишь этот день?",
        "options": [
            {"text": "«Вот такие дела, собачка»", "score": 18},
            {"text": "«Очень необычно, зайка»", "score": 17},
            {"text": "«Возьми телефон, детка»", "score": 6},
            {"text": "«А кто Эрмесовку-то взял штурмом?»", "score": 27},
        ]
    },
]

# ================= РЕЗУЛЬТАТЫ =================
meme_results = {
    0:  {"image": "images/ganvest.jpg",        "caption": "🗣️ **Фа ватафа пепе шнейне**! Ты — человек-абсурд."},
    1:  {"image": "images/penguin.jpg",        "caption": "🐧 **Пингвин-нигилист**. Ты — одиночка, идущий к своей горе."},
    2:  {"image": "images/danil.jpg",          "caption": "📢 **Данил Колбасенко**! Твоя непосредственность заражает всех."},
    3:  {"image": "images/samonadutie.jpg",    "caption": "🧥 **Самонадутие**. Ты — загадочная личность."},
    5:  {"image": "images/nishevost.jpg",      "caption": "🎭 **Нишевость**. Ты — загадочная нишевая личность."},
    6:  {"image": "images/toxys.jpg",          "caption": "📱 **«Возьми телефон, детка»**! Ты душевный и обаятельный."},
    7:  {"image": "images/punch.jpg",          "caption": "🧸 **Обезьянка Панч**! Ты добрый и стойкий."},
    9:  {"image": "images/musya.jpg",          "caption": "🐯 **«Муся, это ты?»** — ироничный наблюдатель."},
    10: {"image": "images/fruits.jpg",         "caption": "🍓 **ИИ-сериалы про фрукты**! Ты любишь драмы."},
    11: {"image": "images/surfer.jpg",         "caption": "🏄 **Пиббл**! Ты невозмутим в хаосе."},
    12: {"image": "images/cheremsha.jpg",      "caption": "🦁 **Черемша**! Тихо, не спеша, без суеты."},
    13: {"image": "images/everest.jpg",        "caption": "🏔️ **Гора Эверест на фоне меня**!"},
    14: {"image": "images/haaland.jpg",        "caption": "😨 **Эрлинг Холанд пугается**!"},
    15: {"image": "images/mbappe.jpg",         "caption": "👑 **Мбаппе-диктатор**!"},
    16: {"image": "images/spiderkolobok.jpg",  "caption": "🕷️ **Человек-паук vs Колобок**!"},
    17: {"image": "images/zaika.jpg",          "caption": "🌟 **Очень необычно, зайка**."},
    18: {"image": "images/sobachka.jpg",       "caption": "🐶 **«Вот такие дела, собачка»**."},
    19: {"image": "images/mognu.jpg",          "caption": "💪 **«Я тебя могну»**!"},
    20: {"image": "images/zazerkalie.jpg",     "caption": "🪞 **Зазеркалье**!"},
    22: {"image": "images/higgsfield.jpg",     "caption": "🎬 **Higgsfield-тренды**!"},
    23: {"image": "images/knight.jpg",         "caption": "⚔️ **Котенок-рыцарь**!"},
    24: {"image": "images/aerogrill.jpg",      "caption": "🍳 **Аэрогрильный образ жизни**!"},
    25: {"image": "images/sixseven.jpg",       "caption": "6️⃣7️⃣ **«Сикс-севен»**!"},
    26: {"image": "images/puhososy.jpg",       "caption": "🤖 **Пухососы**!"},
    27: {"image": "images/ermesovka.jpg",      "caption": "👜 **Гермесовка**!"},
}

user_data = {}

# ================= ХЕНДЛЕРЫ =================
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    user_data[user_id] = {"q_index": 0, "scores": []}
    bot.send_message(user_id, "Привет! Давай узнаем, какой ты мем 2026 года. Отвечай честно!")
    send_question(user_id)

def send_question(user_id):
    if user_id not in user_data:
        user_data[user_id] = {"q_index": 0, "scores": []}
    data = user_data[user_id]
    q_index = data["q_index"]

    if q_index < len(questions):
        q = questions[q_index]
        markup = types.InlineKeyboardMarkup(row_width=1)
        for i, option in enumerate(q["options"]):
            cb = f"ans_{q_index}_{i}_{option['score']}"
            markup.add(types.InlineKeyboardButton(text=option["text"], callback_data=cb))
        bot.send_message(user_id, f"Вопрос {q_index + 1}/{len(questions)}: {q['text']}", reply_markup=markup)
    else:
        show_result(user_id)

@bot.callback_query_handler(func=lambda call: call.data.startswith('ans_'))
def handle_answer(call):
    user_id = call.from_user.id
    if user_id not in user_data:
        user_data[user_id] = {"q_index": 0, "scores": []}
    data = user_data[user_id]
    parts = call.data.split('_')
    score = int(parts[-1])
    data["scores"].append(score)
    data["q_index"] += 1
    bot.answer_callback_query(call.id)
    bot.delete_message(user_id, call.message.message_id)
    send_question(user_id)

@bot.callback_query_handler(func=lambda call: call.data == 'restart')
def restart(call):
    user_id = call.from_user.id
    bot.answer_callback_query(call.id)
    bot.delete_message(user_id, call.message.message_id)
    user_data[user_id] = {"q_index": 0, "scores": []}
    bot.send_message(user_id, "Поехали снова!")
    send_question(user_id)

def show_result(user_id):
    data = user_data[user_id]
    scores = data["scores"]
    final_score = max(set(scores), key=scores.count)
    result = meme_results.get(final_score, meme_results[7])
    image_path = result["image"]
    caption = result["caption"]

    try:
        with open(image_path, 'rb') as photo:
            bot.send_photo(user_id, photo, caption=caption, parse_mode='Markdown')
    except FileNotFoundError:
        bot.send_message(user_id, f"⚠️ Не найден файл `{image_path}`. Твой результат: {caption}",
                         parse_mode='Markdown')

    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(types.InlineKeyboardButton(text="📸 Подписаться в Instagram", url="https://instagram.com/aleh_rudzin"))
    markup.add(types.InlineKeyboardButton(text="🔁 Пройти заново", callback_data="restart"))
    bot.send_message(
        user_id,
        "Еу, если понравилось, то подпишись на меня) Тебе не сложно, а мне приятно)\n\n👉 @aleh_rudzin",
        reply_markup=markup
    )

    del user_data[user_id]

if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()