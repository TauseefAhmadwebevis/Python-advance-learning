import asyncio
import httpx
import time 

async def fetch_posts(url):
  async with httpx.AsyncClient(timeout=10.0) as client:
    response = await client.get(url)
    response.raise_for_status()
    return response.status_code, response.json()

async def fetch_products(url):
  async with httpx.AsyncClient(timeout = 10.0) as client:
    response = await client.get(url)
    response.raise_for_status()
    return response.status_code, response.json()

async def fetch_lahore_temprature(weather_url):
  async with httpx.AsyncClient(timeout=10.0) as client:
    response = await client.get(weather_url)
    response.raise_for_status()
    return response.status_code, response.json()
  
async def main(): 
  get_posts = asyncio.create_task(fetch_posts("https://jsonplaceholder.typicode.com/posts"))
  get_products = asyncio.create_task(fetch_products("https://dummyjson.com/products"))
  get_temprature = asyncio.create_task(fetch_lahore_temprature("https://api.open-meteo.com/v1/forecast?latitude=31.52&longitude=74.35&current=temperature_2m"))
  
  (posts_status, posts_json), (products_status, products_json), (temprature_api_status, teemprature_count) = await asyncio.gather(get_posts,get_products,get_temprature)
  
  print(f"Posts API Status: {posts_status}")
  print(f"1st Post Title:", posts_json[0]["title"])
  
  print(f"Products API Status: {products_status}")
  print(f"1st Product Title:", products_json["products"][0]["title"])

  print(f"Temprature API status: {temprature_api_status} and current Temprature is: ", teemprature_count['current']['temperature_2m'])



start = time.time()  
asyncio.run(main())

print(f"Total Time: ", (time.time() - start))
