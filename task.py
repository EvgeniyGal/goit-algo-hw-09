import time
from typing import List, Dict

# Номінали монет, відсортовані для зручності (для жадібного - спадання, для ДП - неважливо)
COINS: List[int] = [50, 25, 10, 5, 2, 1]


## 💰 1. Жадібний алгоритм
def find_coins_greedy(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    """
    Знаходить оптимальну кількість монет для видачі решти, використовуючи
    жадібний алгоритм. (Працює оптимально для стандартного набору монет).

    Складність: O(N), де N - кількість номіналів монет.
    """
    result: Dict[int, int] = {}
    remaining_amount: int = amount

    # Сортуємо у спадному порядку, якщо це не зроблено заздалегідь
    sorted_coins = sorted(coins, reverse=True)

    for coin in sorted_coins:
        if remaining_amount >= coin:
            count: int = remaining_amount // coin

            result[coin] = count
            remaining_amount %= coin

        if remaining_amount == 0:
            break

    return result


## 🧠 2. Динамічне програмування
def find_min_coins(amount: int, coins: List[int] = COINS) -> Dict[int, int]:
    """
    Знаходить мінімальну кількість монет для видачі решти, використовуючи
    динамічне програмування. (Завжди знаходить глобально оптимальне рішення).

    Складність: O(A * N), де A - сума, N - кількість номіналів монет.
    """
    if amount == 0:
        return {}

    # 1. Ініціалізація
    # dp[i] - мінімальна кількість монет для суми i.
    dp: List[int] = [amount + 1] * (amount + 1)
    dp[0] = 0

    # coin_used[i] - номінал останньої монети, використаної для суми i.
    coin_used: List[int] = [0] * (amount + 1)

    # 2. Обчислення dp та coin_used
    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                if dp[i - coin] + 1 < dp[i]:
                    dp[i] = dp[i - coin] + 1
                    coin_used[i] = coin

    # Перевірка, чи можна досягти суми
    if dp[amount] > amount:
        # У цьому випадку для стандартних монет не відбудеться, але
        # це гарна практика для загальних випадків.
        return {}

    # 3. Відновлення набору монет
    result: Dict[int, int] = {}
    current_amount: int = amount
    while current_amount > 0:
        coin: int = coin_used[current_amount]

        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin

    return result


## ⏱️ Порівняння ефективності
def compare_performance(test_amount: int):
    """
    Вимірює час виконання обох алгоритмів для заданої суми.
    """
    print(f"--- Тестування для суми {test_amount:,} ---")

    # --- Жадібний алгоритм ---
    start_time_greedy = time.time()
    result_greedy = find_coins_greedy(test_amount)
    end_time_greedy = time.time()
    time_greedy = end_time_greedy - start_time_greedy

    print("\n[Жадібний Алгоритм]")
    print(f"Результат: {result_greedy}")
    total_coins_greedy = sum(result_greedy.values())
    print(f"Загальна кількість монет: {total_coins_greedy}")
    print(f"Час виконання: {time_greedy:.6f} секунд")

    # --- Динамічне програмування ---
    start_time_dp = time.time()
    result_dp = find_min_coins(test_amount)
    end_time_dp = time.time()
    time_dp = end_time_dp - start_time_dp

    print("\n[Динамічне Програмування]")
    print(f"Результат: {result_dp}")
    total_coins_dp = sum(result_dp.values())
    print(f"Загальна кількість монет: {total_coins_dp}")
    print(f"Час виконання: {time_dp:.6f} секунд")

    # --- Висновки ---
    print("\n--- Порівняння ---")
    if time_greedy < time_dp:
        print("Жадібний алгоритм виконався швидше.")
    elif time_dp < time_greedy:
        print("Динамічне програмування виконалося швидше.")
    else:
        print("Час виконання приблизно однаковий.")


# --- ЗАПУСК ТЕСТІВ ---

# Приклад 1: Мала сума (113)
compare_performance(113)

print("\n" + "=" * 50 + "\n")

# Приклад 2: Велика сума (для демонстрації різниці в складності O(N) vs O(A*N))
# Спробуйте збільшити цю суму, щоб побачити, як зростає час DP
LARGE_AMOUNT = 100_000
compare_performance(LARGE_AMOUNT)
