
from hindsight_memory import HindsightMemory

memory = HindsightMemory()

try:
    result = memory.retain(
        "Test deployment: Database connection failed due to incorrect URL. "
        "Solution: Configure the correct database URL."
    )

    print("Memory stored successfully!")

    memories = memory.recall("database connection failure")

    print("\nRetrieved memories:")
    print(memories)

except Exception as e:
    print("Hindsight Error:", e)
