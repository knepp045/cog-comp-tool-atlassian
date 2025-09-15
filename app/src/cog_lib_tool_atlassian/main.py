import logging

from cog_lib_tool_atlassian.routers.health import health_router
from cog_lib_tool_atlassian.routers.tools import tools_router
from cog_lib_tool_atlassian.settings import get_settings
from fastapi import Depends, FastAPI, HTTPException, Security, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastmcp import FastMCP
from fastmcp.server.openapi import RouteMap, RouteType


def get_api_key(
    bearer_credentials: HTTPAuthorizationCredentials = Security(  # noqa: B008
        HTTPBearer(auto_error=False)  # noqa: B008
    ),
) -> str:
    token = None
    # Try Authorization: Bearer <token>
    if bearer_credentials is not None and bearer_credentials.scheme.lower() == "bearer":
        token = bearer_credentials.credentials

    if get_settings().api_keys and token in get_settings().api_keys:
        return token

    # If no valid token found
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or missing API Key",
        headers={"WWW-Authenticate": "Bearer"},
    )


# Configure logger
settings = get_settings()
logger = logging.getLogger(__name__)
logging.basicConfig(
    format="%(levelname)-8s %(asctime)s - %(message)s",
    level=settings.log_level,
    datefmt="%Y-%m-%d %H:%M:%S",
)


# Create app
app = FastAPI(
    title=settings.app_name,
    version="1.0",
    description=settings.description,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add routers
app.include_router(tools_router, dependencies=[Depends(get_api_key)])
app.include_router(health_router)

# Generate an MCP server directly from the FastAPI app
httpmethods = ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "HEAD"]
custom_maps = [
    RouteMap(methods=httpmethods, pattern=r"^/tools/.*", route_type=RouteType.TOOL),
    RouteMap(methods=httpmethods, pattern=r"^/.*", route_type=RouteType.IGNORE),
]

mcp_server = FastMCP.from_fastapi(app)
mcp_app = mcp_server.sse_app()
app.mount("/", mcp_app)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
