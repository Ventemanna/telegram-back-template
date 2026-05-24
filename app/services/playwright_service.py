from playwright.async_api import Page, async_playwright


async def get_page_text(url: str) -> str:
    """Example: open a URL and return its visible text."""
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(headless=True)
        page: Page = await browser.new_page()
        await page.goto(url)
        text = await page.inner_text("body")
        await browser.close()
    return text
