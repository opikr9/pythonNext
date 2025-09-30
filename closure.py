from typing import Callable
def math(x: int) -> Callable:
    def kuadrat(y: int) -> int:
        return x * y
    return kuadrat

hasil_kuadrat = math(9)
total = hasil_kuadrat(8)
print(total)