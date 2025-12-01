class AppConfig:
    _instance = None
    _config_data = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def set(self, key, value):
        self._config_data[key] = value

    def get(self, key):
        return self._config_data.get(key)

# Usage
config1 = AppConfig()
config1.set("theme", "dark")

config2 = AppConfig()  # Returns the same instance
print(config2.get("theme"))  # Output: dark
print(config1 is config2)    # Output: True