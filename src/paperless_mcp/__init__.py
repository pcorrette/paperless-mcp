"""paperless-mcp: a Model Context Protocol server for Paperless-ngx."""

from importlib.metadata import PackageNotFoundError, version

try:
    # Read from the installed distribution: the build derives it from git.
    __version__ = version("paperless-mcp")
except PackageNotFoundError:  # pragma: no cover - running from an uninstalled tree
    __version__ = "0.0.0"
