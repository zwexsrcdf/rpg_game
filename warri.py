from HR import Hero
from charac import Character

class Warrior(Hero):
    def __init__(self , name):
        super().__init__(name , 120, 20)
        self._power_used = False

    def Attack(self, target: 'Character')-> int:
        return self.deal_damage(target , self.Damage)

    def Special(self , target: 'Character')-> int:
        if not self.Special_Error() and not self.is_alive() and not self._power_used == False:
            return 0
        else:
            self._power_used = True
        return self.deal_damage(target , 35)

    def extra_stats(self) -> str:
        if self._power_used == False:
            return 'сильная атака готова'
        else:
            return 'сильная атака не готова'