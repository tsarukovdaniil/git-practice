"""Подсчёт суммы продаж."""

import argparse


def main():
    parser = argparse.ArgumentParser(description="Сводка продаж")
    parser.add_argument("amounts", nargs="*", type=int, help="суммы в рублях")
    amounts = parser.parse_args().amounts
    # Складываем суммы отдельных операций.
    print(f"Сумма: {sum(amounts)} руб.")


if __name__ == "__main__":
    main()
