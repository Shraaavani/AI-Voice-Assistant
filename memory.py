import json
import os

MEMORY_FILE = "memory.json"


def load_memory():

    if not os.path.exists(MEMORY_FILE):
        return []

    with open(MEMORY_FILE, "r") as file:
        return json.load(file)


def save_memory(memory):

    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)


def remember(text):

    memory = load_memory()

    memory.append(text)

    save_memory(memory)

    return "I'll remember that."


def recall():

    memory = load_memory()

    if not memory:
        return ["I don't remember anything yet."]

    return memory


def forget_last():

    memory = load_memory()

    if not memory:
        return "There is nothing to forget."

    memory.pop()

    save_memory(memory)

    return "Okay, I forgot the last thing."


def clear_memory():

    save_memory([])

    return "I cleared all my memories."