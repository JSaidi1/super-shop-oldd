from typing import Optional

class Category:
    def __init__(self, name, age):
        self._name = name
        self._age = age
    category_id: Optional[int] = None           # auto-generated primary key
    name: str = ""                              # VARCHAR(50) NOT NULL UNIQUE
    description: str = ""                       # VARCHAR(200)
