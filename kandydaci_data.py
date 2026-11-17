# -*- coding: utf-8 -*-
from data_a import PEOPLE as A
from data_a2 import PEOPLE as A2
from data_a3 import PEOPLE as A3
from data_b import PEOPLE as B
from data_b2 import PEOPLE as B2
from data_b3 import PEOPLE as B3
from data_c import PEOPLE as C
from data_c2 import PEOPLE as C2
from data_offrole import PEOPLE as OFF

_BASE = A + A2 + A3 + B + B2 + B3 + C + C2
_OFF = {p["nn"]: p for p in OFF}
CANDIDATES = [_OFF.get(p["nn"], p) for p in _BASE]

# Zdjęcia w części CV (również u osób dopasowanych do ról).
_PHOTOS = {
    "01": "photo_01.png",
    "03": "photo_03.png",
    "04": "photo_04.png",
    "06": "photo_06.png",
    "09": "photo_09.png",
    "11": "photo_11.png",
    "14": "photo_14.png",
    "17": "photo_17.png",
}
for _p in CANDIDATES:
    if _p["nn"] in _PHOTOS:
        _p["photo"] = _PHOTOS[_p["nn"]]
