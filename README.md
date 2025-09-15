# Description
MCP toolserver that can be used to retrieves the meaning of Belastingdienst acronyms

# Settings
cog_lib_tool_afko
See `app/src/cog_lib_tool_afko/settings.py` for which parameters you can set.
You can change the default values in the config, create an `.env` file or override them using environment variables.

# Run locally
- Install packages
  - `uv pip install -e .`
- Install full fastapi
  - `uv pip install fastapi[standard]
- Run the server
  - `fastapi run /path/to/main.py
