LINE = 'Butter sourdough outside, layer sharp cheddar and mozzarella inside, cook low and slow in a covered pan until deeply golden, then rest one minute for the perfect cheese pull.'

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt","w",encoding="utf-8") as out:
    out.write(LINE)
