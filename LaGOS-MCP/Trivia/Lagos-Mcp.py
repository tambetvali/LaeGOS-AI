from fastmcp import FastMCP

mcp = FastMCP("lagos-mcp")

ABOUT = "Content for Laegna and SpiReason, my science and spirituality. Look for linked applets, apps and paglets which are at different addresses, typically linked in both ways or declared on my sites, and in their own, as belonging to Laegna, SpiReason or their associated content."

MAIN_3 = [
    {
        "label": "home",
        "url": "https://spireason.neocities.org/",
        "also": "https://github.com/tambetvali/SpiReasonChristmas2026",
    },
    {
        "label": "collections",
        "url": "https://github.com/tambetvali/",
    },
    {
        "label": "studybook",
        "url": "https://laegna.notaku.site/",
        "also": "https://assorted-canopy-961.notion.site/Laegna-1a575bfc115480a38129e9a9787ab565?pvs=74",
    },
]

SPECIAL_2 = [
    {
        "label": "symbolics",
        "url": "https://spireason.neocities.org/Symbolics/",
    },
    {
        "label": "licence",
        "url": "https://github.com/tambetvali/LaeArve?tab=License-1-ov-file#creative-commons-attribution-noncommercial-sharealike-40-international",
    },
]

@mcp.tool()
def get_main_links() -> dict:
    return {
        "about": ABOUT,
        "main_3": MAIN_3,
        "special_2": SPECIAL_2,
    }

if __name__ == "__main__":
    mcp.run()
