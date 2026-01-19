import asyncio


async def task(name, seconds):
    print(f'Task {name} started')
    await asyncio.sleep(seconds)
    print(f'Task {name} completed')


async def main():
    await asyncio.gather(
        task('A', 2),
        task('B', 3),
    )


asyncio.run(main())
