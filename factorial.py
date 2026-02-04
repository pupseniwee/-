class FactorialCalculator:
    def __init__(self, n: int):
        if n < 0:
            raise ValueError("n повинно бути додатним числом")
        self.n = n
        self._factorial = None

    def calculate(self):
        result = 1
        for i in range(1, self.n + 1):
            result *= i
        self._factorial = result
        return result

    @property
    def factorial(self):
        if self._factorial is None:
            raise ValueError("Спочатку виклич calculate()")
        return self._factorial

  Add FactorialCalculator
