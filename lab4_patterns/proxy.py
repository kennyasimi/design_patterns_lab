class Service:
    def request(self):
        return "Real service response"

class ServiceProxy:
    def __init__(self, service: Service):
        self.service = service

    def request(self):
        return "Proxy: " + self.service.request()

service = Service()
proxy = ServiceProxy(service)
print(proxy.request())
