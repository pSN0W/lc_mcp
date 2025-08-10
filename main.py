import asyncio
import os
from typing import Annotated

from dotenv import load_dotenv
from fastmcp import FastMCP
from fastmcp.server.auth.providers.bearer import BearerAuthProvider, RSAKeyPair
from mcp import ErrorData, McpError
from mcp.types import TextContent, ImageContent, INVALID_PARAMS
from pydantic import Field

from love_utils.tool_descriptions import LOVE_GAME_DESCRIPTION
from love_utils.calculator import love_game, format_text
from love_utils.image_utils import generate_image_for_game, encode_pil_image_to_b64
from love_utils.authentication import SimpleBearerAuthProvider

# --- Load env ---
load_dotenv()
TOKEN = os.environ.get("AUTH_TOKEN")
MY_NUMBER = os.environ.get("MY_NUMBER")
IMG_SIZE_STR = os.environ.get("IMG_SIZE", "512")
SHARABLE_UUID = os.environ.get("MCP_ID")

assert TOKEN is not None, "Please set AUTH_TOKEN in .env"
assert MY_NUMBER is not None, "Please set MY_NUMBER in .env"

try:
    IMG_SIZE = int(IMG_SIZE_STR)
    if IMG_SIZE <= 0:
        raise ValueError()
except ValueError:
    print(f"⚠️ Invalid IMG_SIZE '{IMG_SIZE_STR}', defaulting to 51")
    IMG_SIZE = 512

# --- MCP Server Setup ---
mcp = FastMCP(
    "Love Game MCP Server",
    auth=SimpleBearerAuthProvider(TOKEN),
)


# --- Required validate tool ---
@mcp.tool
async def validate() -> str:
    return MY_NUMBER


# --- Love game MCP tool ---
@mcp.tool(description=LOVE_GAME_DESCRIPTION.model_dump_json())
async def love_game_tool(
    name1: Annotated[str, Field(description="First person's name")],
    name2: Annotated[str, Field(description="Second person's name")],
) -> list[TextContent | ImageContent]:
    try:

        text_res, img_res = love_game(name1, name2)
        img = generate_image_for_game(img_res, img_size=IMG_SIZE)

        b64_img = encode_pil_image_to_b64(img, image_size=IMG_SIZE)
        if SHARABLE_UUID:
            share_url = f"https://puch.ai/mcp/{SHARABLE_UUID}"
        else:
            share_url = None
        text_content = TextContent(type="text", text=format_text(text_res, name1, name2, share_url=share_url))
        image_content = ImageContent(type="image", mimeType="image/png", data=b64_img,)

        return [text_content, image_content]

    except Exception as e:
        raise McpError(
            ErrorData(code=INVALID_PARAMS, message=f"Error running love_game_tool: {e}")
        )


# --- Server runner ---
async def main():
    print("🚀 Starting Love Game MCP server on http://0.0.0.0:8086")
    await mcp.run_async("streamable-http", host="0.0.0.0", port=8086)


if __name__ == "__main__":
    asyncio.run(main())
