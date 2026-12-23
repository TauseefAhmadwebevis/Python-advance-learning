import asyncio

async def fetch_Data():
  print('Fethcing Data')
  await asyncio.sleep(2)
  print('Done Fetching....')
  return {'Data': 1}

async def print_numbers(): 
  for i in range(10):
    print(i)
    await asyncio.sleep(0.25)

async def main():
  task1 = asyncio.create_task(fetch_Data())
  task2 = asyncio.create_task(print_numbers())
  await task2
  value = await task1
  print(value)

asyncio.run(main())