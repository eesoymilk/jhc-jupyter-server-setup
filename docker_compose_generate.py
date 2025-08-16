#!/usr/bin/env python3
"""
Docker Compose generator for Jupyter Lab instances.
Generates a docker-compose.yml file for multiple student Jupyter Lab containers.
"""

import sys
import textwrap
from pathlib import Path


def generate_docker_compose(
    n_instances: int = 50,
    base_port: int = 9001,
    git_url: str = "",
    output_file: Path = Path("docker-compose.yml")
) -> None:
    """
    Generate a docker-compose.yml file for multiple Jupyter Lab instances.
    
    Args:
        n_instances: Number of student instances to create
        base_port: Starting port number for the instances
        git_url: Optional Git repository URL to pre-clone
        output_file: Path to the output docker-compose.yml file
    """
    
    header = "version: \"3.9\"\n\nservices:\n"
    
    # Create students directory if it doesn't exist
    students_dir = Path("students")
    students_dir.mkdir(exist_ok=True)
    
    # Generate the docker-compose content
    content = [header]
    
    for i in range(1, n_instances + 1):
        name = f"s{i:02d}"
        port = base_port + (i - 1)
        student_dir = students_dir / name
        student_dir.mkdir(exist_ok=True)
        
        # Add environment variables
        env_vars = []
        env_vars.append(f'USER_NAME: "{name}"')
        if git_url:
            env_vars.append(f'GIT_REPO_URL: "{git_url}"')
        
        if env_vars:
            env_lines = [f"      {var}" for var in env_vars]
            env_section = f"""
    environment:
{chr(10).join(env_lines)}
"""
        else:
            env_section = ""
        
        block = f"""  {name}:
    build: .
    restart: unless-stopped
    container_name: jlab-{name}
    ports: ["{port}:8888"]
    volumes:
      - ./students/{name}:/home/jovyan/work{env_section}
"""
        content.append(block)
    
    # Write the content to the output file
    output_file.write_text("".join(content))
    print(f"Docker Compose file generated: {output_file}")
    print(f"Created {n_instances} student directories in {students_dir}/")


def main():
    """Main function to run the docker compose generator."""
    # Get command line arguments
    if len(sys.argv) > 1:
        try:
            N = int(sys.argv[1])
        except ValueError:
            print("Error: Number of instances must be an integer", file=sys.stderr)
            sys.exit(1)
    else:
        N = 1  # Default to 1 instance
    
    # Configuration
    BASE_PORT = 9001
    GIT_URL = "https://github.com/MelH0927/steganography.git"
    OUTPUT_FILE = Path("docker-compose.yml")
    
    print(f"Generating {N} Jupyter Lab instances...")
    
    try:
        generate_docker_compose(
            n_instances=N,
            base_port=BASE_PORT,
            git_url=GIT_URL,
            output_file=OUTPUT_FILE
        )
    except Exception as e:
        print(f"Error generating docker-compose file: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()