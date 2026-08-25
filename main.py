from fastmcp import FastMCP
import random
import json

#create fastmcp server instance
mcp=FastMCP("Calculator")

@mcp.tool
def add(a:int,b:int)->int:
    """Adds two numbers together.
    Args:
        a:first number
        b:second number
    
    Returns:
        The sum of a and b
    """
    return a+b

@mcp.tool
def random_number(min_val:int=1,max_val:int=100)->int:
    """
    A random integer between min and max value
    """
    return random.randint(min_val,max_val)

@mcp.resource("info://server")
def server_info()->str:
    """
    Get information about this server
    """
    info={
        "name":"Calculator",
        "version":"1.0.0",
        "description":"A basic MCP Server with math tools",
        "tools":["add","random_number"],
        "author":"Sudikhya"
    }
    return json.dumps(info,indent=2)

if __name__=="__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)
    
    