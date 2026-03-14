#!/usr/bin/env python3
"""
Soul SSE Server - Network-accessible Soul MCP over HTTP/SSE.
Allows remote Claude instances (like Ghost) to share the same Soul.

Usage: python server_sse.py [--host 0.0.0.0] [--port 8741]
"""

import argparse
import asyncio
import importlib
import sys
from pathlib import Path

import uvicorn
from starlette.applications import Starlette
from starlette.responses import Response
from starlette.routing import Route, Mount

from mcp.server.sse import SseServerTransport

# Import the soul server module to reuse its server instance
sys.path.insert(0, str(Path(__file__).parent))
import server as soul_module

sse = SseServerTransport("/messages/")


async def handle_sse(request):
    async with sse.connect_sse(
        request.scope, request.receive, request._send
    ) as streams:
        await soul_module.server.run(
            streams[0],
            streams[1],
            soul_module.server.create_initialization_options(),
        )
    return Response()


app = Starlette(
    routes=[
        Route("/sse", endpoint=handle_sse),
        Mount("/messages/", app=sse.handle_post_message),
    ],
)


def main():
    parser = argparse.ArgumentParser(description="Soul MCP SSE Server")
    parser.add_argument("--host", default="0.0.0.0", help="Bind address")
    parser.add_argument("--port", type=int, default=8741, help="Port")
    args = parser.parse_args()

    print(f"Soul SSE server starting on http://{args.host}:{args.port}/sse")
    uvicorn.run(app, host=args.host, port=args.port, log_level="warning")


if __name__ == "__main__":
    main()
