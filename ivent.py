from warri  import Warrior



class Potion:
    def __init__(self , heal_ammount = 30 , name = 'зелье лечения '):
         self.__heal_ammount = heal_ammount
         self.name = name

    def lechenie(self, hero):
        return hero.change_health(self.__heal_ammount)

class Mana_potion:
    def __init__(self , mana_heal_ammount = 10 , name = 'зелье лечения маны'):
        self.__mana_heal_ammount = mana_heal_ammount
        self.name = name
    def Mana_heal(self):
        return self.__mana_heal_ammount
class Grindstone:
    def __init__(self , damage_buff = 10 , name = 'Точильный камень'):
        self.damage_buff = damage_buff
        self.name = name
    def get_buff(self):
        return self.damage_buff


class Inventory:
    def __init__(self):
        self.__inventory = []

    def add_item(self , inventory):
        self.__inventory.append(inventory)
        return self.__inventory

    def ad_item(self):
        self.__inventory.append('ManaPotion')
        return self.__inventory


    def open_inventory(self):
        for i , inventory in enumerate(self.__inventory , 1):
            print(inventory.name)

    def use_item(self, hero):
        for item in self.__inventory:
            if isinstance(item, Potion):
                if hero.HP() == hero.get_maxhp():
                    return 'здоровье уже полное'
                self.__inventory.remove(item)
                healed = item.lechenie(hero)
                return f'восстановлено {healed} HP'
        return 'зелий нет'

    def grindstone(self , Grindstone):
        for item in self.__inventory:
            if isinstance(item, Grindstone):
                Warrior.deal_damage += Grindstone.damage_buff
                self.__inventory.remove('Точильный камень')
                return f'Выы получили бафф на {Grindstone.damage_buff} урона'
        return 'точильного камня нет'
    def remove_grid(self):
        self.__inventory.remove('Точильный камень')



class Mag_amulet:
    def __init__(self , damage_buff = 10 , name = 'Магический амулет'):
        self.damage_buff = damage_buff
        self.name = name
    def get_buff(self):
        return self.damage_buff


