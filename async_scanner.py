import asyncio
import aiohttp
from rich.console import Console
from rich.table import Table

console = Console()

URLS = [
    "https://google.com",
    "https://facebook.com",
    "https://amazon.com",
    "https://yahoo.com",
    "https://netflix.com",
    "https://youtube.com",
    "https://github.com",
    "https://twitter.com",
    "https://reddit.com",
    "https://stackoverflow.com"
]

async def check_url(session, url: str) -> dict:
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=3)) as response:
            return {"url": url, "status": response.status, "error": None}
    except Exception as e:
        return {"url": url, "status": None, "error": str(e)}

async def scan_all(urls: list) -> None:
    async with aiohttp.ClientSession() as session:
        tasks = [check_url(session, url) for url in urls]
        results = await asyncio.gather(*tasks)

    table = Table(title="Async URL Scanner Results")
    table.add_column("URL", style="cyan")
    table.add_column("Status", style="white")
    table.add_column("Result", style="white")

    for result in results:
        if result["error"]:
            table.add_row(result["url"], "ERROR", result["error"][:40])
        elif result["status"] == 200:
            table.add_row(result["url"], str(result["status"]), "[green]OK[/green]")
        else:
            table.add_row(result["url"], str(result["status"]), "[yellow]Check manually[/yellow]")

    console.print(table)

if __name__ == "__main__":
    asyncio.run(scan_all(URLS))
