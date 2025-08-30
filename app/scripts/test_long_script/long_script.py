import asyncio


def sync_long_task(x):
    import time
    time.sleep(5)
    print("sync done", x)


async def async_long_task(x):
    await asyncio.sleep(5)
    print("async done", x)