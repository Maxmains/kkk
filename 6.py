class cat:
    def __init__(self, color, name):
        self.color = color
        self.name = name
        self.wantWater = 1
        self.hungry = 1
        self.love = 1
        self.step = 0
        self.alive = True

    def eat(self):
        if self.alive:
            self.hungry += 1
            print("Вы дали Рыба коту, + 1 сытость")
            self._endStep()
        else:
            print("Кот ", self.name," уже мёртв...")

    def drink(self):
        if self.alive:
            self.wantWater += 1
            print("Вы дали воду коту, + 1 жажда")
            self._endStep()
        else:
            print("Кот ", self.name, " уже мёртв...")

    def loove(self):
        if self.alive:
            self.love += 1
            print("Вы погладили кота, + 1 гладильность")
            self._endStep()
        else:
            print("Кот ", self.name," уже мёртв...")

    def _endStep(self):
        self.step += 1

        if self.step % 5 == 0:
            print("\n" + "=" * 50)
            print("Прошло" ,self.step, "ходов. Все характеристики", self.name," уменьшены на 1")
            print("=" * 50)

            self.hungry -= 1
            self.love -= 1
            self.wantWater -= 1

        self.status()

    def status(self):
        print("\n" + "=" * 50)
        print("Текущее состаяние котенка ", self.name, " с цветом ", self.color)
        if self.alive:
            print("Жажда :", self.wantWater)
            print("Голод :", self.hungry)
            print("Глаженность :", self.love)
            print("Прожито дней:", self.step / 5)
        else:
            status_text = "МЁРТВ"
        print("Прожито дней:", self.step / 5)
        print("=" * 50)

    def gameOver(self):
        if not self.alive:
            return False

        if self.hungry <= 0 or self.love <= 0 or self.wantWater <= 0:
            self.alive = False
            print("\n" + "/" * 50)
            print("ТЫ ОТВРАТИТЕЛЕН")
            print("котенок по имени ", self.name, " с цветом ", self.color, "УМЕР ПО ТВОЕЙ ВИНЕ")
            print("Прожито дней:", self.step / 5)
            print("Причина смерти:")

            if self.wantWater <= 0:
                print("Жажда")
            elif self.hungry <= 0:
                print("Голод")
            elif self.love <= 0:
                print("Отсутствие любви")

            print("\n" + "/" * 50)
            return True
        return False

    def is_alive(self):
        return self.alive


def create_cat():
    kittens = []
    print("\n" + "/" * 50)
    print("ДОБРО ПОЖАЛОВАТЬ В ИГРУ КОТОГОЧИ!")
    print("Создайте 5 котят")
    print("/" * 50)

    for i in range(5):
        print(f"\n--- Котёнок #{i + 1} ---")
        color = input("Цвет котёнка: ")
        name = input("Имя котёнка: ")
        kit = cat(color, name)
        kittens.append(kit)
        print("Котёнок ",name, " создан!")

    return kittens


def statuses(kittens):
    print("\n" + "/" * 50)
    print("СТАТУС ВСЕХ КОТЯТ:")
    print("/" * 50)

    alives = 0
    for i, kitten in enumerate(kittens, 1):
        if kitten.is_alive():
            alives += 1
            print(f"{i}. {kitten.name} ({kitten.color}) - ЖИВ")
        else:
            print(f"{i}. {kitten.name} ({kitten.color}) - МЁРТВ")

    print("Живых котят: ", alives)
    print("=" * 60)


kittens = create_cat()

while True:
    statuses(kittens)
    live_cat = []
    for x in kittens:
        if x.is_alive():
            live_cat.append(x)


    if len(live_cat) <= 0:
        print("\n" + "=" * 50)
        print("ВСЕ КОТЯТА УМЕРЛИ!")
        print("ИГРА ОКОНЧЕНА")
        print("=" * 50)
        break

    if kittens[0].is_alive():
        print("Это кот: ",kittens[0].name)
        print("1. Покормить")
        print("2. Напоить")
        print("3. Погладить")

        action = input("Выберите действие (1-3): ")

        if action == "1":
            kittens[0].eat()
        elif action == "2":
            kittens[0].drink()
        elif action == "3":
            kittens[0].loove()
        else:
            print("Неверный выбор!")

    if kittens[1].is_alive():
        print("Это кот: ",kittens[1].name)
        print("1. Покормить")
        print("2. Напоить")
        print("3. Погладить")

        action = input("Выберите действие (1-3): ")

        if action == "1":
            kittens[1].eat()
        elif action == "2":
            kittens[1].drink()
        elif action == "3":
            kittens[1].loove()
        elif action == "4":
            kittens[1].status()
        elif action == "5":
            continue
        else:
            print("Неверный выбор!")

    if kittens[2].is_alive():
        print("Это кот: ",kittens[2].name)
        print("1. Покормить")
        print("2. Напоить")
        print("3. Погладить")

        action = input("Выберите действие (1-3): ")

        if action == "1":
            kittens[2].eat()
        elif action == "2":
            kittens[2].drink()
        elif action == "3":
            kittens[2].loove()
        elif action == "4":
            kittens[2].status()
        elif action == "5":
            continue
        else:
            print("Неверный выбор!")

    if kittens[3].is_alive():
        print("Это кот: ",kittens[3].name)
        print("1. Покормить")
        print("2. Напоить")
        print("3. Погладить")

        action = input("Выберите действие (1-3): ")

        if action == "1":
            kittens[3].eat()
        elif action == "2":
            kittens[3].drink()
        elif action == "3":
            kittens[3].loove()
        elif action == "4":
            kittens[3].status()
        elif action == "5":
            continue
        else:
            print("Неверный выбор!")

    if kittens[4].is_alive():
        print("Это кот: ",kittens[4].name)
        print("1. Покормить")
        print("2. Напоить")
        print("3. Погладить")

        action = input("Выберите действие (1-3): ")

        if action == "1":
            kittens[4].eat()
        elif action == "2":
            kittens[4].drink()
        elif action == "3":
            kittens[4].loove()
        elif action == "4":
            kittens[4].status()
        elif action == "5":
            continue
        else:
            print("Неверный выбор!")

    for kitten in kittens:
        kitten.gameOver()




