#!/usr/bin/env python3


class Plant:
    name: str
    height: float
    age_days: int

    def show(self) -> None:
        print(
            f"{self.name}: {self.height:.1f}cm, "
            f"{self.age_days} days old"
        )

    def grow(self) -> None:
        self.height = self.height + 0.8

    def age(self) -> None:
        self.age_days = self.age_days + 1


if __name__ == "__main__":
    rose = Plant()

    rose.name = "Rose"
    rose.height = 25.0
    rose.age_days = 30

    first_height = rose.height

    print("=== Garden Plant Growth ===")
    rose.show()

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()

    total_growth = rose.height - first_height
    total_growth = round(total_growth, 1)

    print(f"Growth this week: {total_growth:.1f}cm")
