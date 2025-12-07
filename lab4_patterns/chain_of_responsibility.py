from abc import ABC, abstractmethod

class Handler(ABC):
    def __init__(self):
        self.next = None

    def set_next(self, handler):
        self.next = handler
        return handler

    @abstractmethod
    def handle(self, request):
        pass

class AuthHandler(Handler):
    def handle(self, request):
        if request.get("user"):
            if self.next:
                return self.next.handle(request)
            return True
        return False

class RoleHandler(Handler):
    def handle(self, request):
        if request.get("role") == "admin":
            if self.next:
                return self.next.handle(request)
            return True
        return False

auth = AuthHandler()
role = RoleHandler()
auth.set_next(role)

request = {"user": "ken", "role": "admin"}
print(auth.handle(request))
