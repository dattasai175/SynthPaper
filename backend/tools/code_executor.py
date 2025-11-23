"""
Code execution in sandbox (Docker primary, Modal.com optional).
Docker is 100% free and self-hosted. Modal.com requires account setup.
"""
import os
import asyncio
from typing import Dict, Optional, Any
import subprocess
import tempfile
from pathlib import Path
import base64


async def execute_code_modal(
    code: str,
    timeout: int = 60,
    api_key: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Execute Python code using Modal.com (requires Modal account setup).
    Note: Modal.com requires deploying functions, so this is a placeholder.
    For production, use Docker (100% free) or set up Modal functions.
    
    Args:
        code: Python code to execute
        timeout: Execution timeout in seconds
        api_key: Modal API key (uses env var if not provided)
    
    Returns:
        Dictionary with execution results
    """
    # Modal.com requires function deployment, not simple REST API
    # This is a placeholder - in production, you'd deploy a Modal function
    # For now, we'll fall back to Docker
    return {
        "success": False,
        "error": "Modal.com requires function deployment. Using Docker fallback.",
        "output": "",
        "plots": [],
    }


async def execute_code_docker(
    code: str,
    timeout: int = 60,
) -> Dict[str, Any]:
    """
    Execute Python code in Docker container (100% free, self-hosted).
    This is the primary execution method - no API keys required.
    
    Args:
        code: Python code to execute
        timeout: Execution timeout in seconds
    
    Returns:
        Dictionary with execution results
    """
    try:
        # Create temporary directory
        with tempfile.TemporaryDirectory() as tmpdir:
            code_path = Path(tmpdir) / "code.py"
            code_path.write_text(code)
            
            # Create output directory for plots
            output_dir = Path(tmpdir) / "output"
            output_dir.mkdir()
            
            # Modify code to save plots to output directory
            modified_code = code.replace("/tmp/", str(output_dir) + "/")
            code_path.write_text(modified_code)
            
            # Run in Docker with volume mounting for plots
            result = subprocess.run(
                [
                    "docker",
                    "run",
                    "--rm",
                    "-v",
                    f"{tmpdir}:/workspace",
                    "-w",
                    "/workspace",
                    "--timeout",
                    str(timeout),
                    "python:3.11-slim",
                    "sh",
                    "-c",
                    "pip install -q matplotlib numpy pandas scipy && python code.py",
                ],
                capture_output=True,
                text=True,
                timeout=timeout + 5,
            )
            
            # Collect plots
            plots = []
            if output_dir.exists():
                for plot_file in output_dir.glob("*.*"):
                    if plot_file.suffix.lower() in [".png", ".jpg", ".jpeg", ".svg", ".pdf"]:
                        try:
                            with open(plot_file, "rb") as f:
                                plot_data = base64.b64encode(f.read()).decode()
                                plots.append({
                                    "filename": plot_file.name,
                                    "data": plot_data,
                                })
                        except Exception as e:
                            print(f"Error reading plot {plot_file}: {e}")
            
            return {
                "success": result.returncode == 0,
                "output": result.stdout,
                "error": result.stderr,
                "exit_code": result.returncode,
                "plots": plots,
            }
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": f"Execution timed out after {timeout} seconds",
            "output": "",
            "plots": [],
        }
    except FileNotFoundError:
        return {
            "success": False,
            "error": "Docker not found. Please install Docker: https://docs.docker.com/get-docker/",
            "output": "",
            "plots": [],
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "output": "",
            "plots": [],
        }


async def execute_code(
    code: str,
    timeout: int = 60,
    provider: str = "docker",
) -> Dict[str, Any]:
    """
    Execute Python code in sandbox.
    
    Args:
        code: Python code to execute
        timeout: Execution timeout in seconds
        provider: Execution provider ("docker" or "modal")
                   Docker is recommended (100% free, no API keys)
    
    Returns:
        Dictionary with execution results
    """
    if provider == "modal":
        result = await execute_code_modal(code, timeout)
        # Always fall back to Docker if Modal fails
        if not result.get("success"):
            return await execute_code_docker(code, timeout)
        return result
    elif provider == "docker":
        return await execute_code_docker(code, timeout)
    else:
        return {
            "success": False,
            "error": f"Unknown provider: {provider}. Use 'docker' (free) or 'modal'.",
            "output": "",
            "plots": [],
        }
