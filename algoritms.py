import random

characters = [
    "Вредная девочка",
    "Мальчик из леса",
    "Биоволк",
    "3 супер качка",
    "Бабушка",
    "Петух"
]

print("Добро пожаловать в DnD!")

for i in range(6):
    print(i + 1, characters[i])

n = int(input("Выбери персонажа: "))
print("Ты выбрал", characters[n - 1])

while True:
    hp = int(input("ХП: "))
    mp = int(input("МП: "))
    luck = int(input("Удача: "))

    if hp + mp + luck == 10 and hp > 0 and mp >= 0 and luck >= 0:
        break
    print("Распредели 10 очков")

print("Ты проснулся в темном лесу")
print("Тебе нужно спасти деревню от монстра")

a = int(input("1. Деревня 2. Пещера: "))

if a == 1:
    print("Торговец дал тебе меч")
    damage = 4
    print("Ачивка: Путешественник")
else:
    print("Ты нашел лечебное зелье")
    hp += 5
    damage = 3
    print("Ачивка: Исследователь")

print("Ты встретил незнакомца")
a = int(input("1. Помочь 2. Пройти мимо: "))

if a == 1:
    mp += 2
    print("Ты получил 2 МП")
else:
    print("Ты пошел дальше")

print("Ты добрался до замка")
print("Из замка вышел монстр")

enemy = 25

for i in range(10):
    print("Ход", i + 1)
    print("ХП:", hp, "МП:", mp, "Удача:", luck)
    print("ХП монстра:", enemy)

    a = int(input("1. Бросить кубик 2. Защита: "))

    if a == 1:
        x = random.randint(1, 21)
        print("Выпало:", x)

        if x <= 2:
            hp -= 2
            print("Эпик фейл")
        elif x <= 5:
            print("Фейл")
        elif x <= 16:
            enemy -= damage
            print("Попал. Урон:", damage)
        elif x <= 19:
            enemy -= damage * 2
            print("Крит. Урон:", damage * 2)
        else:
            enemy -= damage * 3
            print("Эпик крит")
            print("Ачивка: Мастер удачи")

            if mp > 0 and enemy > 0:
                print("Выпала способность")
                print("1. Крик - 3 урона")
                print("2. Маскировка - 4 урона")
                print("3. Призыв стаи - 7 урона")
                print("4. Сильный удар - 10 урона")
                print("5. Регенерация - 6 урона")

                s = int(input("Выбери способность: "))

                if s == 1:
                    enemy -= 3
                elif s == 2:
                    enemy -= 4
                elif s == 3:
                    enemy -= 7
                elif s == 4:
                    enemy -= 10
                elif s == 5:
                    enemy -= 6

                if 1 <= s <= 5:
                    mp -= 1
                    print("Ачивка: Магия")
                else:
                    print("Неверный выбор")

            elif mp == 0:
                print("Нет маны")

    elif a == 2:
        print("Ты защитился")
        continue
    else:
        print("Неверный выбор")
        continue

    if enemy <= 0:
        print("Ты победил монстра и спас деревню")
        print("Ачивка: Герой деревни")
        print("Хорошая концовка")
        break

    if hp > 0:
        if random.randint(1, 21) > luck:
            hp -= 1
            print("Монстр нанес 1 урон")
        else:
            print("Ты увернулся")

    if hp <= 0:
        print("Ты погиб")
        print("Ачивка: Попробуй еще раз")
        print("Плохая концовка")
        break

else:
    print("Монстр сбежал")
    print("Ачивка: Выживший")
    print("Нейтральная концовка")

print("Конец игры")