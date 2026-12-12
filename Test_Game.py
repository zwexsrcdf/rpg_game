import runpy
import subprocess
import sys
import unittest

from pathlib import Path


from ivent import Inventory, Mana_potion
from ivent import Potion
from ENemy import Goblin
from ENemy import Orc
from warri import Warrior
from mag import Mag
from ivent import Grindstone
from ivent import Mag_amulet

GAME_FILE = Path(__file__).with_name("main.py")

class TestCombat(unittest.TestCase):
    def test_warrior_hits(self):
        hero = Warrior('воин')
        orc = Orc('орк' , 100 , 15)

        damage = hero.Attack(orc)
        self.assertEqual(damage , 20)
        self.assertEqual(orc.HP() , 80)

    def test_mag_hits(self):
        hero = Mag('маг')
        goblin = Goblin('гоблин' , 60 , 10)
        damage = hero.Attack(goblin)
        self.assertEqual(damage , 15)
        self.assertEqual(goblin.HP() , 45)

    def test_dead_goblin_hits(self):
        hero = Warrior('воин')
        goblin = Goblin('гоблин', 60, 10)
        goblin.take_damage(55)
        self.assertEqual(hero.Attack(goblin), 5)
        self.assertFalse(goblin.is_alive())
        self.assertEqual(goblin.HP() , 0)
        self.assertEqual(goblin.Attack(hero), 0)


class TestInventory(unittest.TestCase):
    def test_potion(self):
        hero = Warrior('воин')
        hero.take_damage(30)
        pot = Potion()
        inv = Inventory()
        inv.add_item(Potion())
        self.assertEqual(pot.lechenie(hero) , 30)
        self.assertEqual(hero.HP() , 120)
        self.assertEqual(inv.use_item(hero), 'здоровье уже полное')

    def test_inventory(self):
        hero = Warrior('воин')
        hero.take_damage(30)
        pot = Potion()
        inv = Inventory()
        inv.add_item(Potion())
        inv.use_item(hero)
        self.assertEqual(inv.use_item(hero), 'зелий нет')

    def test_mana_potion(self):
        inv = Inventory()
        pot = Mana_potion()
        inv.ad_item()
        self.assertEqual(pot.Mana_heal() , 10)






class Test_Mage_Special(unittest.TestCase):
    def test_mage_special(self):
        hero = Mag('маг')
        goblin = Goblin('гоблин', 60, 10)
        self.assertEqual(hero.Special(goblin) , 40)
        self.assertEqual(hero.Mana , 70)

    def test_not_mana(self):
        hero = Mag('маг')
        goblin = Goblin('гоблин', 60, 10)
        hero.Special(goblin)
        hero.Special(goblin)
        hero.Special(goblin)
        self.assertEqual(hero.Special(goblin), 0)

    def test_print_mana(self):
        hero = Mag('маг')
        self.assertEqual(hero.extra_mana_stats(), 'маны хватает')

    def test_print_not_mana(self):
        hero = Mag('маг')
        goblin = Goblin('гоблин', 60, 10)
        hero.Special(goblin)
        hero.Special(goblin)
        hero.Special(goblin)
        self.assertEqual(hero.extra_mana_stats(), 'не хватает маны')

class Test_Warrior_Special(unittest.TestCase):
    def test_warrior_special(self):
        hero = Warrior('воин')
        goblin = Goblin('гоблин', 60, 10)
        self.assertEqual(hero.Special(goblin) , 35)

    def test_not_warrior_special(self):
        hero = Warrior('воин')
        goblin = Goblin('гоблин', 60, 10)
        self.assertEqual(hero.Special(goblin), 35)
        self.assertEqual(hero.extra_stats(), 'сильная атака не готова')

    def test_yes_warrior_special(self):
        hero = Warrior('воин')
        goblin = Goblin('гоблин', 60, 10)
        self.assertEqual(hero.extra_stats(), 'сильная атака готова')


class Damge_buff_warrior(unittest.TestCase):
    def test_buff_warrior(self):
        hero = Warrior('воин')
        goblin = Goblin('гоблин', 60, 10)
        inv = Inventory()
        grind = Grindstone
        self.assertEqual(grind.get_buff() , 10)



























