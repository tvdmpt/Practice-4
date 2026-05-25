from multiprocessing import Process, Queue


def worker(numbers, start_index, q):
    result = []

    for i, num in enumerate(numbers):
        result.append((start_index + i, num ** 2))

    q.put(result)


if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5, 6, 7, 8]

    print(numbers)

    q = Queue()

    mid = len(numbers) // 2

    part1 = numbers[:mid]
    part2 = numbers[mid:]

    print(part1, part2)

    p1 = Process(target=worker, args=(part1, 0, q))
    p2 = Process(target=worker, args=(part2, mid, q))

    p1.start()
    p2.start()

    result1 = q.get()
    result2 = q.get()

    p1.join()
    p2.join()

    combined = result1 + result2
    combined.sort(key=lambda x: x[0])

    final_result = [value for _, value in combined]

    print(result1)
    print(result2)
    print(final_result)