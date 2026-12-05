import json
import os


class MemorySystem:

    def __init__(self):
        self.memory_file = "brain_memory.json"
        self.data = {}

        self.load_memory()

    def load_memory(self):

        if os.path.exists(self.memory_file):

            with open(self.memory_file, "r", encoding="utf-8") as file:
                self.data = json.load(file)

        else:
            self.data = {}

    def save_memory(self):

        with open(self.memory_file, "w", encoding="utf-8") as file:
            json.dump(
                self.data,
                file,
                ensure_ascii=False,
                indent=4
            )

    def remember(self, key, value):

        self.data[key] = value
        self.save_memory()

    def recall(self, key):

        return self.data.get(key)

    def forget(self, key):

        if key in self.data:
            del self.data[key]
            self.save_memory()

    def get_all_memory(self):

        return self.data