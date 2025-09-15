from atlassian import Confluence

from cog_lib_tool_atlassian.settings import get_settings

confluence = Confluence(
    url=get_settings().confluence_host,
    token="<token>"
)

def search_cql(cql: str) -> str:
    return confluence.cql(cql)
