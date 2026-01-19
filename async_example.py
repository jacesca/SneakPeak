import asyncio


async def main():
    print('Hello')
    await asyncio.sleep(2)
    print('World')

asyncio.run(main())


async def main_group():
    await asyncio.gather(
        main(),
        main(),
    )


asyncio.run(main_group())
print('End!')
