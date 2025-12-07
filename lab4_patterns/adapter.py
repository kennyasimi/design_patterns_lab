class OldPrinter:
    def print_text(self, text):
        return f"Old printer: {text}"

class NewPrinter:
    def print_modern(self, text):
        return f"Modern printer: {text}"

class PrinterAdapter:
    def __init__(self, printer: NewPrinter):
        self.printer = printer

    def print_text(self, text):
        return self.printer.print_modern(text)

old = OldPrinter()
new = NewPrinter()
adapter = PrinterAdapter(new)
print(old.print_text("hello"))
print(adapter.print_text("hello"))
