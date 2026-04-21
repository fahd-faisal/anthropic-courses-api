from mcp.server.fastmcp import FastMCP
from pydantic import Field
mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

# TODO: Write a tool to read a doc
# TODO: Write a tool to edit a doc
# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


@mcp.tool(
        name="read_doc_contents",
        description="Open a file and read its contents as a string"
        
)
def read_doc_tool(doc_id: str = Field(description="Id of the doc to return")):
    if doc_id not in docs:
        raise ValueError(f"Doc with {doc_id} not found")
    
    return docs[doc_id]



@mcp.tool(
        name="edit_document",
        description="Edit a document by replacing a String with a new String provided"
        
)
def edit_doc_tool(doc_id: str = Field(description="Id of the doc to edit"),
                  old_text: str = Field(description="String to be replaces"),
                  new_text: str = Field(description="New String that will be added in the old text spot")):
    if doc_id not in docs:
        raise ValueError(f"Doc with {doc_id} not found")
    
    docs[doc_id] = docs[doc_id].replace(old_text, new_text)


@mcp.resource(
    "docs://documents",
    mime_type = "application/json"
)
def get_doc_ids_resource() -> list[str]:
    return list(docs.keys())


@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type = "plain/text"
)
def get_docuemnt_resource(doc_id: str) -> str:
    if not doc_id in docs:
        raise ValueError("invalid doc id")
    return docs[doc_id]



if __name__ == "__main__":
    mcp.run(transport="stdio")
