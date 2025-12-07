from abc import ABC, abstractmethod

class Strategy(ABC):
    @abstractmethod
    def execute(self, a, b):
        pass

class AddStrategy(Strategy):
    def execute(self, a, b):
        return a + b

class MultiplyStrategy(Strategy):
    def execute(self, a, b):
        return a * b

class Context:
    def __init__(self, strategy: Strategy):
        self.strategy = strategy

    def set_strategy(self, strategy: Strategy):
        self.strategy = strategy

    def run(self, a, b):
        return self.strategy.execute(a, b)

context = Context(AddStrategy())
print(context.run(3, 4))
context.set_strategy(MultiplyStrategy())
print(context.run(3, 4))
