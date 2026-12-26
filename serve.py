"""WebSocket server: one connection = one PLE task."""
import asyncio, json, os
import websockets
from harness import run_task

async def handler(ws):
    raw = await ws.recv()
    task = json.loads(raw)
    await run_task(ws, task)

async def main():
    port = int(os.environ["PORT"])
    async with websockets.serve(handler, "0.0.0.0", port, max_size=16*1024*1024):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
