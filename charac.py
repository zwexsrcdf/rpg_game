from abc import ABC, abstractmethod
from operator import add
class Character(ABC):
    def __init__(self , name: str ,MaxHp: int , Damage: int):
        if MaxHp <= 0 or Damage <= 0:

            raise ValueError('MaxHp and Damage must be positive')
        self.name = name
        self.MaxHp = MaxHp
        self.Damage = Damage
        self.__HP = MaxHp


    def HP(self) -> int:
        return self.__HP

    def take_damage(self , amount:int) -> int:
        if amount <= 0:
            raise ValueError('amount must be positive')
        actual_damage = min(amount , self.__HP)
        self.__HP -= actual_damage
        return actual_damage
    def Heal(self , amount:int) -> int:
        if amount <= 0:
            raise ValueError('amount must be positive')
        if not self.is_alive():
            return 0
        actual_Heal = min(amount , self.MaxHp - self.__HP)
        self.__HP += actual_Heal
        if self.__HP > self.MaxHp:
            self.__HP = self.MaxHp

        return actual_Heal

    def is_alive(self) -> bool:
        return self.__HP > 0

    def increase_max_hp(self, amount):
        self.MaxHp += amount
        self.__HP += amount

    def deal_damage(self, target: 'Character', amount: int) -> int:
        if not self.is_alive() or not target.is_alive():
            return 0
        return target.take_damage(amount)
    @abstractmethod
    def Attack(self , target: 'Character') -> int:
        pass