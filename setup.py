from setuptools import setup

setup(
    name="math_mcp_tools",
    version="1.0.0",
    description="MCP tools for Mathematical operations including calculating Factorial",
    py_modules=["main", "__main__"],
    install_requires=[
        "mcp>=1.9.4",
    ],
    entry_points={
        "console_scripts": [
            "math-mcp-tools=main:main",
        ],
    },
)
