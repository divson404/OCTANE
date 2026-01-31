
import asyncio
import time

async def greet(name):
    print(f"Hello, {name}!")
    await asyncio.sleep(2)
    print(f"Done greeting {name}")

async def main():
    task1 = asyncio.create_task(greet("Umar"))
    task2 = asyncio.create_task(greet("Divson"))
    task3 = asyncio.create_task(greet("World"))

    await task1
    await task2
    await task3

if __name__ == "__main__":
    asyncio.run(main())


async def count_num():
    for y in list(range(5)):
        print(y)
    print(time.process_time())

def main():
    return asyncio.run(count_num())
if __name__ == "__main__":
    main()