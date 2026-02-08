# -*- coding: utf-8 -*-


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    # Methode qui met à jour la qualité d'un objet
    def update_quality(self):

        updated_items = []

        for item in self.items:
            if item.name == "Aged Brie":
                item_to_update = AgedBrie(item.name, item.sell_in, item.quality)
            elif item.name == "Sulfuras, Hand of Ragnaros":
                item_to_update = LegendaryItems(item.name, item.sell_in, item.quality)
            elif item.name == "Backstage passes to a TAFKAL80ETC concert":
                item_to_update = BackstagePasses(item.name, item.sell_in, item.quality)
            elif "Conjured" in item.name:
                item_to_update = ConjuredItems(item.name, item.sell_in, item.quality)
            else:
                item_to_update = ClassicItem(item.name, item.sell_in, item.quality)

            item_to_update.update_item_condition()
            updated_items.append(item_to_update)
        self.items = updated_items


# Class Objet ne pas toucher
class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        a = "%s, %s, %s" % (self.name, self.sell_in, self.quality)


# Gestion du comportement pour chaque type d'obet dans une classe


# Objets classiques
class ClassicItem(Item):

    # Méthode de mise à jour de l'objet
    def update_item_condition(self):

        self.sell_in -= 1

        self.update_quality()

    def update_quality(self):

        if self.quality > 0:
            self.quality -= 1

        if self.sell_in < 0 and self.quality > 0:
            self.quality -= 2


# Objet Aged brie
class AgedBrie(Item):

    def update_item_condition(self):

        self.sell_in -= 1

        self.update_quality()

    def update_quality(self):
        if self.quality < 50:
            self.quality += 1


# Objet Passe Backstage
class BackstagePasses(Item):

    def update_item_condition(self):

        self.sell_in -= 1

        self.update_quality()

    def update_quality(self):
        if self.quality < 50:
            self.quality += 1

        if self.sell_in <= 10 and self.quality < 50:
            self.quality += 2

        if self.sell_in <= 5 and self.quality < 50:
            self.quality += 3

        if self.sell_in == 0:
            self.quality = 0


# Objets légendaires
class LegendaryItems(Item):

    # Les objets légendaire n'ont pas de perte de qualité et pas de péremption
    def update_item_condition(self):
        pass


# Objets conjurés
class ConjuredItems(Item):

    # Les objets conjurés se dégradent 2 fois plus vite que des objets classiques
    def update_item_condition(self):

        self.sell_in -= 1

        self.update_quality()

    def update_quality(self):

        if self.quality > 0:
            self.quality -= 2

        if self.sell_in < 0 and self.quality > 0:
            self.quality -= 4
