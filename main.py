import asyncio
from camoufox.async_api import AsyncCamoufox
# lowkey unfinished you could add proxies or humanize and do image stuff
async def main():
    async with AsyncCamoufox(geoip=True, headless=True) as browser:
        context = await browser.new_context()
        page = await context.new_page()

        async def handle_request(route, request):
            if request.method == "POST" and "duckchat/v1/chat" in request.url:
                try:
                    data = request.post_data_json
                    if callable(data):
                        data = await data

                    for msg in data.get("messages", []):
                        if msg.get("role") == "assistant":
                            for part in msg.get("parts", []):
                                if part.get("type") == "text":
                                    print(f"\n🤖 Duck Reponse=[{part.get("text")}]")

                except Exception as e:
                    print("Error reading request:", e)

            await route.continue_()

        await page.route("**/duckchat/v1/chat", handle_request)

        await page.goto("https://duck.ai")
        # button click
        await page.locator("xpath=/html/body/div[14]/div/div/div[3]/div/button").click()
        # test
        await page.fill('[name="user-prompt"]', '1+1 is what? only say the answer, NOTHING else like ****')
        await page.press('[name="user-prompt"]', 'Enter')
        # its checking the requests so im getting what the AI says after i send a 2nd message
        await page.fill('[name="user-prompt"]', 'thanks')
        await page.press('[name="user-prompt"]', 'Enter')

        while True:
            await asyncio.sleep(1)

asyncio.run(main())