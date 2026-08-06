from dataclasses import dataclass

@dataclass
class Item:
    id: int
    q: str | None

    def __getitem__(self, k: str) -> any:
        if k == "id":
            return self.id

        if k == "q":
            return self.q

        raise NotImplementedError("Only id and q are valid item keys.")

    def dump(self) -> dict[str, any]:
        return {
            "id": self.__getitem__("id"),
            "q": self.__getitem__("q")
        }
