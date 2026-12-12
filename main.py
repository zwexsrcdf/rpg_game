import sys
import random
from abc import ABC, abstractmethod
from operator import add
from charac import Character
from HR import Hero
from warri import Warrior
from mag import Mag
from ivent import Inventory
from ivent import Grindstone
from ivent import Mag_amulet
from ivent import Potion
from ivent import Mana_potion
from ENemy import Goblin
from ENemy import Orc
if __name__ == '__main__':
    while True:
        u = 1
        w = 1

        a = int(input('Выбурите героя:Воин(1) или Маг(2): '))
        if a == 1:
            personag = 'воин'
            personag = Warrior(name = personag)
            player_inventory = Inventory()
            player_grindstone = Grindstone()
            player_inventory.add_item(Potion())
            player_inventory.add_item(Potion())
            ver = random.randint(1,10)
            while ver > 3:
                ver = random.randint(1, 10)
                komn = random.randint(1, 3)
                if komn == 1:
                    print('Вы находитесь в каменной комнате ')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        print('Вы вошли в следующую комнату')
                        continue

                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Grindstone())
                            print('вы нашли точильный камень')
                            ww = int(input('Пойти дальше(1): '))
                            continue
                elif komn == 2:
                    print('ВЫ находитесь в коридоре')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        t = int(input('Пойти на право(1) , Пойти на лево(2): '))
                        continue


                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Grindstone())
                            print('вы нашли точильный камень')
                            ww = int(input('Пойти дальше(1): '))
                            continue
                else:
                    print('Вы находитесь в кирпичной комнате')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        print('Вы вошли в следующую комнату ')
                        continue


                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Grindstone())
                            print('вы нашли точильный камень')
                            ww = int(input('Пойти дальше(1): '))
                            continue
            print('Вы встретили гоблина!')
            b = int(input('Начать бой с гоблином(1) , Открыть инвентарь(2): '))
            if b == 2:
                player_inventory.open_inventory()
                c = int(input('Выпить лечебное зелье(1) , Использовать точильный камень(2) , Закрыть инвентарь(3): '))
                if c == 1:
                    player_inventory.use_item(personag)
                    print(player_inventory.use_item(personag))
                    b = 1
                if c == 2:
                    player_inventory.grindstone(Grindstone)
                    print(f'вы получнили баф к урону на 10')
                    b = 1
                if c == 3:
                    b = 1#tydd




            if b == 1:
                enemy = 'гоблин'
                enemy = Goblin(name = enemy , MaxHp = 60 , Damage = 10)
                while enemy.is_alive() == True:
                    b = int(input('Атаковать гоблина(1) , Открыть инвентарь(2) , Атаковать гоблина сильной атакой (3): '))

                    if b == 2:
                        player_inventory.open_inventory()
                        c = int(input('Выпить лечебное зелье(1) , Использовать точильный камень(2) , Закрыть инвентарь(3) : '))
                        if c == 1:
                            player_inventory.use_item(personag)
                            print(player_inventory.use_item(personag))
                            continue

                        if c == 2:
                            personag.Damage += player_grindstone.damage_buff
                            print(f'вы получнили баф к урону на {player_grindstone.damage_buff}')
                            continue
                        if c == 3:
                            continue
                    if b == 1:
                        print(f'вы нанесли гоблину {personag.Attack(enemy)} урона')
                        print(f'гоблин нанес вам {enemy.Attack(personag)} урона')
                    if b == 3:
                        if w == 1:
                            print(f'вы нанесли гоблину {personag.Special(enemy)} урона')
                            print(f'гоблин нанес вам {enemy.Attack(personag)} урона')
                            w -= 1
                        else:
                            print('Сильная атака не доступна')



                print('Вы убили гоблина!!!')

            ver2 = random.randint(1, 10)
            while ver2 > 3:
                ver2 = random.randint(1, 10)
                komn2 = random.randint(1, 3)
                if komn2 == 1:
                    print('Вы находитесь в каменной комнате ')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        print('Вы вошли в следующую комнату')
                        continue

                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Grindstone())
                            print('вы нашли точильный камень')
                            ww = int(input('Пойти дальше(1): '))
                            continue
                elif komn2 == 2:
                    print('ВЫ находитесь в коридоре')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        t = int(input('Пойти на право(1) , Пойти на лево(2): '))
                        continue

                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Grindstone())
                            print('вы нашли точильный камень')
                            ww = int(input('Пойти дальше(1): '))
                            continue
                else:
                    print('Вы находитесь в кирпичной комнате')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        print('Вы вошли в следующую комнату ')
                        continue

                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Grindstone())
                            print('вы нашли точильный камень')
                            ww = int(input('Пойти дальше(1): '))
                            continue
            print('Вы встретили орка!')



            z = int(input('Начать бой с орком(1) , Открыть инвентарь(2): '))
            if z == 1:
                 Enemy = 'Орк'
                 Enemy = Orc(name = Enemy , MaxHp = 100 , Damage = 15)
                 while Enemy.is_alive() == True:
                     b = int(input('Атаковать орка(1) , Открыть инвентарь(2) , Атаковать орка сильной атакой (3) : '))
                     if b == 2:
                         player_inventory.open_inventory()
                         c = int(input('Выпить лечебное зелье(1) , Использовать точильный камень(2) , Закрыть инвентарь(3): '))
                         if c == 1:
                             print(player_inventory.use_item(personag))
                             b = int(input('Продолжить бой с орком(1) , Открыть инвентарь(2): '))
                         if c == 2:
                             personag.Damage += player_grindstone.damage_buff
                             print(f'вы получнили баф к урону на {player_grindstone.damage_buff}')
                             continue
                         if c == 3:
                             continue
                     if b == 1:
                         print(f'вы нанесли орку {personag.Attack(Enemy)} урона')
                         print(f'орк нанес вам {Enemy.Attack(personag)} урона')
                     if b == 3:
                         if u == 1:
                             print(f'вы нанесли орку {personag.Special(Enemy)} урона')
                             print(f'орк нанес вам {Enemy.Attack(personag)} урона')
                             u -= 1
                         else:
                             print('Сильная атака не доступна')
                 print('Вы убили орка!!!')
            if z == 2:
                player_inventory.open_inventory()
                c = int(input('Выпить лечебное зелье(1) , Использовать точильный камень(2) , Закрыть инвентарь(3): '))
                if c == 1:
                    print(player_inventory.use_item(personag))
                    b = 1
                if c == 2:
                    personag.Damage += player_grindstone.damage_buff
                    print(f'вы получнили баф к урону на {player_grindstone.damage_buff}')
                    continue
                if c == 3:
                    continue

            print('ВЫ лучше всех')
            sys.exit()

#MAG####################################################################################################################
        if a == 2:
            personag = 'маг'
            personag = Mag(name=personag)
            player_inventory = Inventory()
            player_inventory.add_item(Potion())
            player_inventory.add_item(Potion())
            player_mag_amulet = Mag_amulet()

            ver = random.randint(1, 10)
            while ver > 3:
                ver = random.randint(1, 10)
                komn = random.randint(1, 3)
                if komn == 1:
                    print('Вы находитесь в каменной комнате ')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        print('Вы вошли в следующую комнату')
                        continue

                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Mag_amulet())
                            print('вы нашли магический амулет')
                            ww = int(input('Пойти дальше(1): '))
                            continue
                elif komn == 2:
                    print('ВЫ находитесь в коридоре')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        t = int(input('Пойти на право(1) , Пойти на лево(2): '))
                        continue

                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Mag_amulet())
                            print('вы нашли магический амулет')
                            ww = int(input('Пойти дальше(1): '))
                            continue
                else:
                    print('Вы находитесь в кирпичной комнате')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        print('Вы вошли в следующую комнату ')
                        continue

                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Mag_amulet())
                            print('вы нашли магический амулет')
                            ww = int(input('Пойти дальше(1): '))
                            continue

            print('Вы встретили гоблина!')
            b = int(input('Начать бой с гоблином(1) , Открыть инвентарь(2): '))
            if b == 2:
                player_inventory.open_inventory()

                c = int(input('Выпить лечебное зелье(1) , Надеть магический амулет(2) , Закрыть инвентарь(3): '))
                if c == 1:
                    print(player_inventory.use_item(personag))
                    b = 1

                if c == 2:
                    personag.Damage += player_mag_amulet.damage_buff
                    print(f'вы получили баф к урону на {player_mag_amulet.damage_buff}')
                    b = 1

            if b == 1:
                enemy = 'гоблин'
                enemy = Goblin(name=enemy, MaxHp=60, Damage=10)
                while enemy.is_alive() == True:
                    b = int(input('Атаковать гоблина(1) , Открыть инвентарь(2) , Колдовать фаир бол(3): '))
                    if b == 2:
                        player_inventory.open_inventory()
                        c = int(input('Выпить лечебное зелье(1) , Надеть магический амулет(2) , Закрыть инвентарь(3): '))
                        if c == 1:
                            print(player_inventory.use_item(personag))
                            b = 1
                        if c == 2:
                            personag.Damage += player_mag_amulet.damage_buff
                            print(f'вы получили баф к урону на {player_mag_amulet.damage_buff}')
                            b = 1
                        if c == 3:
                            b = 1

                    if b == 1:
                        print(f'вы нанесли гоблину {personag.Attack(enemy)} урона')
                        print(f'гоблин нанес вам {enemy.Attack(personag)} урона')

                    if b == 3:
                        print(f'вы нанесли гоблину {personag.Special(enemy)} урона')
                        print(f'гоблин нанес вам {enemy.Attack(personag)} урона')


                print('Вы убили гоблина!!!')

            ver2 = random.randint(1, 10)
            while ver2 > 3:
                ver2 = random.randint(1, 10)
                komn2 = random.randint(1, 3)
                if komn2 == 1:
                    print('Вы находитесь в каменной комнате ')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        print('Вы вошли в следующую комнату')
                        continue

                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Mag_amulet())
                            print('вы нашли магический амулет')
                            ww = int(input('Пойти дальше(1): '))
                            continue
                elif komn2 == 2:
                    print('ВЫ находитесь в коридоре')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        t = int(input('Пойти на право(1) , Пойти на лево(2): '))
                        continue

                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Mag_amulet())
                            print('вы нашли магический амулет')
                            ww = int(input('Пойти дальше(1): '))
                            continue
                else:
                    print('Вы находитесь в кирпичной комнате')
                    r = int(input('Обыскать комнату(1) , Пойти дальше(2): '))

                    if r == 2:
                        print('Вы вошли в следующую комнату ')
                        continue

                    if r == 1:
                        p = random.randint(1, 10)
                        if p <= 3:
                            print(f' вы попали в ловушку и получили {personag.take_damage(10)} урона')
                            ww = int(input('Пойти дальше(1): '))
                            continue

                        if p > 3:
                            player_inventory.add_item(Mag_amulet())
                            print('вы нашли магический амулет')
                            ww = int(input('Пойти дальше(1): '))
                            continue
            print('Вы встретили орка!')

            z = int(input('Начать бой с орком(1) , Открыть инвентарь(2): '))
            if z == 1:
                Enemy = 'Орк'
                Enemy = Orc(name=Enemy, MaxHp=100, Damage=15)
                while Enemy.is_alive() == True:
                    b = int(input('Атаковать орка(1) , Открыть инвентарь(2) , Колдовать фаир бол(3): '))
                    if b == 2:
                        player_inventory.open_inventory()
                        c = int(input('Выпить лечебное зелье(1) , Надеть магический амулет(2) , Закрыть инвентарь(3): '))
                        if c == 1:
                            print(player_inventory.use_item(personag))
                            b = 1
                        if c == 2:
                            personag.Damage += player_mag_amulet.damage_buff
                            print(f'вы получили баф к урону на {player_mag_amulet.damage_buff}')
                            b = 1
                        if c == 3:
                            b = 1
                    if b == 1:
                        print(f'вы нанесли орку {personag.Attack(Enemy)} урона')
                        print(f'орк нанес вам {Enemy.Attack(personag)} урона')
                    if b == 3:
                        print(f'вы нанесли орку {personag.Special(Enemy)} урона')
                        print(f'орк нанес вам {Enemy.Attack(personag)} урона')

                print('Вы убили орка!!!')
            if z == 2:
                player_inventory.open_inventory()
                player_inventory.open_inventory()
                c = int(input('Выпить лечебное зелье(1) , Надеть магический амулет(2) , Закрыть инвентарь(3): '))
                if c == 1:
                    print(player_inventory.use_item(personag))
                    b = 1
                if c == 2:
                    personag.Damage += player_mag_amulet.damage_buff
                    print(f'вы получили баф к урону на {player_mag_amulet.damage_buff}')
                    b = 1
                if c == 3:
                    b = 1

            print('ВЫ лучше всех')
            sys.exit()




















