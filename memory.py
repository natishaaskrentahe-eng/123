"""EVA long-term memory system"""
import json
import sys
from pathlib import Path
from datetime import datetime, timezone

MEMORY_FILE = Path(__file__).with_name("eva_memory.json")


def load_memories():
    if MEMORY_FILE.exists():
        try:
            return json.loads(
                MEMORY_FILE.read_text(encoding="utf-8")
            )
        except (json.JSONDecodeError, OSError):
            return []
    return []


def add_memory(note):
    memories = load_memories()
    memories.append({
        "created_at": datetime.now(timezone.utc).isoformat(),
        "note": note
    })
    MEMORY_FILE.write_text(
        json.dumps(memories, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
    print("EVA: Memory saved!")


def list_memories():
    for item in load_memories():
        print(item["created_at"], item["note"])


def search_memories(keyword):
    for item in load_memories():
        if keyword.lower() in item["note"].lower():
            print(item["note"])


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else ""

    if command == "add":
        add_memory(" ".join(sys.argv[2:]))
    elif command == "list":
        list_memories()
    elif command == "search":
        search_memories(" ".join(sys.argv[2:]))
    else:
        print("EVA Memory System")
        print("add / list / search")
