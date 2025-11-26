from setuptools import setup, find_packages

setup(
    name="math-mcp-tools",
    version="1.0.0",
    description="MCP tools for Mathematical operations including calculating Factorial",
    py_modules=["main"],
    install_requires=[
        "mcp>=1.9.4",
    ],
)
