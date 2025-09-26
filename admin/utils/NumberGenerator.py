# === admin/utils/NumberGenerator.py ===
import secrets
from typing import Union

def generate_num(length: int = 6, as_str: bool = True) -> Union[str, int]:

    if length <= 0:
        raise ValueError("length must be > 0")

    if as_str:
        return f"{secrets.randbelow(10**length):0{length}d}"
    else:
        if length == 1:
            return secrets.randbelow(10)
        lower = 10 ** (length - 1)
        return secrets.randbelow(9 * lower) + lower
