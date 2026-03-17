# -*- coding: utf-8 -*-

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


def _clamp_quality(quality: int) -> int:
    if quality < 0:
        return 0
    if quality > 50:
        return 50
    return quality


class ItemUpdater:
    def update(self, item: Item) -> None:
        raise NotImplementedError()


class SulfurasUpdater(ItemUpdater):
    def update(self, item: Item) -> None:
        return


class StandardUpdater(ItemUpdater):
    def __init__(self, degrade_rate: int = 1):
        self._degrade_rate = degrade_rate

    def update(self, item: Item) -> None:
        rate = self._degrade_rate * (2 if item.sell_in <= 0 else 1)
        item.quality = _clamp_quality(item.quality - rate)
        item.sell_in -= 1


class AgedBrieUpdater(ItemUpdater):
    def update(self, item: Item) -> None:
        increase = 2 if item.sell_in <= 0 else 1
        item.quality = _clamp_quality(item.quality + increase)
        item.sell_in -= 1


class BackstagePassUpdater(ItemUpdater):
    def update(self, item: Item) -> None:
        if item.sell_in <= 0:
            item.quality = 0
            item.sell_in -= 1
            return

        if item.sell_in <= 5:
            increase = 3
        elif item.sell_in <= 10:
            increase = 2
        else:
            increase = 1

        item.quality = _clamp_quality(item.quality + increase)
        item.sell_in -= 1


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            self._updater_for(item).update(item)

    @staticmethod
    def _updater_for(item: Item) -> ItemUpdater:
        if item.name == "Sulfuras, Hand of Ragnaros":
            return SulfurasUpdater()
        if item.name == "Aged Brie":
            return AgedBrieUpdater()
        if item.name == "Backstage passes to a TAFKAL80ETC concert":
            return BackstagePassUpdater()
        if item.name.startswith("Conjured"):
            return StandardUpdater(degrade_rate=2)
        return StandardUpdater()

