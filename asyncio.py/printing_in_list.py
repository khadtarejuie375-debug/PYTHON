# Print reults after gathering all
import asyncio
async def square(n):
 await asyncio.sleep(2)
 return n * n
async def main():
 results = await asyncio.gather(
 square(2),
 square(3),
 square(4)
 )
 print(results)
await main()