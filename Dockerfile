# a docker file is a set of instructions which docker uses to build an image. Image is the packaged application which can be run as a container. A container is a running instance of an image.

# use an official python base image
FROM python:3.12-slim

# set the working directory inside container
WORKDIR /app

# copy the requirements file into the container
COPY requirements.txt .

# install python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# copy the rest of the application code into the container
COPY . .

# inform docker about the application port (listening port)
EXPOSE 5050

# start flask application
CMD ["python","app.py"]