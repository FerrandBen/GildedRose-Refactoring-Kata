# -*- coding: utf-8 -*-
from unittest import TestCase
import unittest

from gilded_rose import Item, GildedRose


class GildedRoseTest(TestCase):
    def test_aged_brie_quality_increased(self):
        item = [Item("Aged Brie", 10, 15), Item("Conjured sword", 5, 10)]
        gilded_rose = GildedRose(item)
        gilded_rose.update_quality()
        self.assertEqual(gilded_rose.items[0].sell_in, 9)
        self.assertEqual(gilded_rose.items[0].quality, 16)
        self.assertEqual(gilded_rose.items[1].sell_in, 4)
        self.assertEqual(gilded_rose.items[1].quality, 8)


if __name__ == "__main__":
    unittest.main()
