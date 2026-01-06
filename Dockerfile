# Use an official Python runtime as a parent image
FROM python:3.12-slim

# Set the working directory in the container
WORKDIR /app

# Install system dependencies for build
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy the requirements file into the container
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Create models and data directories if they don't exist
RUN mkdir -p models data

# The model needs to be trained, but for the container to be ready, 
# we expect the user to have trained it or we can run training here.
# For simplicity, we'll assume the user might want to train inside.
# RUN python src/download_data.py && python src/preprocess.py && python src/train.py

# Make port 5000 available to the world outside this container
EXPOSE 5000

# Define environment variable for Python path
ENV PYTHONPATH=/app

# Run app.py when the container launches
CMD ["python", "src/app.py"]
