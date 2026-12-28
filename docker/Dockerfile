FROM python:3.12-slim   

WORKDIR /app   

COPY requirements.txt .  

RUN pip install --no-cache-dir -r requirements.txt  

COPY app.py .  

EXPOSE 5000    

CMD ["python", "app.py"]  



#FROM: Gets the Python 3.12 base image.
# WORKDIR: Sets /app as the working directory.
# COPY: Copies requirements.txt.
# RUN: Installs Python dependencies.
# COPY: Copies app.py.
# EXPOSE: Records port 5000 in the image metadata.
# CMD: Configures the command that runs when the container starts.