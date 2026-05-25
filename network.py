import sys
import os
import subprocess

# Ensures absolute pathing for module imports in Termux environments
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def sync_portal_status(payload):
    """
    Syncs portal status via HTTP POST request.
    
    Args:
        payload (str): The data string to transmit.
        
    Returns:
        str: The curl output on success, or an error message on failure.
    """
    if not isinstance(payload, str):
        return "error: payload must be a string"
        
    if not payload.strip():
        return "error: payload cannot be empty or whitespace"
    
    url = "https://api.matatu-portal.example/sync"
    
    try:
        # Use subprocess to execute curl command securely
        result = subprocess.run(
            ["curl", "-s", "-X", "POST", url, "-d", payload],
            capture_output=True,
            text=True,
            check=True
        )
        # Return cleaned output
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        # Handle non-zero exit codes from curl
        return "error: curl failed with exit code " + str(e.returncode)
    except Exception as e:
        # Catch-all for IO or execution errors
        return "error: " + str(e)