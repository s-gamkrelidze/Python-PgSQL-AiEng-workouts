"""
Async image-pipeline exercises

Work through these in order, using acync_task.py as a reference only after
trying each step yourself:

1. Implement download_image: use the shared HTTP client to download one image
   asynchronously, save it under RAW_PICS_DIR, and return its Path. Use the
   semaphore so no more than its limit are downloaded at once.
2. Implement download_images: create one task per URL with asyncio.TaskGroup.
   Return the downloaded paths in the same order as the input URLs.
3. Implement process_image: keep the CPU-heavy image work synchronous.
   Implement process_images by sending each image to a ProcessPoolExecutor
   with loop.run_in_executor, then return the results.
4. Implement main: await the download and processing steps, and print how long
   each stage took.

Start by testing with just two URLs. Check that the expected files appear in
work_image_raw and work_image_proc before trying the full list.
"""

import asyncio
from concurrent.futures import ProcessPoolExecutor
import os
from pathlib import Path
import aiofiles
import httpx
from transformers import ResNetBackbone


DOWNLOAD_LIMIT = 4
CPU_WORKERS = os.cpu_count() or 1

RAW_PICS_DIR = Path(__file__).resolve().parent  / "work_image_raw"
RAW_PICS_DIR.mkdir(parents=True, exist_ok=True)

PROC_PICS_DIR = Path(__file__).resolve().parent / "work_image_proc"
PROC_PICS_DIR.mkdir(parents=True, exist_ok=True)

IMAGE_URLS = [
    "https://images.unsplash.com/photo-1516117172878-fd2c41f4a759?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1532009324734-20a7a5813719?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1524429656589-6633a470097c?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1530224264768-7ff8c1789d79?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1564135624576-c5c88640f235?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1541698444083-023c97d3f4b6?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1522364723953-452d3431c267?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1516972810927-80185027ca84?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1550439062-609e1531270e?w=1920&h=1080&fit=crop",
    "https://images.unsplash.com/photo-1549692520-acc6669e2f0c?w=1920&h=1080&fit=crop",
]



async def download_single_image(
    client: httpx.AsyncClient,
    url: str,
    image_number: int,
    semaphore: asyncio.Semaphore,
):
    """Exercise 1: asynchronously download and save one image."""

    async with semaphore:
        print("Images dowloading has been started ...")

        responce = await client.get(url, timeout=10, follow_redirects=True) 
        file_name = f'Image N: {image_number}'
        down_image_path =  Path(__file__).resolve().parent / "downloaded_images" / file_name
        print(down_image_path)

        async with aiofiles.open(down_image_path, 'wb') as file:
            async for bytes in responce.aiter_bytes(chunk_size=8192):
                await file.write(bytes)
        print('Images downlaoding finished')

        return down_image_path



async def downloadl_images(urls: list) -> list[Path]:

    dl_semaph = asyncio.Semaphore(4)
    async with httpx.AsyncClient() as client:
        async with asyncio.TaskGroup() as task:
            tasks = [
                task.create_task(download_single_image(client, url, num, dl_semaph)) for num, url in enumerate(urls, start=1)
            ]
            image_path = [task.result() for task in tasks] 

    return image_path


async def download_images(urls: list[str]) -> list[Path]:
    """Exercise 2: download URLs concurrently, respecting DOWNLOAD_LIMIT."""
    pass


def process_image(image_path: Path) -> Path:
    """Exercise 3a: apply an image transformation and save the result."""
    pass


async def process_images(image_paths: list[Path]) -> list[Path]:
    """Exercise 3b: run CPU-heavy image work in a process pool."""
    pass


async def main() -> None:
    """Exercise 4: run the pipeline and report download/processing times."""
    pass

if __name__ == "__main__":
    # asyncio.run(main())

    # asyncio.run(download_images(IMAGE_URLS))

