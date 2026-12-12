from charac import Character
class Goblin(Character):
    def __init__(self , name, MaxHp , Damage):
        super().__init__(name , 60 , 10)
    def Attack(self, target: 'Character')-> int:
        return self.deal_damage(target , self.Damage)



class Orc(Character):
    def __init__(self , name, MaxHp , Damage):
        super().__init__(name , 100 , 15)
    def Attack(self, target: 'Character')-> int:
        return self.deal_damage(target , self.Damage)