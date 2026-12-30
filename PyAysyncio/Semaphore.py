import asyncio
import time

async def fetch_data(task_ID: int, sem: asyncio.Semaphore) -> None:
  async with sem:
    print(f"Task {task_ID} is using Data")
    await asyncio.sleep(1)
    print(f"Task {task_ID} is Completed.")

async def main():
  sem = asyncio.Semaphore(5)
  tasks = [asyncio.create_task(fetch_data(i, sem)) for i in range(15)]
  await asyncio.gather(*tasks)
  
start = time.perf_counter()
asyncio.run(main())
print(f"Total: {time.perf_counter() - start:.2f}s")