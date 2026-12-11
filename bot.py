import telebot
from telebot import types

bot = telebot.TeleBot('9177796985:AAHiFYUekjNmXkfm56bfNEVm_6jRxhwxfCs')

# ==========================================
# 1. ГРУППЫ МЕМОВ (5 УРОВНЕЙ)
# ==========================================
meme_groups = {
    "calm": {
        "memes": [
            {"image": "images/surfer.jpg", "caption": "🏄 **Пиббл**! Ты невозмутим в хаосе."},
            {"image": "images/cheremsha.jpg", "caption": "🦁 **Черемша**! Тихо, не спеша."},
            {"image": "images/zaika.jpg", "caption": "🌟 **Очень необычно, зайка**."},
            {"image": "images/nishevost.jpg", "caption": "🎭 **Нишевость**."},
            {"image": "images/fruits.jpg", "caption": "🍓 **ИИ-сериалы про фрукты**!"},
        ]
    },
    "cozy": {
        "memes": [
            {"image": "images/samonadutie.jpg", "caption": "🧥 **Самонадутие**."},
            {"image": "images/toxys.jpg", "caption": "📱 **«Возьми телефон, детка»**!"},
            {"image": "images/sobachka.jpg", "caption": "🐶 **«Вот такие дела, собачка»**."},
            {"image": "images/aerogrill.jpg", "caption": "🍳 **Аэрогрильный образ жизни**!"},
            {"image": "images/punch.jpg", "caption": "🧸 **Обезьянка Панч**!"},
        ]
    },
    "ironic": {
        "memes": [
            {"image": "images/musya.jpg", "caption": "🐯 **«Муся, это ты?»**"},
            {"image": "images/higgsfield.jpg", "caption": "🎬 **Higgsfield-тренды**!"},
            {"image": "images/mognu.jpg", "caption": "💪 **«Я тебя могну»**!"},
            {"image": "images/mbappe.jpg", "caption": "👑 **Мбаппе-диктатор**!"},
            {"image": "images/puhososy.jpg", "caption": "🤖 **Пухососы**!"},
        ]
    },
    "drive": {
        "memes": [
            {"image": "images/danil.jpg", "caption": "📢 **Данил Колбасенко**!"},
            {"image": "images/spiderkolobok.jpg", "caption": "🕷️ **Человек-паук vs Колобок**!"},
            {"image": "images/everest.jpg", "caption": "🏔️ **Гора Эверест на фоне меня**!"},
            {"image": "images/haaland.jpg", "caption": "😨 **Эрлинг Холанд пугается**!"},
            {"image": "images/ermesovka.jpg", "caption": "👜 **Гермесовка**!"},
        ]
    },
    "chaos": {
        "memes": [
            {"image": "images/ganvest.jpg", "caption": "🗣️ **Фа ватафа пепе шнейне**!"},
            {"image": "images/knight.jpg", "caption": "⚔️ **Котенок-рыцарь**!"},
            {"image": "images/penguin.jpg", "caption": "🐧 **Пингвин-нигилист**!"},
            {"image": "images/zazerkalie.jpg", "caption": "🪞 **Зазеркалье**!"},
            {"image": "images/sixseven.jpg", "caption": "6️⃣7️⃣ **«Сикс-севен»**!"},
        ]
    }
}

# ==========================================
# 2. ВОПРОСЫ НА УРОВЕНЬ (1-2)
# ==========================================
level_questions = [
    {
        "text": "Как бы вы описали свой год?",
        "options": [
            {"text": "Спокойно", "group": "calm"},
            {"text": "Уютно", "group": "cozy"},
            {"text": "Странно", "group": "ironic"},
            {"text": "Насыщенно", "group": "drive"},
            {"text": "Пипец", "group": "chaos"},
        ]
    },
    {
        "text": "Что ты ждешь от следующего года?",
        "options": [
            {"text": "Спокойствия", "group": "calm"},
            {"text": "Тепла", "group": "cozy"},
            {"text": "Веселья", "group": "ironic"},
            {"text": "Энергии", "group": "drive"},
            {"text": "Чудес", "group": "chaos"},
        ]
    }
]

# ==========================================
# 3. ВОПРОСЫ НА МЕМ (3-12)
# ==========================================
detail_questions = [
    {
        "text": "Что бы ты выбрал на завтрак?",
        "options": [
            {"text": "Всего да побольше, чтобы зарядиться энергией", "meme_index": 0},
            {"text": "Овсянка", "meme_index": 1},
            {"text": "Я не завтракаю", "meme_index": 2},
            {"text": "Что найду в холодильнике", "meme_index": 3},
            {"text": "Мое утро начинается с кофе", "meme_index": 4},
        ]
    },
    {
        "text": "Твой любимый жанр кино?",
        "options": [
            {"text": "Ужасы", "meme_index": 0},
            {"text": "Мелодрамы", "meme_index": 1},
            {"text": "Комедии", "meme_index": 2},
            {"text": "Боевики", "meme_index": 3},
            {"text": "Авторское", "meme_index": 4},
        ]
    },
    {
        "text": "Что ты делаешь, когда тебе грустно?",
        "options": [
            {"text": "Ем", "meme_index": 0},
            {"text": "Шучу", "meme_index": 1},
            {"text": "Иду в зал", "meme_index": 2},
            {"text": "Слушаю громкую музыку", "meme_index": 3},
            {"text": "Общаюсь с кем-нибудь", "meme_index": 4},
        ]
    },
    {
        "text": "Как ты относишься к незнакомцам?",
        "options": [
            {"text": "Дружелюбно", "meme_index": 0},
            {"text": "Настороженно", "meme_index": 1},
            {"text": "С иронией", "meme_index": 2},
            {"text": "С интересом", "meme_index": 3},
            {"text": "Мне всё равно", "meme_index": 4},
        ]
    },
    {
        "text": "Твой стиль в одежде?",
        "options": [
            {"text": "Удобный", "meme_index": 0},
            {"text": "Уютный", "meme_index": 1},
            {"text": "Стильный", "meme_index": 2},
            {"text": "Спортивный", "meme_index": 3},
            {"text": "Деловой", "meme_index": 4},
        ]
    },
    {
        "text": "Что для тебя лучший отдых?",
        "options": [
            {"text": "Тишина", "meme_index": 0},
            {"text": "Пижамная вечеринка", "meme_index": 1},
            {"text": "Тусовка", "meme_index": 2},
            {"text": "Спорт", "meme_index": 3},
            {"text": "Путешествие", "meme_index": 4},
        ]
    },
    {
        "text": "Как ты принимаешь решения?",
        "options": [
            {"text": "Долго думаю и все взвешиваю", "meme_index": 0},
            {"text": "Первое что приходит в голову", "meme_index": 1},
            {"text": "Советуюсь с другими", "meme_index": 2},
            {"text": "Каждый раз по-разному", "meme_index": 3},
            {"text": "Делаю расклад таро", "meme_index": 4},
        ]
    },
    {
        "text": "Что ты делаешь в очереди?",
        "options": [
            {"text": "Жду молча", "meme_index": 0},
            {"text": "Мечтаю", "meme_index": 1},
            {"text": "Зависаю в интернете", "meme_index": 2},
            {"text": "Рассматриваю людей", "meme_index": 3},
            {"text": "Бешусь", "meme_index": 4},
        ]
    },
    {
        "text": "Твой любимый звук?",
        "options": [
            {"text": "Звук денег", "meme_index": 0},
            {"text": "Звук открывающейся бутылочки", "meme_index": 1},
            {"text": "Смех близкого человека", "meme_index": 2},
            {"text": "Тишина", "meme_index": 3},
            {"text": "Любимая музыка", "meme_index": 4},
        ]
    },
    {
        "text": "Какая у тебя стихия?",
        "options": [
            {"text": "Вода", "meme_index": 0},
            {"text": "Земля", "meme_index": 1},
            {"text": "Воздух", "meme_index": 2},
            {"text": "Огонь", "meme_index": 3},
            {"text": "Я не верю в это", "meme_index": 4},
        ]
    }
]

user_data = {}

# ==========================================
# 4. ХЕНДЛЕРЫ
# ==========================================

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    user_data[user_id] = {
        "stage": "level",
        "q_index": 0, 
        "group": None,
        "meme_counts": {} # Словарь для подсчета индексов: {0: 3, 1: 1, ...}
    }
    bot.send_message(user_id, "Привет! Давай узнаем, какой ты мем 2026 года. Ответь на пару вопросов для начала.")
    send_level_question(user_id)

def send_level_question(user_id):
    data = user_data[user_id]
    q_index = data["q_index"]
    
    if q_index < len(level_questions):
        q = level_questions[q_index]
        markup = types.InlineKeyboardMarkup(row_width=1)
        for i, option in enumerate(q["options"]):
            cb = f"lvl_{q_index}_{i}"
            markup.add(types.InlineKeyboardButton(text=option["text"], callback_data=cb))
        bot.send_message(user_id, f"Вопрос {q_index + 1}/12: {q['text']}", reply_markup=markup)
    else:
        data["stage"] = "detail"
        data["q_index"] = 0
        send_detail_question(user_id)

def send_detail_question(user_id):
    data = user_data[user_id]
    q_index = data["q_index"]
    
    if q_index < len(detail_questions):
        q = detail_questions[q_index]
        markup = types.InlineKeyboardMarkup(row_width=1)
        for i, option in enumerate(q["options"]):
            cb = f"det_{q_index}_{i}"
            markup.add(types.InlineKeyboardButton(text=option["text"], callback_data=cb))
        bot.send_message(user_id, f"Вопрос {q_index + 3}/12: {q['text']}", reply_markup=markup)
    else:
        show_result(user_id)

@bot.callback_query_handler(func=lambda call: call.data.startswith('lvl_'))
def handle_level_answer(call):
    user_id = call.from_user.id
    data = user_data[user_id]
    _, q_idx, opt_idx = call.data.split('_')
    
    group_key = level_questions[int(q_idx)]["options"][int(opt_idx)]["group"]
    # Уровень определяется вторым вопросом (он как бы перезаписывает первый)
    data["group"] = group_key
    data["q_index"] += 1
    
    bot.answer_callback_query(call.id)
    bot.delete_message(user_id, call.message.message_id)
    send_level_question(user_id)

@bot.callback_query_handler(func=lambda call: call.data.startswith('det_'))
def handle_detail_answer(call):
    user_id = call.from_user.id
    data = user_data[user_id]
    _, q_idx, opt_idx = call.data.split('_')
    
    meme_index = detail_questions[int(q_idx)]["options"][int(opt_idx)]["meme_index"]
    
    if meme_index not in data["meme_counts"]:
        data["meme_counts"][meme_index] = 0
    data["meme_counts"][meme_index] += 1
    
    data["q_index"] += 1
    
    bot.answer_callback_query(call.id)
    bot.delete_message(user_id, call.message.message_id)
    send_detail_question(user_id)

def show_result(user_id):
    data = user_data[user_id]
    group_key = data["group"]
    meme_counts = data["meme_counts"]
    
    # Находим индекс (от 0 до 4), который набрал больше всего голосов
    if not meme_counts:
        best_index = 0 # Страховка
    else:
        best_index = max(meme_counts, key=meme_counts.get)
        
    # Берем мем с этим индексом из выбранной группы
    result = meme_groups[group_key]["memes"][best_index]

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

@bot.callback_query_handler(func=lambda call: call.data == 'restart')
def restart(call):
    user_id = call.from_user.id
    bot.answer_callback_query(call.id)
    bot.delete_message(user_id, call.message.message_id)
    user_data[user_id] = {"stage": "level", "q_index": 0, "group": None, "meme_counts": {}}
    bot.send_message(user_id, "Поехали снова!")
    send_level_question(user_id)

if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()
