import telebot
from telebot import types

bot = telebot.TeleBot('9177796985:AAHiFYUekjNmXkfm56bfNEVm_6jRxhwxfCs')

# ==========================================
# 1. ГРУППЫ МЕМОВ (5 УРОВНЕЙ)
# ==========================================
meme_groups = {
    "calm": {
        "memes": [
            {"image": "images/surfer.jpg", "caption": "🏄 **Пиббл**!\n\n«Ты ловишь волну, пока вокруг шторм. Твой уровень дзена зашкаливает: ты не паникуешь из-за дедлайнов и умеешь радоваться мелочам. В любой непонятной ситуации ты просто достаешь кофе и улыбаешься. Оставайся таким же невозмутимым!»"},
            {"image": "images/cheremsha.jpg", "caption": "🦁 **Черемша**!\n\n«Тихо, не спеша, без лишней суеты... Ты предпочитаешь уютный кокон и не любишь, когда нарушают твои границы. Твой юмор понятен только избранным, а странные вещи вызывают искренний интерес. Ты — загадочный обитатель своего собственного мира.»"},
            {"image": "images/zaika.jpg", "caption": "🌟 **Очень необычно, зайка**.\n\n«Твоя реакция на всё происходящее — универсальное «Очень необычно, зайка». Ты не тратишь нервы на глупости, а просто наблюдаешь за этим цирком со стороны. У тебя отличное чувство стиля и самоиронии, и ты знаешь, когда лучше просто промолчать.»"},
            {"image": "images/nishevost.jpg", "caption": "🎭 **Нишевость**.\n\n«Ты — обладатель сложной души и уникального вкуса. Пока все смотрят массовое кино, ты ищешь артхаус; пока все пьют латте, ты завариваешь чай из редких трав. Ты ценишь свою индивидуальность и не боишься быть непонятым. Это очень круто.»"},
            {"image": "images/fruits.jpg", "caption": "🍓 **ИИ-сериалы про фрукты**!\n\n«Твоя жизнь — это сплошное драматическое реалити-шоу, где страсти кипят не хуже, чем в сериалах про фрукты. Ты ценишь душевные истории, любишь посплетничать и обожаешь наблюдать за развитием сюжета. С тобой точно не соскучишься!»"},
        ]
    },
    "cozy": {
        "memes": [
            {"image": "images/samonadutie.jpg", "caption": "🧥 **Самонадутие**.\n\n«Ты — загадочная личность с необычными интересами. Тебя привлекает всё странное, нестандартное и немного нелепое. Ты умеешь находить удовольствие в вещах, которые обычные люди просто не замечают. Твой внутренний мир — это уютная комната с кучей странных сокровищ.»"},
            {"image": "images/toxys.jpg", "caption": "📱 **«Возьми телефон, детка»**!\n\n«Ты — душа компании с музыкальным слухом. Даже в самый скучный момент ты можешь включить любимый трек и устроить мини-вечеринку. Ты обаятельный, немного нелепый, но очень искренний. С тобой всегда тепло и весело.»"},
            {"image": "images/sobachka.jpg", "caption": "🐶 **«Вот такие дела, собачка»**.\n\n«Ты — идеальный слушатель и настоящий друг. Когда близким плохо, они идут к тебе, чтобы поплакаться в жилетку. Ты умеешь поддержать, не давая пустых советов, а просто разделяя чужую боль. А еще у тебя отличное чувство юмора, даже когда грустно.»"},
            {"image": "images/aerogrill.jpg", "caption": "🍳 **Аэрогрильный образ жизни**!\n\n«Ты — король уюта и домашней еды. Твой идеальный вечер — это что-то вкусненькое, приготовленное с душой, и любимый сериал. Ты ценишь простые радости жизни и не гонишься за показной роскошью. Главное — чтобы дома было тепло и вкусно пахло.»"},
            {"image": "images/punch.jpg", "caption": "🧸 **Обезьянка Панч**!\n\n«Ты — добрый и ранимый, но при этом очень стойкий. Даже когда весь мир против, ты держишься за свою «плюшевую игрушку» (будь то хобби или близкий человек) и веришь в лучшее. Твоя искренность и умение сопереживать делают тебя особенным.»"},
        ]
    },
    "ironic": {
        "memes": [
            {"image": "images/musya.jpg", "caption": "🐯 **«Муся, это ты?»**\n\n«Ты — ироничный наблюдатель. Ты умеешь найти смешное даже в самой абсурдной ситуации. «Муся, это ты?» — твой девиз по жизни. Ты не лезешь в драку, а просто стебешь всех со стороны, наслаждаясь шоу.»"},
            {"image": "images/higgsfield.jpg", "caption": "🎬 **Higgsfield-тренды**!\n\n«Ты — мастер коллабораций и абсурдных дуэтов. Ты обожаешь, когда соединяются несовместимые вещи, и находишь в этом высший пик комедии. Твой ум быстрый, а фантазия безгранична. Ты сам творишь тренды, даже если они кажутся безумными.»"},
            {"image": "images/mognu.jpg", "caption": "💪 **«Я тебя могну»**!\n\n«Ты — уверен в себе и знаешь себе цену. Ты не боишься заявить о своих достоинствах и любишь быть в центре внимания. Твой пофигизм и легкая дерзость заставляют окружающих восхищаться тобой (или завидовать). Ты — магнит для взглядов.»"},
            {"image": "images/mbappe.jpg", "caption": "👑 **Мбаппе-диктатор**!\n\n«Ты — прирожденный лидер. Ты точно знаешь, чего хочешь, и умеешь вести людей за собой. Иногда ты можешь казаться слишком строгим или самоуверенным, но это только потому, что ты хочешь сделать всё идеально. Власть тебе идет!»"},
            {"image": "images/puhososy.jpg", "caption": "🤖 **Пухососы**!\n\n«Ты веришь в утопию и в то, что технологии могут сделать мир лучше (или смешнее). Ты любишь замечать странные детали в обыденном и задаешься вопросами вроде «А что, если бы роботы собирали тополиный пух?». Твой разум всегда ищет новые идеи.»"},
        ]
    },
    "drive": {
        "memes": [
            {"image": "images/danil.jpg", "caption": "📢 **Данил Колбасенко**!\n\n«Ты — искренний и громкий. Твоя непосредственность заражает всех вокруг, а харизма не оставляет равнодушным никого. Ты не боишься громко заявить о себе (буквально). Ты — настоящий генератор позитива и энергии!»"},
            {"image": "images/spiderkolobok.jpg", "caption": "🕷️ **Человек-паук vs Колобок**!\n\n«Ты — эпичный кроссовер несовместимого. В тебе уживаются супергеройский драйв и любовь к русским сказкам. Ты любишь азарт, соревнования и не боишься вступать в бой с любым «Колобком» (то есть с любыми трудностями).»"},
            {"image": "images/everest.jpg", "caption": "🏔️ **Гора Эверест на фоне меня**!\n\n«Эверест на твоем фоне — ничто. Ты — самоуверенность во плоти. Ты привык быть на вершине и не собираешься никому уступать первенство. Твои амбиции огромны, и ты готов свернуть горы, чтобы доказать свою крутость.»"},
            {"image": "images/haaland.jpg", "caption": "😨 **Эрлинг Холанд пугается**!\n\n«Ты большой, сильный и немного пугающий своей целеустремленностью. Но внутри ты — добрый и искренний человек, который просто очень любит свое дело. Ты не сдаешься перед препятствиями и способен снести всё на своем пути к победе.»"},
            {"image": "images/ermesovka.jpg", "caption": "👜 **Гермесовка**!\n\n«Ты — настоящая баронесса-пулемётчица. Ты элегантна, но опасна. Ты привыкла брать от жизни всё (и даже больше). А кто Эрмесовку-то взял штурмом? Конечно же, ты! Никто не устоит перед твоим напором.»"},
        ]
    },
    "chaos": {
        "memes": [
            {"image": "images/ganvest.jpg", "caption": "🗣️ **Фа ватафа пепе шнейне**!\n\n«Ты — человек-абсурд. Твои слова не значат ничего, но звучат гениально. В твоей голове творится такой хаос, что обычные люди просто не успевают за тобой. Ты — воплощение современного интернета, и это прекрасно!»"},
            {"image": "images/knight.jpg", "caption": "⚔️ **Котенок-рыцарь**!\n\n«Ты — стойкий воин. Милый снаружи, но с железным стержнем внутри. Ты готов встретить любую бурю, будь то понедельник или поход к стоматологу. Твой дзен и готовность к бою делают тебя неостановимым.»"},
            {"image": "images/penguin.jpg", "caption": "🐧 **Пингвин-нигилист**!\n\n«Ты — одиночка, идущий к своей горе. Пока все бегут за модой, ты идешь своей дорогой, даже если она ведет в никуда. Ты не поддаешься панике и сохраняешь ледяное спокойствие. Твой путь уникален, даже если никто его не понимает.»"},
            {"image": "images/zazerkalie.jpg", "caption": "🪞 **Зазеркалье**!\n\n«Ты живешь в собственном лоре. Твоя фантазия не знает границ, а чувство юмора завязано на странных грибах, пушистых зверях и ожившей советской кинохронике. Ты смотришь на этот мир через искаженное зеркало, и там всегда весело.»"},
            {"image": "images/sixseven.jpg", "caption": "6️⃣7️⃣ **«Сикс-севен»**!\n\n«Ты — голос поколения альфа. Ты способен кричать «6-7» просто так, без повода и контекста. Ты любишь движуху, яркость и не боишься быть нелепым. Ты — энергия, хаос и чистое веселье в одном лице!»"},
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
        "meme_counts": {} 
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
    
    if not meme_counts:
        best_index = 0 
    else:
        best_index = max(meme_counts, key=meme_counts.get)
        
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
