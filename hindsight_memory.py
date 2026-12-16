
import json
import os

class HindsightMemory:

    def __init__(self, storage_path="hindsight_store.json"):
        self.storage_path = storage_path

        if not os.path.exists(self.storage_path):
            with open(self.storage_path, "w") as file:
                json.dump([], file)

    def recall(self, query):
        """Retrieve previous deployment experiences."""

        try:
            with open(self.storage_path, "r") as file:
                memories = json.load(file)

            query_words = set(query.lower().split())

            scored_memories = []

            for memory in memories:
                memory_words = set(memory.lower().split())
                score = len(query_words.intersection(memory_words))

                if score > 0:
                    scored_memories.append((score, memory))

            scored_memories.sort(reverse=True)

            return [
                memory for score, memory in scored_memories[:5]
            ]

        except (OSError, json.JSONDecodeError):
            return []

    def retain(self, content):
        """Save a deployment experience."""

        try:
            with open(self.storage_path, "r") as file:
                memories = json.load(file)

        except (OSError, json.JSONDecodeError):
            memories = []

        memories.append(content)

        with open(self.storage_path, "w") as file:
            json.dump(memories, file, indent=4)

        return True
