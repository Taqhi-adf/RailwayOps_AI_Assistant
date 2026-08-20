# ============================================================
# RailwayOps AI Assistant
# ============================================================

FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app


# ------------------------------------------------------------
# System dependencies
# ------------------------------------------------------------

RUN apt-get update && apt-get install -y \
    curl \
    gnupg \
    unixodbc \
    unixodbc-dev \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*


# ------------------------------------------------------------
# Microsoft ODBC Driver 18
# ------------------------------------------------------------

RUN curl -fsSL https://packages.microsoft.com/keys/microsoft.asc \
    | gpg --dearmor \
    -o /usr/share/keyrings/microsoft-prod.gpg

RUN curl -fsSL https://packages.microsoft.com/config/debian/12/prod.list \
    -o /etc/apt/sources.list.d/mssql-release.list

RUN apt-get update && \
    ACCEPT_EULA=Y apt-get install -y \
    msodbcsql18 && \
    rm -rf /var/lib/apt/lists/*


# ------------------------------------------------------------
# Python dependencies
# ------------------------------------------------------------

COPY requirements.txt .

RUN pip install \
    --no-cache-dir \
    --upgrade pip

RUN pip install \
    --no-cache-dir \
    -r requirements.txt


# ------------------------------------------------------------
# Application
# ------------------------------------------------------------

COPY . .


# ------------------------------------------------------------
# Streamlit
# ------------------------------------------------------------

EXPOSE 8501


CMD [
    "streamlit",
    "run",
    "app.py",
    "--server.address=0.0.0.0",
    "--server.port=8501"
]