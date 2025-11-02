from mcp.server.fastmcp import FastMCP

mcp = FastMCP("File Search Server")

@mcp.tool()
def search_keyword(keyword: str, filepath: str):
    """Search for a keyword in a text file and return lines containing it."""
    try:
        with open(filepath, "r") as f:
            lines = f.readlines()
        matches = [line.strip() for line in lines if keyword.lower() in line.lower()]
        if matches:
            return f"Found {len(matches)} matches:\n" + "\n".join(matches)
        else:
            return "No matches found."
    except FileNotFoundError:
        return "File not found."
    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    mcp.run()
