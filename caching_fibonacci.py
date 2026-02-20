def caching_fibonacci():
    # Створюємо словник для кешування результатів
    cache = {}

    def fibonacci(n: int) -> int:
        """Обчислює n-е число Фібоначчі з використанням рекурсії та кешу."""
        if n <= 0:
            return 0
        if n == 1:
            return 1
        if n in cache:
            return cache[n]

        # Рекурсивне обчислення з кешуванням
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci

if __name__ == "__main__":
    fib = caching_fibonacci()
    print(fib(10))  # 55
    print(fib(15))  # 610
