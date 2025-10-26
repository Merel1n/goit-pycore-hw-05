
def caching_fibonacci():
    # створюємо кеш — словник, який буде "пам'ятати" уже обчислені значення
    cache = {}

    def fibonacci(n):
        # базові випадки
        if n <= 0:
            return 0
        elif n == 1:
            return 1

        # якщо результат уже в кеші — повертаємо його
        if n in cache:
            return cache[n]

        # якщо ні — обчислюємо рекурсивно та зберігаємо у кеш
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    # повертаємо внутрішню функцію, що "пам'ятає" кеш
    return fibonacci

fib = caching_fibonacci()

print(fib(10))  # 55
print(fib(15))  # 610
print(fib(30))  # 832040