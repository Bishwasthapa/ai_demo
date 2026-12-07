"""Tiny teaching example: an MCP tool that returns a made-up PR diff."""

from mcp.server.fastmcp import FastMCP

server = FastMCP("tiny-pr-demo")


@server.tool()
def get_sample_pr_diff() -> str:
    """Return a sample code change for an AI reviewer to inspect."""
    return """diff --git a/shop.py b/shop.py
--- a/shop.py
+++ b/shop.py
@@ -1,2 +1,2 @@
-return subtotal - coupon
+return max(0, subtotal - coupon)
"""


if __name__ == "__main__":
    server.run(transport="stdio")
