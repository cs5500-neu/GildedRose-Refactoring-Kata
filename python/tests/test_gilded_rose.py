# -*- coding: utf-8 -*-
import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from gilded_rose import Item, GildedRose


class GildedRoseTest(unittest.TestCase):
    def test_normal_item_degrades_by_1_before_sell_date(self):
        items = [Item("Elixir of the Mongoose", 5, 7)]
        GildedRose(items).update_quality()
        self.assertEqual(4, items[0].sell_in)
        self.assertEqual(6, items[0].quality)

    def test_normal_item_degrades_by_2_after_sell_date(self):
        items = [Item("Elixir of the Mongoose", 0, 7)]
        GildedRose(items).update_quality()
        self.assertEqual(-1, items[0].sell_in)
        self.assertEqual(5, items[0].quality)

    def test_conjured_item_degrades_by_2_before_sell_date(self):
        items = [Item("Conjured Mana Cake", 3, 6)]
        GildedRose(items).update_quality()
        self.assertEqual(2, items[0].sell_in)
        self.assertEqual(4, items[0].quality)

    def test_conjured_item_degrades_by_4_after_sell_date(self):
        items = [Item("Conjured Mana Cake", 0, 6)]
        GildedRose(items).update_quality()
        self.assertEqual(-1, items[0].sell_in)
        self.assertEqual(2, items[0].quality)

        
if __name__ == '__main__':
    unittest.main()
