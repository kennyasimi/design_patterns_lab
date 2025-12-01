from abc import ABC, abstractmethod

# Product Interface
class Document(ABC):
    @abstractmethod
    def open(self):
        pass

# Concrete Products
class PdfDocument(Document):
    def open(self):
        return "Opening PDF with Acrobat Reader"

class WordDocument(Document):
    def open(self):
        return "Opening DOC with Microsoft Word"

# Creator
class Application(ABC):
    # The Factory Method
    @abstractmethod
    def create_document(self) -> Document:
        pass

    def new_document(self):
        doc = self.create_document()
        return f"App created: {doc.open()}"

# Concrete Creators
class PdfApplication(Application):
    def create_document(self):
        return PdfDocument()

class WordApplication(Application):
    def create_document(self):
        return WordDocument()

# Client Code
pdf_app = PdfApplication()
print(pdf_app.new_document())  # App created: Opening PDF...

word_app = WordApplication()
print(word_app.new_document()) # App created: Opening DOC...