# Stage 1: The Builder
# This stage uses a full Python image to install dependencies, including those that need compiling.
FROM python:3.9 as builder

# Set the working directory
WORKDIR /app

# Install build tools needed for compiling some Python packages
RUN apt-get update && apt-get install -y build-essential

# Copy only the requirements file to leverage Docker cache
COPY requirements.txt .

# Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt


# Stage 2: The Final Image
# This stage uses the lightweight "slim" image for the final application.
FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Copy the installed packages from the "builder" stage
COPY --from=builder /usr/local/lib/python3.9/site-packages /usr/local/lib/python3.9/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy the application code
COPY . .

# Command to run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
