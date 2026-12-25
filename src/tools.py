"""Function-calling toolkit stub."""

from __future__ import annotations

def get_weather(city: str) -> str:
    return f"Stub weather for {city}: 22C, clear"

TOOLS = {"get_weather": get_weather}

def main() -> None:
    print("Function Calling Kit starter")
    print(TOOLS["get_weather"]("Islamabad"))

if __name__ == "__main__":
    main()
