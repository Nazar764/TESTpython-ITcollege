# Bug Reports

## BUG-001: Неправильний розрахунок знижки

- **Environment:** Windows, Python 3.15.2, pytest 9.2.0, local workspace.
- **Preconditions:** Створено порожній ShoppingCart.
- **Steps to reproduce:**
  1. Додати товар: `Laptop`, ціна `110000`, кількість `1`.
  2. Викликати `apply_discount(20)`.
  3. Викликати `cart.total()`.
  4. Запустити `python -m pytest tests/test_shopping_cart.py::test_discount_calculation tests/test_integration.py::test_it02_discount_and_free_delivery_real_components -v`.
- **Expected result (FR-08):** `cart.total() == 88000`.
- **Actual result:** Початковий результат `99000`.
- **Severity:** High — неправильна сума замовлення.
- **Priority:** High.
- **Status:** Closed.
- **Cause and fix:** У `ShoppingCart.total()` замість ділення на `100` використовувався дільник `200`. Виправлено на `// 100`.

## BUG-002: Безкоштовна доставка не працює на порозі

- **Environment:** Windows, Python 3.15.2, pytest 9.2.0, local workspace.
- **Preconditions:** Створено новий OrderService.
- **Steps to reproduce:**
  1. Викликати `is_free_delivery(100000)`.
  2. Викликати `calculate_delivery(100000)`.
  3. Запустити `python -m pytest tests/test_order_service.py::test_free_delivery_boundaries tests/test_order_service.py::test_calculate_delivery -v`.
- **Expected result (FR-14, FR-15):** `True`, а вартість доставки `0` для `100000` копійок.
- **Actual result:** Початково `False` та вартість доставки `8000`.
- **Severity:** High — клієнт переплачує за доставку на граничному значенні.
- **Priority:** High.
- **Status:** Closed.
- **Cause and fix:** У `is_free_delivery()` порівняння було `> 100000` замість `>= 100000`.

## BUG-003: Дозволено скасування підтвердженого замовлення

- **Environment:** Windows, Python 3.15.2, pytest 9.2.0, local workspace.
- **Preconditions:** Створено і підтверджено замовлення зі статусом `CONFIRMED`.
- **Steps to reproduce:**
  1. Додати товар до кошика.
  2. Викликати `create_order(cart, "Lviv, 1")`.
  3. Викликати `confirm()`.
  4. Викликати `cancel()`.
  5. Запустити `python -m pytest tests/test_order_service.py::test_confirmed_order_must_not_be_cancelled -v`.
- **Expected result (FR-18, FR-19):** `ValueError`, стан має залишитися `CONFIRMED`.
- **Actual result:** Початково виклик `cancel()` змінював стан на `CANCELLED` і не піднімав виняток.
- **Severity:** High — порушено кінцевий життєвий цикл замовлення.
- **Priority:** High.
- **Status:** Closed.
- **Cause and fix:** `cancel()` дозволяв `CREATED` і `CONFIRMED`. Виправлено: скасування дозволене тільки зі статусу `CREATED`.
