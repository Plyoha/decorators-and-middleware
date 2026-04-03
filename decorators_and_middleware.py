import time
from functools import wraps

# ==========================================
# Завдання 1. Функція, що повертає функцію
# ==========================================
def outer():
    def inner():
        print("Hello from inner")
    return inner

fn = outer() # Зберігаємо результат (функцію inner) у змінну
fn()         # Викликаємо її

"""
- Чому функція може бути значенням: В Python функції — це об'єкти "першого класу". 
  Їх можна створювати динамічно і передавати як змінні.
- Чому це вищий порядок: Функції вищого порядку — це ті, що приймають інші функції 
  як аргументи АБО повертають їх. outer() повертає функцію.
"""

# ==========================================
# Завдання 2. Ручне обгортання
# ==========================================
def greet(name):
    return f"Hello, {name}"

def wrapper(func):
    def inner(name):
        print("Before function call")
        result = func(name)
        print("After function call")
        return result
    return inner

wrapped_greet = wrapper(greet)
print(f"Task 2: {wrapped_greet('Zhenya')}")


# ==========================================
# Завдання 3. Декоратор логування
# ==========================================
def logger(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result
    return inner

@logger
def square(x): return x * x

square(5)


# ==========================================
# Завдання 4. Декоратор вимірювання часу
# ==========================================
def timer(func):
    @wraps(func)
    def inner(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Time taken by {func.__name__}: {end - start:.6f}s")
        return result
    return inner

@timer
def slow_sum(n):
    return sum(range(n))

slow_sum(1000000)


# ==========================================
# Завдання 5. Декоратор перевірки аргументу
# ==========================================
def positive_only(func):
    @wraps(func)
    def inner(*args, **kwargs):
        if any(isinstance(x, (int, float)) and x < 0 for x in args):
            return "Error: Negative arguments not allowed"
        return func(*args, **kwargs)
    return inner

@positive_only
def multiply(a, b): return a * b

print(f"Task 5 (Correct): {multiply(2, 3)}")
print(f"Task 5 (Error): {multiply(-2, 3)}")


# ==========================================
# Завдання 6. Декоратор для *args і **kwargs
# ==========================================
def debug_args(func):
    @wraps(func)
    def inner(*args, **kwargs):
        print(f"Arguments: args={args}, kwargs={kwargs}")
        return func(*args, **kwargs)
    return inner

@debug_args
def test_args(a, b, prefix="Default"): return f"{prefix}: {a+b}"

test_args(10, 20, prefix="Custom")


# ==========================================
# Завдання 7. Метадані та wraps
# ==========================================
"""
Навіщо потрібен @wraps: Без нього атрибут __name__ функції став би 'inner' 
замість оригінальної назви. Це плутає дебагери та документацію.
"""

# ==========================================
# Завдання 8 & 9. Параметризовані декоратори
# ==========================================
def repeat(n):
    def decorator(func):
        @wraps(func)
        def inner(*args, **kwargs):
            for _ in range(n):
                func(*args, **kwargs)
        return inner
    return decorator

@repeat(3)
def say_hi(): print("Hi")
say_hi()

def log_with_prefix(prefix):
    def decorator(func):
        @wraps(func)
        def inner(*args, **kwargs):
            print(f"[{prefix}] Running {func.__name__}")
            return func(*args, **kwargs)
        return inner
    return decorator


# ==========================================
# Завдання 11 & 12. Middleware (Auth & Errors)
# ==========================================
def require_auth(func):
    @wraps(func)
    def inner(user, *args, **kwargs):
        if not user.get("authenticated"):
            return "Access denied"
        return func(user, *args, **kwargs)
    return inner

def handle_errors(func):
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            return f"Caught error: {e}"
    return inner

@handle_errors
def divide(a, b): return a / b

print(f"Task 12: {divide(10, 0)}")


# ==========================================
# Завдання 15. Rate limiting
# ==========================================
def limit_calls(n):
    def decorator(func):
        count = 0 
        @wraps(func)
        def inner(*args, **kwargs):
            nonlocal count
            if count < n:
                count += 1
                return func(*args, **kwargs)
            return "Call limit exceeded"
        return inner
    return decorator

@limit_calls(2)
def ping(): return "pong"

print(f"Task 15: {ping()}, {ping()}, {ping()}")


# ==========================================
# Завдання 16. Кешування
# ==========================================
def simple_cache(func):
    cache = {}
    @wraps(func)
    def inner(x):
        if x not in cache:
            cache[x] = func(x)
        return cache[x]
    return inner

@simple_cache
def heavy_task(x):
    print("Calculating heavy task...")
    return x * x

heavy_task(10) 
heavy_task(10) 


# ==========================================
# Завдання 18. Трансформація результату
# ==========================================
def to_uppercase_result(func):
    @wraps(func)
    def inner(*args, **kwargs):
        res = func(*args, **kwargs)
        return res.upper() if isinstance(res, str) else res
    return inner

@to_uppercase_result
def get_msg(): return "hello world"
print(f"Task 18: {get_msg()}")


# ==========================================
# Завдання 20. Functional Request Processing Engine
# ==========================================
@handle_errors
@timer
@require_auth
@positive_only
@logger
def handle_request(user, value):
    return f"Success! User {user['name']} processed {value}"

# Тести
user_ok = {"name": "Alice", "authenticated": True}
user_bad = {"name": "Bob", "authenticated": False}

print("\n--- Final Engine Demo ---")
print(handle_request(user_ok, 100))  # Все ОК
print(handle_request(user_bad, 100)) # Auth Error
print(handle_request(user_ok, -5))   # Positive Only Error
print(handle_request(user_ok, 0))    # (Помилок не буде, просто результат)

if __name__ == "__main__":
    print("\n--- Decorator & Middleware Tasks Completed ---")