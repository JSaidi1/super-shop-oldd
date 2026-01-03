import os
import sys
from dotenv import load_dotenv

# ======================================================================================
#                                       CONFIG.
# ======================================================================================
# --- Config for .env file
ENV_FILE_IS_REQUIRED = True
ENV_FILE_NAME = ".env"
MAX_PARENTS_LEVEL = 5 # Maximum number of parent directories in which the .env file will be searched

# ======================================================================================
#                                 LOAD ENV. VARIABLES
# ======================================================================================
# --- Define .env file path
def search_file_in_parents(file_name: str, max_parents_level: int):
    """
    Return the file path if found, otherwise, it returns None.
    """
    # Get the directory where the script is executed
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Search in the current directory first
    if file_name in os.listdir(current_dir):
        return os.path.join(current_dir, file_name)
    # If not found, check the parent directories
    for i in range(max_parents_level):
        # Go up one level in the directory tree
        parent_dir = os.path.abspath(os.path.join(current_dir, '..'))
        # Check if the file exists in the parent directory
        if file_name in os.listdir(parent_dir):
            return os.path.join(parent_dir, file_name)        
        # Update current_dir to the parent directory for the next iteration
        current_dir = parent_dir
    
    return None  # Return None if the file wasn't found

result = search_file_in_parents(ENV_FILE_NAME, MAX_PARENTS_LEVEL)

if not result:
    print(f"\n[WARNING]: environment file '.env' file not found in the current and '{MAX_PARENTS_LEVEL}' parent directories: {result}")
    if ENV_FILE_IS_REQUIRED:
        print(f"The '.env' environment file is required to start the application.")
        sys.exit(1)
    
# --- Load .env file
load_dotenv(result)

# ======================================================================================
#                                 GET ENV. VARIABLES
# ======================================================================================
class BaseSettings:
    """Base configuration shared across all environments"""
    CURRENT_ENV = os.getenv("ENVIRONEMENT", "dev")
    DSN = os.getenv("DSN")


# --- Define settings
settings = BaseSettings()