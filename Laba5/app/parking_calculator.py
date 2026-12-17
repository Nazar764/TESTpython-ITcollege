from math import ceil


class ParkingCalculator:
    FREE_MINUTES = 15
    DAILY_CAP = 200

    def hourly_rate(self, tariff: str) -> int:
        if tariff == "standard":
            return 30
        if tariff == "premium":
            return 50
        raise ValueError("Unknown tariff")

    def billable_hours(self, minutes: int) -> int:
        if type(minutes) is not int or minutes < 0:
            raise ValueError("Invalid duration")
        if minutes <= self.FREE_MINUTES:
            return 0
        return ceil((minutes - self.FREE_MINUTES) / 60)

    def daily_price(self, minutes: int, tariff: str = "standard") -> int:
        if type(minutes) is not int or not 0 <= minutes <= 1440:
            raise ValueError("Invalid daily duration")
        rate = self.hourly_rate(tariff)
        return min(self.billable_hours(minutes) * rate, self.DAILY_CAP)

    def calculate(self, minutes: int, tariff: str = "standard") -> int:
        if type(minutes) is not int or minutes < 0:
            raise ValueError("Invalid duration")
        self.hourly_rate(tariff)
        days, rest = divmod(minutes, 1440)
        return (
            days * self.daily_price(1440, tariff)
            + self.daily_price(rest, tariff)
        )
