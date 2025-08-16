# JHC Jupyter Server

A Docker-based Jupyter Lab server setup for multiple student instances with automatic Git repository cloning.

## Features

- 🐳 **Docker-based** - Easy deployment and isolation
- 🔓 **No authentication** - Direct access for LAN environments
- 📚 **Git integration** - Automatically clones repositories on startup
- 🎯 **Multi-instance ready** - Generate multiple student servers
- 💾 **Persistent storage** - Files saved to host machine
- 🔧 **Customizable** - Easy to modify ports, repositories, and settings

## Quick Start

### 1. Generate Docker Compose File

```bash
# Generate with default settings (1 server, port 9001)
python3 docker_compose_generate.py N

# Or modify the script to change settings:
# - N: Number of instances
# - BASE_PORT: Starting port number
# - GIT_URL: Repository to clone
```

### 2. Start the Server

```bash
# Build and start the container
docker compose up --build -d

# Check status
docker compose ps

# View logs
docker compose logs s01
```

### 3. Access Jupyter Lab

Open your browser and go to:
```
http://localhost:9001/lab
```

**No authentication required** - just start coding!

## Configuration

### Single Server Setup

Edit `docker_compose_generate.py`:

```python
# Configuration
N = 1                    # Number of servers
BASE_PORT = 9001         # Starting port
GIT_URL = "https://github.com/your-repo.git"  # Repository to clone
OUTPUT_FILE = Path("docker-compose.yml")
```

### Multiple Servers Setup

```python
# Configuration
N = 50                   # 50 student servers
BASE_PORT = 9001         # Ports: 9001, 9002, 9003, ..., 9050
GIT_URL = "https://github.com/your-repo.git"
```

## File Structure

```
jhc-jupyter-server/
├── docker_compose_generate.py    # Script to generate docker-compose.yml
├── docker-compose.yml            # Generated Docker Compose file
├── Dockerfile                    # Container configuration
├── students/                     # Student directories (auto-created)
│   ├── s01/                      # Student 1 files
│   │   └── steganography/        # Cloned repository
│   ├── s02/                      # Student 2 files
│   └── ...
└── README.md                     # This file
```

## Container Details

### Base Image
- `jupyter/scipy-notebook:latest`
- Includes Python, scipy, pandas, matplotlib, and other scientific packages

### Features
- **No authentication** - Direct access for LAN environments
- **Git repository cloning** - Automatically clones specified repository
- **Persistent storage** - Files mapped to `./students/sXX/` directories
- **Custom Jupyter config** - Disabled tokens and passwords

### Port Mapping
- Container port 8888 → Host port 9001, 9002, 9003, etc.

## Usage Examples

### Development Setup
```bash
# Generate single server for development
python3 docker_compose_generate.py
docker compose up --build -d
# Access at http://localhost:9001/lab
```

### Classroom Setup
```bash
# Generate 30 student servers
# Edit docker_compose_generate.py: N = 30
python3 docker_compose_generate.py
docker compose up --build -d
# Students access at http://localhost:9001/lab, http://localhost:9002/lab, etc.
```

### Custom Repository
```bash
# Edit docker_compose_generate.py
GIT_URL = "https://github.com/your-org/your-repo.git"
python3 docker_compose_generate.py
docker compose up --build -d
```

## Management Commands

```bash
# Start servers
docker compose up -d

# Stop servers
docker compose down

# Rebuild and restart
docker compose up --build -d

# View logs
docker compose logs s01

# Check status
docker compose ps

# Access container shell
docker compose exec s01 bash
```

## Troubleshooting

### Port Already in Use
If port 9001 is busy, change `BASE_PORT` in the script:
```python
BASE_PORT = 9010  # Start from port 9010
```

### Repository Not Cloning
Check the logs:
```bash
docker compose logs s01
```

### Container Won't Start
Check if Docker is running and ports are available:
```bash
docker compose ps
docker compose logs s01
```

### Permission Issues
The container runs as user `jovyan` (UID 1000). If you have permission issues, check the `students/` directory permissions.

## Customization

### Add More Packages
Edit the `Dockerfile` to install additional packages:
```dockerfile
USER root
RUN pip install your-package-name
USER ${NB_UID}
```

### Change Base Image
Modify the `FROM` line in `Dockerfile`:
```dockerfile
FROM jupyter/datascience-notebook:latest  # More packages
# or
FROM jupyter/tensorflow-notebook:latest   # TensorFlow included
```

### Custom Jupyter Config
Edit the Jupyter configuration section in `Dockerfile`:
```dockerfile
RUN mkdir -p /home/jovyan/.jupyter && \
    echo 'c.ServerApp.token = ""' > /home/jovyan/.jupyter/jupyter_server_config.py && \
    echo 'c.ServerApp.password = ""' >> /home/jovyan/.jupyter/jupyter_server_config.py && \
    echo 'c.ServerApp.allow_origin = "*"' >> /home/jovyan/.jupyter/jupyter_server_config.py
```

## Security Notes

⚠️ **Warning**: This setup disables authentication for convenience in LAN environments. 

- Only use on trusted networks
- Don't expose to the internet without proper authentication
- Consider adding authentication for production use

## License

This project is open source. Feel free to modify and distribute as needed.
