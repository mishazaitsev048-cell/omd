"""Создание объявлений из JSON и их цветное отображение."""
# pylint: disable=too-few-public-methods
import json
from keyword import iskeyword
from typing import Any


class Advert:
    """Представляет объявление с доступом к полям через атрибуты."""

    def __init__(self, json_dict: dict, nested: bool = False) -> None:
        """Создаёт объект из словаря и проверяет заголовок и цену."""
        self._nested = nested
        if 'title' not in json_dict and not nested:
            raise ValueError('Необходимо, чтобы одним из ключей был title')
        if 'price' not in json_dict and not nested:
            self.price = 0
        for key, value in json_dict.items():
            if key == 'price' and not nested:
                self.price = value
                continue
            if iskeyword(key):
                key += '_'
            setattr(self, key, self._convert(value))

    def __getattr__(self, name: str) -> Any:
        """Обрабатывает обращение к отсутствующему атрибуту."""
        raise AttributeError(f'Имя {name} не существует')

    def _convert(self, value: Any) -> Any:
        """Рекурсивно преобразует вложенные словари и элементы списков."""
        if isinstance(value, dict):
            return Advert(value, nested=True)
        if isinstance(value, list):
            return [self._convert(item) for item in value]
        return value

    @property
    def price(self) -> int:
        """Возвращает текущее значение цены."""
        return self._price

    @price.setter
    def price(self, value: Any) -> None:
        """Устанавливает новую цену
        и проверяет её на неотрицательность для основного объявления."""
        if not self._nested and value < 0:
            raise ValueError('Цена должна быть неотрицательной')
        self._price = value

    def __str__(self) -> str:
        """Возвращает строковое представление объявления."""
        return f'{self.title} | {self.price} ₽'


class ColorizeMixin:
    """Добавляет цвет к строковому представлению объекта."""
    repr_color_code: int

    def __str__(self) -> str:
        """Возвращает строку с ANSI-кодами цвета."""
        text = super().__str__()
        color = self.repr_color_code
        return f'\x1b[{color}m{text}\x1b[0m'


class ColoredAdvert(ColorizeMixin, Advert):
    """Представляет объявление с жёлтым цветом текста."""
    repr_color_code = 33
# При вызове text = super().__str__() в ColorizeMixin
# мы вызываем метод __str__ в классе Advert.
# Это просиходит благодоря наследованию и MRO.
# Благодоря MRO Python сначала ищет метод __str__ в
# ColoredAdvert если там не находит,
# то ищет в ColorizeMixin если там не находит,
# то ищет в Advert если там не находит,
# то ищет в object.


class Message:
    """Представляет текстовое сообщение."""

    def __init__(self, text: str) -> None:
        """Сохраняет переданный текст сообщения."""
        self.text = text

    def __str__(self) -> str:
        """Возвращает текст сообщения."""
        return self.text


class ColoredMessage(ColorizeMixin, Message):
    """Представляет сообщение с зелёным цветом текста."""
    repr_color_code = 32


def main() -> None:
    """Выполняет проверки корректности работы классов."""
    listing = json.loads('''{
        "title": "Вельш-корги",
        "price": 1000,
        "class": "dogs",
        "location": {"address": "Тишково"},
        "photos": [{"url": "https://example.com/corgi.jpg"}]
    }''')
    ad = Advert(listing)

    assert ad.location.address == 'Тишково'
    assert ad.photos[0].url == 'https://example.com/corgi.jpg'
    assert ad.class_ == 'dogs'

    free_ad = Advert({'title': 'Учебник'})
    assert free_ad.price == 0

    free_ad.price = 200
    assert free_ad.price == 200

    assert str(ad) == 'Вельш-корги | 1000 ₽'
    assert str(free_ad) == 'Учебник | 200 ₽'
    assert str(ColoredAdvert(listing)) == '\x1b[33mВельш-корги | 1000 ₽\x1b[0m'

    message = ColoredMessage('привет привет')

    assert str(message) == '\x1b[32mпривет привет\x1b[0m'

    try:
        Advert({'price': 1000})
    except ValueError:
        pass
    else:
        assert False, 'Ожидалось исключение ValueError т.к. отсутствуем title'

    try:
        Advert({'title': 'Учебник', 'price': -1000})
    except ValueError:
        pass
    else:
        assert False, 'Ожидалось исключение ValueError т.к. цена отрицательная'

    old_price = free_ad.price
    try:
        free_ad.price = -1000
    except ValueError:
        pass
    else:
        assert False, 'Ожидалось исключение ValueError т.к. цена отрицательная'

    assert free_ad.price == old_price, 'Цена не должна была измениться'

    nested_ad = Advert({
        'title': 'Учебник',
        'details': {'price': -100}
    })

    assert nested_ad.details.price == -100
    assert nested_ad.price == 0


if __name__ == '__main__':
    main()
