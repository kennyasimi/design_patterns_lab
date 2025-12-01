from abc import ABC, abstractmethod

# Abstract Products
class Button(ABC):
    @abstractmethod
    def click(self):
        pass

class Checkbox(ABC):
    @abstractmethod
    def check(self):
        pass

# Concrete Products for Windows
class WindowsButton(Button):
    def click(self):
        return "Windows button clicked"

class WindowsCheckbox(Checkbox):
    def check(self):
        return "Windows checkbox checked"

# Concrete Products for macOS
class MacButton(Button):
    def click(self):
        return "macOS button clicked"

class MacCheckbox(Checkbox):
    def check(self):
        return "macOS checkbox checked"

# Abstract Factory
class GUIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass
    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        pass

# Concrete Factories
class WindowsFactory(GUIFactory):
    def create_button(self):
        return WindowsButton()
    def create_checkbox(self):
        return WindowsCheckbox()

class MacFactory(GUIFactory):
    def create_button(self):
        return MacButton()
    def create_checkbox(self):
        return MacCheckbox()

# Client Code - works with any factory
def create_ui(factory: GUIFactory):
    button = factory.create_button()
    checkbox = factory.create_checkbox()
    print(button.click())
    print(checkbox.check())

# Create a Windows UI
win_factory = WindowsFactory()
create_ui(win_factory)
# Output:
# Windows button clicked
# Windows checkbox checked

# Create a macOS UI
mac_factory = MacFactory()
create_ui(mac_factory)