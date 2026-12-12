from HR import Hero
from charac import Character
from ivent import Mana_potion
class Mag(Hero):
    def __init__(self , name):
        super().__init__(name , 80, 15)
        self._power_used = False
        self.__MaxMana = 100
        self.Mana = self.__MaxMana

    def Mana_recover(self):
        if self.Mana != self.__MaxMana:
            self.Mana += Mana_potion.Mana_heal()
            return self.Mana



    def Attack(self, target: 'Character')-> int:
        return self.deal_damage(target , self.Damage)

    def Special(self , target: 'Character')-> int:
        if not self.Special_Error() and not self.is_alive() and not self._power_used == False and not self.Mana >= 30:
            return 0
        else:
            self._power_used = True
            self.Mana -= 30
        return self.deal_damage(target , 40)

    def extra_mana_stats(self) -> str:
        if self.Mana < 30:
            return 'не хватает маны'
        else:
            return 'маны хватает'
