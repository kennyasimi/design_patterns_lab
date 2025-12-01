from abc import ABC, abstractmethod

# The complex Product
class Computer:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.storage = None

    def __str__(self):
        return f"Computer: CPU={self.cpu}, RAM={self.ram}, Storage={self.storage}"

# Abstract Builder
class ComputerBuilder(ABC):
    def __init__(self):
        self.computer = Computer()

    @abstractmethod
    def set_cpu(self):
        pass
    @abstractmethod
    def set_ram(self):
        pass
    @abstractmethod
    def set_storage(self):
        pass

    def get_computer(self):
        return self.computer

# Concrete Builders
class GamingComputerBuilder(ComputerBuilder):
    def set_cpu(self):
        self.computer.cpu = "Intel Core i9"
    def set_ram(self):
        self.computer.ram = "32GB DDR5"
    def set_storage(self):
        self.computer.storage = "2TB NVMe SSD"

class OfficeComputerBuilder(ComputerBuilder):
    def set_cpu(self):
        self.computer.cpu = "Intel Core i5"
    def set_ram(self):
        self.computer.ram = "16GB DDR4"
    def set_storage(self):
        self.computer.storage = "512GB SSD"

# Director (Optional)
class Director:
    def __init__(self, builder: ComputerBuilder):
        self.builder = builder

    def build_computer(self):
        self.builder.set_cpu()
        self.builder.set_ram()
        self.builder.set_storage()
        return self.builder.get_computer()

# Usage
print("Building a Gaming PC:")
gaming_builder = GamingComputerBuilder()
director = Director(gaming_builder)
gaming_pc = director.build_computer()
print(gaming_pc)

print("\nBuilding an Office PC (without Director):")
office_builder = OfficeComputerBuilder()
office_builder.set_cpu()
office_builder.set_ram()  # Could skip steps or change order
office_pc = office_builder.get_computer()
print(office_pc)