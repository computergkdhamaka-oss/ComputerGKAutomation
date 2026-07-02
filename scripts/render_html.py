import asyncio
import os
from playwright.async_api import async_playwright

async def main():

    os.makedirs("../temp", exist_ok=True)

    async with async_playwright() as p:

        browser = await p.chromium.launch(
            headless=True
        )

        for i in range(1, 6):

            try:

                page = await browser.new_page(
                    viewport={
                        "width": 900,
                        "height": 1600
                    }
                )

                html_file = os.path.abspath(
                    f"../temp/html/q{i}.html"
                )

                html_url = (
                    "file:///" +
                    html_file.replace("\\", "/")
                )

                print(f"Loading q{i}.html")

                await page.goto(
                    html_url,
                    wait_until="networkidle",
                    timeout=30000
                )

                await page.wait_for_timeout(1000)

                await page.screenshot(
                    path=f"../temp/q{i}.png"
                )

                print(f"Created q{i}.png")

                await page.close()

            except Exception as e:

                print(
                    f"ERROR IN q{i}.html"
                )

                print(str(e))

                try:
                    await page.close()
                except:
                    pass

        await browser.close()

asyncio.run(main())