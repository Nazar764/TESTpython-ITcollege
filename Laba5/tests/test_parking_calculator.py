import pytest

from app.parking_calculator import ParkingCalculator


@pytest.fixture
def parking():
    return ParkingCalculator()


@pytest.mark.parametrize("tariff,expected", [("standard", 30), ("premium", 50)])
def test_hourly_rate(parking, tariff, expected):
    assert parking.hourly_rate(tariff) == expected


def test_hourly_rate_rejects_unknown_tariff(parking):
    with pytest.raises(ValueError):
        parking.hourly_rate("unknown")


@pytest.mark.parametrize("minutes,expected", [(0, 0), (15, 0), (16, 1), (75, 1), (76, 2)])
def test_billable_hours(parking, minutes, expected):
    assert parking.billable_hours(minutes) == expected


@pytest.mark.parametrize("minutes", [-1, 1.5, "15", True])
def test_billable_hours_rejects_invalid_duration(parking, minutes):
    with pytest.raises(ValueError):
        parking.billable_hours(minutes)


@pytest.mark.parametrize("minutes,tariff,expected", [
    (16, "standard", 30), (16, "premium", 50), (1440, "premium", 200),
])
def test_daily_price(parking, minutes, tariff, expected):
    assert parking.daily_price(minutes, tariff) == expected


@pytest.mark.parametrize("minutes", [-1, 1.5, 1441, "100"])
def test_daily_price_rejects_invalid_duration(parking, minutes):
    with pytest.raises(ValueError):
        parking.daily_price(minutes)


def test_daily_price_rejects_unknown_tariff_even_at_zero(parking):
    with pytest.raises(ValueError):
        parking.daily_price(0, "unknown")


@pytest.mark.parametrize("minutes,expected", [
    (0, 0), (15, 0), (16, 30), (75, 30), (76, 60),
])
def test_calculate_standard_short_period(parking, minutes, expected):
    assert parking.calculate(minutes, "standard") == expected


@pytest.mark.parametrize("minutes,expected", [
    (1440, 200), (1455, 200), (1456, 230), (2880, 400),
])
def test_calculate_multiple_days(parking, minutes, expected):
    assert parking.calculate(minutes, "standard") == expected


@pytest.mark.parametrize("minutes,tariff", [(-1, "standard"), (1.5, "standard"), (0, "unknown")])
def test_calculate_rejects_invalid_input(parking, minutes, tariff):
    with pytest.raises(ValueError):
        parking.calculate(minutes, tariff)
