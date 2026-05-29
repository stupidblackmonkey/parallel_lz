import asyncio
import time
import multiprocessing

class ParallelLab:
    def __init__(self):
        pass

    def zadanie1(self, callback):
        for i in range(1, 51):
            time.sleep(1)
            callback(i, 50)

    @staticmethod
    def _schitat_factorial(n):
        resultat = 1
        for i in range(1, n + 1):
            resultat *= i
        return resultat

    def zadanie2(self):
        chisla = list(range(1, 1501))
        
        vremya_start = time.time()
        posled_rez = [self._schitat_factorial(n) for n in chisla]
        posled_vremya = time.time() - vremya_start

        vremya_start = time.time()
        with multiprocessing.Pool() as pool:
            parall_rez = pool.map(self._schitat_factorial, chisla)
        parall_vremya = time.time() - vremya_start
        
        with open("factorials.txt", "w", encoding="utf-8") as f:
            for rez in parall_rez:
                f.write(f"{rez}\n")
        
        print("Список полученных результатов:")
        print(parall_rez)
        print("\nОтчет по заданию 2")
        print(f"Последовательное: {posled_vremya:.4f} сек")
        print(f"Параллельное: {parall_vremya:.4f} сек")
        print(f"Результаты совпадают: {posled_rez == parall_rez}")
        print("список создан и результаты успешно сохранены в файл factorials.txt")

    async def _async_rabotnik(self):
        await asyncio.sleep(2)
        raise ValueError("Ошибка в асинхронной задаче")

    async def zadanie3(self):
        try:
            await self._async_rabotnik()
        except ValueError as e:
            print(f"Перехвачено исключение: {e}")
