From python:3.10-alpine

WORKDIR /devops-12-factor-app

COPY requirements.txt /devops-12-factor-app

RUN pip install -r requirements.txt --no-cache-dir

COPY . /devops-12-factor-app

CMD python app.py


#This is for running a codebase in a single container
#Here we can also mention the system specific dependencies and code base denpencies for the
#codebase to work properly