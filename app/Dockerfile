FROM registry.ges.ferlan.it/baseimages/debian-python-ges:python3.10.14-debian-slim-bookworm

# set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV FER_ENV=local

# Create a user
RUN groupadd -g 1000 appgroup
RUN useradd --create-home appuser -g 1000

# Create the working directory
RUN mkdir /opt/app
RUN chown -R appuser:appgroup /opt/app

# Set the working directory
WORKDIR /opt/app

# ENV PYTHONPATH=/opt/app/project

# Copy relevant files
COPY --chown=appuser:appgroup . .

# Install any needed packages specified in pyproject.toml
RUN pip config --user set global.index-url https://proget.ges.ferlan.it/pypi/Python/simple
RUN pip config --user set global.trusted-host proget.ges.ferlan.it
RUN pip install --upgrade pip
RUN pip install uv

# Set the user
USER appuser

RUN uv venv
RUN . .venv/bin/activate
RUN uv sync --frozen --native-tls
