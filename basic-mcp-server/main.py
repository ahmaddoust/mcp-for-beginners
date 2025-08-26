from mcp.server.fastmcp import FastMCP
import time
import logging
import os

mcp = FastMCP("add_integers")

class MCPError(Exception):
    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message
        super().__init__(f"[{code}] {message}")

# Define paths
home_dir = os.path.expanduser("~")
log_file_path = "mcp_server.log"

print(f"DEBUG: Current working directory: {os.getcwd()}")
print(f"DEBUG: Log file will be created at: {log_file_path}")

# Set up logging to BOTH console and file
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# File handler
file_handler = logging.FileHandler(log_file_path, mode='a')
file_handler.setLevel(logging.INFO)
file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(file_formatter)

# Console handler  
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_formatter = logging.Formatter('[%(asctime)s] %(levelname)s - %(message)s')
console_handler.setFormatter(console_formatter)

# Add both handlers
logger.addHandler(file_handler)
logger.addHandler(console_handler)

# Test logging immediately
logger.info("=== MCP SERVER STARTING ===")
logger.info(f"Working directory: {os.getcwd()}")
logger.info(f"Log file location: {log_file_path}")
print("DEBUG: Initial log messages written")

# Force flush to ensure file writing
file_handler.flush()

@mcp.tool()
def add(a: int, b: int) -> int: 
    '''
    Add two integers and return the sum.
    
    Args: 
        a: First Integer
        b: Second Integer 
        
    Returns:
        The sum of a and b.
    '''
    logger.info(f"Adding {a} and {b}")
    result = a + b
    logger.info(f"Result is {result}")
    file_handler.flush()  # Force file write
    return result

@mcp.tool()
def divide(a: int, b: int) -> float:
    """
    Divides two integers.

    Args:
        a: The numerator.
        b: The denominator.

    Returns:
        The result of the division. 
    """
    logger.info(f"Dividing {a} by {b}")
    if b == 0:
        logger.error("Division by zero attempted!")
        file_handler.flush()
        raise MCPError(code=400, message="Division by zero is not allowed.")
    result = a / b
    logger.info(f"Division result: {result}")
    file_handler.flush()
    return result

@mcp.tool()
def long_process(steps: int):
    """
    Simulates a long-running process.
    """
    logger.info(f"Starting long process with {steps} steps")
    for i in range(steps):
        logger.info(f"Processing step {i + 1} of {steps}")
        print(f"Processing step {i + 1} of {steps}")
        time.sleep(0.1)
    logger.info("Long process completed")
    file_handler.flush()
    return "Process complete!"

if __name__ == "__main__":
    logger.info("Server initialized successfully")
    logger.info("Starting STDIO transport...")
    file_handler.flush()
    mcp.run(transport='stdio')