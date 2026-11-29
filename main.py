"""Подсчёт суммы продаж."""

import argparse


def main():
    parser = argparse.ArgumentParser(description="Сводка продаж")
    parser.add_argument("amounts", nargs="*", type=int, help="суммы в рублях")
    amounts = parser.parse_args().amounts
    # Складываем суммы отдельных операций.
    total = sum(amounts)
    print(f"Сумма: {total} руб.")
    print(f"Средняя продажа: {total / len(amounts):.2f} руб.")


if __name__ == "__main__":
    main()
