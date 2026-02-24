#Async means: “While waiting, do other work.”

import asyncio
import time

#wrong version
# async def bad_task():
#     print("bad task start")
#     time.sleep(3)  # ❌ blocking
#     print("bad task done")
#
# async def other_task():
#     print("other task start")
#     await asyncio.sleep(1)
#     print("other task done")
#
# async def main():
#     await asyncio.gather(bad_task(), other_task())
#
# asyncio.run(main())

#correct version
async def good_task():
    print("good task start")
    await asyncio.sleep(2)
    print("good task done")

async def other_goodone():
    print("other the good task")
    await asyncio.sleep(2)
    print('other good task done')

async def main():
    await asyncio.gather(good_task(), other_goodone())

asyncio.run(main())