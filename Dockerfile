FROM jupyter/scipy-notebook:latest

USER root

# Set environment variables
ENV JUPYTER_ENABLE_LAB=yes
ENV JUPYTER_TOKEN=""
ENV JUPYTER_PASSWORD=""
ENV JUPYTER_ALLOW_ORIGIN="*"
ENV JUPYTER_IP="0.0.0.0"
ENV JUPYTER_PORT="8888"

# Create Jupyter config to disable authentication
RUN mkdir -p /home/jovyan/.jupyter && \
    echo 'c.ServerApp.token = ""' > /home/jovyan/.jupyter/jupyter_server_config.py && \
    echo 'c.ServerApp.password = ""' >> /home/jovyan/.jupyter/jupyter_server_config.py && \
    echo 'c.ServerApp.allow_origin = "*"' >> /home/jovyan/.jupyter/jupyter_server_config.py && \
    echo 'c.ServerApp.ip = "0.0.0.0"' >> /home/jovyan/.jupyter/jupyter_server_config.py && \
    echo 'c.ServerApp.port = 8888' >> /home/jovyan/.jupyter/jupyter_server_config.py && \
    echo 'c.ServerApp.allow_root = True' >> /home/jovyan/.jupyter/jupyter_server_config.py && \
    echo 'c.ServerApp.root_dir = "/home/jovyan"' >> /home/jovyan/.jupyter/jupyter_server_config.py

# Create a startup script
RUN echo '#!/bin/bash' > /usr/local/bin/start-jupyter.sh && \
    echo '' >> /usr/local/bin/start-jupyter.sh && \
    echo 'if [ -n "$GIT_REPO_URL" ]; then' >> /usr/local/bin/start-jupyter.sh && \
    echo '  cd /home/jovyan/work' >> /usr/local/bin/start-jupyter.sh && \
    echo '  repo_name=$(basename "$GIT_REPO_URL" .git)' >> /usr/local/bin/start-jupyter.sh && \
    echo '  if [ ! -d $repo_name/.git ]; then' >> /usr/local/bin/start-jupyter.sh && \
    echo '    git clone "$GIT_REPO_URL"' >> /usr/local/bin/start-jupyter.sh && \
    echo '  fi' >> /usr/local/bin/start-jupyter.sh && \
    echo 'fi' >> /usr/local/bin/start-jupyter.sh && \
    echo '' >> /usr/local/bin/start-jupyter.sh && \
    echo 'exec start-notebook.sh' >> /usr/local/bin/start-jupyter.sh && \
    chmod +x /usr/local/bin/start-jupyter.sh

# Switch back to default user
USER ${NB_UID}

# Set the default command
CMD ["/usr/local/bin/start-jupyter.sh"]
