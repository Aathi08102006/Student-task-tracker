# Use Python base image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create data directory
RUN mkdir -p /app/data

# Copy project files
COPY . .

# Copy existing database into persistent-data location
RUN cp tasks.db /app/data/tasks.db

# Expose Streamlit port
EXPOSE 8501

# Run Streamlit application
CMD ["streamlit", "run", "streamlit_app.py", "--server.address=0.0.0.0"]