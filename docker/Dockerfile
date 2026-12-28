FROM python:3.12-slim   #image

WORKDIR /app      #working dir is /app 

COPY requirements.txt .    #copying requirements.txt from current  dir

RUN pip install --no-cache-dir -r requirements.txt   #installing module inside requirements.txt file 

COPY app.py .   # copying the python file 

EXPOSE 5000       # exposing public with 5000 port 

CMD ["python", "app.py"]   # running in app.py file 



#FROM: Gets the Python 3.12 base image.
# WORKDIR: Sets /app as the working directory.
# COPY: Copies requirements.txt.
# RUN: Installs Python dependencies.
# COPY: Copies app.py.
# EXPOSE: Records port 5000 in the image metadata.
# CMD: Configures the command that runs when the container starts.