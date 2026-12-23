import asyncio
from concurrent.futures import ProcessPoolExecutor
from math import isqrt
from time import perf_counter


def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            return False
    return True


def count_primes(start, end):
    return sum(is_prime(n) for n in range(start, end + 1))


async def get_range(index, size):
    await asyncio.sleep(0.1)
    return index * size + 1, (index + 1) * size


async def sequential(count, size):
    results = []
    for index in range(count):
        start, end = await get_range(index, size)
        results.append(count_primes(start, end))
    return results


async def parallel(count, size):
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor(max_workers=4) as pool:
        async def process(index):
            start, end = await get_range(index, size)
            return await loop.run_in_executor(pool, count_primes, start, end)

        return await asyncio.gather(*(process(i) for i in range(count)))


async def main():
    count, size = 4, 50000
    start = perf_counter()
    first = await sequential(count, size)
    print(f'Последовательно: {perf_counter() - start:.3f} с')
    start = perf_counter()
    second = await parallel(count, size)
    print(f'Асинхронно и параллельно: {perf_counter() - start:.3f} с')
    assert first == second
    for i, total in enumerate(second):
        print(f'{i * size + 1}–{(i + 1) * size}: {total}')
    print('Всего простых чисел:', sum(second))


if __name__ == '__main__':
    asyncio.run(main())
