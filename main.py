from fastmcp import FastMCP
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware import Middleware

load_dotenv()

mcp = FastMCP(name="Notes App")
notes: list[str] = []

@mcp.tool()
def get_my_notes() -> str:
    """Get all notes for a user"""
    return "\n".join(notes) if notes else "No Notes"

@mcp.tool()
def add_note(content: str) -> str:
    """Add a note for a user"""
    return f"Added note: {content}"

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000,
        middleware=[Middleware(CORSMiddleware, 
                               allow_origins=["http://localhost:4040"],  # set your frontend origin(s), 
                               allow_credentials=True, 
                               allow_methods=["*"], 
                               allow_headers=["*"],
                               )
                    ]
    )