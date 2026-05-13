
class Bug:
    def __init__(self, id: str, type: str = ""):
        self._id = id
        self._type = type

    @property
    def id(self) -> str:
        return self._id

    @property
    def type(self) -> str:
        return self._type

