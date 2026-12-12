from charac import Character
from abc import ABC, abstractmethod
class Hero(Character , ABC):
    def __init__(self , name , MaxHp , Damage , ):
        super().__init__(name , MaxHp, Damage)
        self.LVL = 1
        self.EX = 0
        self.Next_lvl_ex = 100

    def Gain_EX(self , amount:int) -> int:
       if amount <= 0:
           raise ValueError('amount must be positive')
       self.lvl_gain = 0
       self.Actual_EX = self.EX + amount
       while self.Actual_EX >= self.Next_lvl_ex:
           self.lvl_gain += 1
           self.Damage += 5
           self.increase_max_hp(20)
           self.EX = self.Actual_EX - self.Next_lvl_ex
           self.Next_lvl_ex += 50
       return self.lvl_gain
    def prepare_battle(self) -> None:
        pass


    def extra_stats(self) -> str:
        return ''

    @abstractmethod
    def Special(self , target: 'Character') -> int:
        pass

    def Special_Error(self) -> str | None:
        pass

    def change_health(self, amount: int) -> int:
        return self.Heal(amount)

    def get_maxhp(self):
        return self.MaxHp
