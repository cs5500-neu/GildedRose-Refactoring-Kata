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


class ItemUpdaterFactory:
    _UPDATERS_BY_NAME = {
        "Aged Brie": AgedBrieUpdater(),
        "Backstage passes to a TAFKAL80ETC concert": BackstagePassUpdater(),
        "Sulfuras, Hand of Ragnaros": SulfurasUpdater(),
    }
    _CONJURED_PREFIX = "Conjured"
    _DEFAULT_UPDATER = StandardUpdater()
    _CONJURED_UPDATER = StandardUpdater(degrade_rate=2)

    @classmethod
    def for_item(cls, item: Item) -> ItemUpdater:
        updater = cls._UPDATERS_BY_NAME.get(item.name)
        if updater is not None:
            return updater
        if item.name.startswith(cls._CONJURED_PREFIX):
            return cls._CONJURED_UPDATER
        return cls._DEFAULT_UPDATER


class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            ItemUpdaterFactory.for_item(item).update(item)
