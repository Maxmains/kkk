class cat:
    def __init__(self, color,name):
        self.color = color
        self.name = name
        self.wantWatter = 1
        self.hungru = 1
        self.love = 1

        self.step = 0

    def eat(self):
        self.hungru +=1
        print("Вы дали Рыба коту, + 1 сытость")
        self._endStep()

    def drink(self):
        self.wantWatter +=1
        print("Вы дали воду коту, + 1 жажда")
        self._endStep()

    def loove(self):
        self.love +=1
        print("Вы погладили кота, + 1 гладильность")
        self._endStep()

    def _endStep(self):
        self.step += 1

        if self.step % 5 == 0:
            print("\n" + "=" * 50)
            print("Прошло",self.step ,"ходов. Все характеристики уменьшены на 1")
            print("\n" + "=" * 50)

            self.hungru -=1
            self.love -=1
            self.wantWatter -=1

        self.status()

    def status(self):
        print("\n" + "=" * 50)
        print("Текущее состаяние котенка ",self.color," с цветом ",self.name)
        print("Жажда :", self.wantWatter)
        print("Голод :", self.hungru)
        print("Глаженность :", self.love)
        print("Прожито дней:",self.step/5)
        print("\n" + "=" * 50)

    def gameOver(self):
        if self.hungru <= 0 or self.love <= 0 or self.wantWatter <=0:
            print("\n" + "/" * 50)
            print("\n" + "/" * 50)
            print("ТЫ ОТВРАТИТЕЛЕН")
            print("котенок по имени ", self.name, " с цветом ", self.color, "УМЕР ПО ТВОЕЙ ВИНЕ")
            print("Прожито дней:",self.step/5)
            print("Причина смерти:")

            if self.wantWatter <= 0:
                print("Жажда")
            elif self.hungru <= 0:
                print("Голод")
            elif self.love <= 0:
                print("Отсутствие любви")

            print("\n" + "/" * 50)
            print("\n" + "/" * 50)
            return 1

print("\n" + "=" * 50)
print("ДОБРО ПОЖАЛОВАТЬ В ИГРУ КОТОГОЧИ")
print("\n" + "=" * 50)
print()
print("Напиште цвет своего питомца:")
color = input()
print()
print("Напишите имя своего питомца:")
name = input()

kitten1 = cat(color,name)

while True:
    print("\n" + "=" * 40)
    print("Что вы хотите сделать?")
    print("1. Покормить котёнка")
    print("2. Дать воды котёнку")
    print("3. Погладить котёнка")
    print("4. Выйти из игры")

    choice = input("\nВыберите действие (1-5): ")

    if choice == "1":
        kitten1.eat()
    elif choice == "2":
        kitten1.drink()
    elif choice == "3":
        kitten1.loove()
    elif choice == "4":
        print("\nСпасибо за вашу работу! До свидания!")
        break
    else:
        print("\nНеверный выбор. Пожалуйста, выберите действие от 1 до 5.")
        continue

    if kitten1.gameOver() == 1:
        break