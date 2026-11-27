def main() -> None:
    print("Hello from ace-coding-pattern-py!!")
    result = sum(1, 2)
    print(f"Result: {result}")


def sum(a: int, b: int) -> int:
    return a + b

if __name__=="__main__":
    main()