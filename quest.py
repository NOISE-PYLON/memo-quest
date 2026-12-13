import msvcrt

def prop():
    msvcrt.getch()

def end(ending):
    print(ending)
    prop()
    return "GAME_OVER"

def error():
    print("\nТакого выбора нету...")
    prop()

# Первая комната *~*

def first_room(name, inv):

    while True:
        choice = input(
            f"\nЗдравствуй {name}. Ты проснулся в большой комнате, ты видишь перед собой: "
            "\n1. Дверь \n2. Комод \n3. Окно \n4. Качалка\n\nЧто ты выберешь?: "
        ).strip().lower()

        actions = {
            "1": "door", "дверь": "door",
            "2": "komod", "комод": "komod", "камод": "komod",
            "3": "window", "окно": "window",
            "4": "gym", "качалка": "gym",
        }

        if choice in actions:
            return actions[choice]
        error()

def door_scene(name, inv):

    while True:
        choice = input("\nВы встали перед дверью, У вас есть выбор: \n1. Открыть \n2. Отойти \n\nКакой твой выбор?: ").strip().lower()

        if choice in ["1", "открыть"]:

            if "ключ" in inv:
                print("\nВы успешно прошли в комнату!")
                return "second_room"
            
            else:
                print("\nЧто-то мешает открыть, может вы найдёте что-то в комнате для открытия двери?")
                prop()

        elif choice in ["2", "отойти"]:
            print("\nТы отходишь...")
            prop()
            return "first_room"
        
        else:
            error()

def komod_scene(name, inv):

    while True:
        menu_key = "1. Взять ключ (пусто)" if "ключ" in inv else "1. Взять ключ"
        choice = input(f"\nТы залез в комод. Есть выбор: \n{menu_key} \n2. Выйти \n\nЧто ты выберешь?: ").strip().lower()

        if choice in ["1", "ключ", "взять ключ"]:

            if "ключ" in inv:
                print("\nУ вас уже есть ключ!")

            else:
                inv.append("ключ")
                print("\nВы успешно взяли ключ!")
            prop()

        elif choice in ["2", "выйти"]:
            print("\nВы вернулись обратно...")
            prop()
            return "first_room"
        
        else:
            error()

def window_scene(name, inv):

    print("\nНахуя вы посмотрели в окно?...")
    prop()
    return "first_room"

def gym_scene(name, inv):
    while True:

        menu_gym = "1. Качаться (нельзя)" if "power" in inv else "1. Качаться"
        choice = input(f"\nТы подошёл к качалке: \n{menu_gym} \n2. Выйти \n\nЧто ты выберешь?: ").strip().lower()

        if choice in ["1", "качаться"]:

            if "power" in inv:
                print("\nТы уже стал сильнее")

            else:
                inv.append("power")
                print("\nВы успешно стали сильнее!")
            prop()

        elif choice in ["2", "выйти"]:
            print("\nВы вернулись обратно...")
            prop()
            return "first_room"
        
        else:
            error()

# Вторая комната *~*

def second_room(name, inv):
    while True:

        choice = input(
            f"\n{name}, Вы находитесь во второй комнате! Ты видишь перед собой: "
            "\n1. Левая дверь \n2. Правая дверь \n3. Люк вниз \n4. Сундук \n\nКакой твой выбор?: "
        ).strip().lower()

        if choice in ["1", "левая", "левая дверь"]:
            return end("\nТы пошёл налево (изменщик). \nПосле открытия двери ты почувствовал очень приятный запах, помещение в которое вела дверь полностью наполнена дымом \nПосле того как дым рассеялся благодаря окну в первой комнате, ты увидел женскую задницу торчащую из сундука мимика \nЭто оказалась Фрирен \n\nКонцовка 1: Ты зашёл не в ту дверь...")

        elif choice in ["2", "правая", "правая дверь"]:

            if "power" not in inv:
                return end("\nКогда ты подошёл к правой двери... \nРЕЗКО ПОЯВИЛСЯ ОГРОМНЫЙ КИМ ЧИН ЫН И НАЧАЛ ПЫТАТЬСЯ СЛОВИТЬ ТЕБЯ ПАЛОЧКАМИ \nПО ИТОГУ ОН ТЕБЯ СЪЕДАЕТ... \n\nКонцовка 2: Тебя съел Ким Чин Ын...")
            
            else:
                return end("\nКогда ты подошёл к правой двери... \nРЕЗКО ПОЯВИЛСЯ ОГРОМНЫЙ КИМ ЧИН ЫН И НАЧАЛ ПЫТАТЬСЯ СЛОВИТЬ ТЕБЯ ПАЛОЧКАМИ \nНО ПО ИТОГУ ТЫ С ПОМОЩЬЮ МОЩНЫХ УКЛОНЕНИЙ СМОГ СБЕЖАТЬ ОТ НЕГО \nПОСЛЕ ПОБЕГА ТЫ УВИДЕЛ ВЕРТОЛЁТ NANINANINANINANI \nЗА НИМ ЛЕТЕЛ БОЛЬШОЙ ОГУРЧИК РИК С ПУТИНЫМ НА ГОЛОВЕ \nОКАЗАЛОСЬ ЧТО В САМОЛЁТЕ БЫЛ ЗЕЛЕНСКИЙ ВМЕСТЕ С ВЕРИТИ \n\nКонцовка 5: Ты выжил (наверное)")

        elif choice in ["3", "люк"]:
            return "hatch"

        elif choice in ["4", "сундук"]:
            return "chest"

        else:
            error()

def hatch_scene(name, inv):

    while True:
        choice = input("\nТы подошёл к люку, он был открыт, ты увидел там красивую принцессу. У тебя есть выбор: \n1. Помочь ей \n2. Оставить одну её бедну на голодну смерть (уйти) \n\nТвой выбор: ").strip().lower()

        if choice in ["1", "помочь"]:
            return end("\nТы решил ей помочь. \nКогда ты протянул ей руку, она тебя превратилась в свинку пепу и сделала из тебя бекон \n\nКонцовка 3: Человечий Бекон...")
        
        elif choice in ["2", "уйти"]:
            print("\nВот ты гандон...")
            prop()
            return "second_room"
        
        else:
            error()

def chest_scene(name, inv):

    while True:
        choice = input("\nТы подошёл к сундуку. Ты можешь: \n1. Открыть \n2. Уйти \n\nТвой выбор: ").strip().lower()

        if choice in ["1", "открыть"]:
            return end("\nТебя съели как ту девушку в левой комнате... \nКонцовка 4: Тебя съели...")
        
        elif choice in ["2", "уйти"]:
            print("\nТы отходишь...")
            prop()
            return "second_room"
        
        else:
            error()

SCENES = {
    "first_room": first_room,
    "door": door_scene,
    "komod": komod_scene,
    "window": window_scene,
    "gym": gym_scene,
    "second_room": second_room,
    "hatch": hatch_scene,
    "chest": chest_scene,
}

def play_game(name):
    inv = []
    current_scene = "first_room"

    while current_scene != "GAME_OVER":
        scene_func = SCENES[current_scene]
        current_scene = scene_func(name, inv)

name = input("Напиши своё имя: ")

while True:

    play_game(name)
    restart = input("\nХочешь сыграть ещё раз? (1. Да / 2. Нет): ").strip().lower()
    if restart not in ["1", "да"]:
        print("\nСпасибо за игру! Пока!")
        break
