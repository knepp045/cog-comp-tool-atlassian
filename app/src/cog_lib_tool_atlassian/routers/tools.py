from cog_lib_tool_atlassian.tools.confluence import search_cql
from fastapi import APIRouter

tools_router = APIRouter(tags=["tools"], prefix="/tools")


@tools_router.post(
    "/search", operation_id="Search Confluence using Confluence Query Language (CQL)", status_code=200
)
def search(cql: str) -> dict:
    """Search Confluence using Confluence Query Language (CQL)"""
    return search_cql(cql)
