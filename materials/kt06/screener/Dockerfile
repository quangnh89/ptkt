# Use the official Python 3 Alpine base image
FROM python:3.12-alpine

# Set the working directory in the container
WORKDIR /app

# Copy your application code into the container
COPY ./*.py /app
COPY ./requirements.txt /app/

# Install any Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Define the command to run your application
# CMD ["python", "your_script.py"]