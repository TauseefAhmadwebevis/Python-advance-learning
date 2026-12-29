import asyncio
import time

async def api_call(url):
  print(f"Calling api for image --- {url}") 
  await asyncio.sleep(2)
  print(f"Recived API response for image ---- {url}")

async def download_image(name):
  print('Start downloading Image')
  await api_call(f"image.com/dlownload/{name}")
  print(f"Image Is Downloaded")

async def main():  
  start = time.time()

  task1 = asyncio.create_task(download_image('image_1.png'))
  task2 = asyncio.create_task(download_image('image_2.png'))
  
  await task1
  await task2

  print("Total TIme Taken is ", (time.time() - start))

asyncio.run(main())