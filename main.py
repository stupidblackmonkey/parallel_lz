import asyncio
from lab import ParallelLab

def progress_callback(tekushchee, vsego):
    print(f"Прогресс: {tekushchee}/{vsego} элементов обработано")

async def main():
    lab = ParallelLab()

    print("Задание 1")
    lab.zadanie1(progress_callback)

    print("\nЗадание 2")
    lab.zadanie2()

    print("\nЗадание 3")
    await lab.zadanie3()

if __name__ == "__main__":
    asyncio.run(main())
