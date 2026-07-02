def ft_count_harvest_recursive() -> None:
    def count_days(day: int, total_days: int) -> None:
        if day > total_days:
            return
        print(f"Day {day}")
        count_days(day + 1, total_days)

    days = int(input("Days until harvest: "))
    count_days(1, days)
    print("Harvest time!")
