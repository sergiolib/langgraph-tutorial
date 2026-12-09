from typing import TypedDict

exampleNoTyping = dict(name="Sergio", year=2026)


class ExampleWithTyping(TypedDict):
    name: str
    year: int


exampleWithTyping = ExampleWithTyping(name="Sergio", year=2026)
