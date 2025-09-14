FROM alpine
LABEL maintainer="angel@home.lab"
RUN apk add --update python3 py3-pip
# Or any preferred Python version.
##ADD main.py .
COPY . /src
WORKDIR /src
RUN pip install -r requirements.txt --break-system-packages
EXPOSE 3306
CMD ["python3", "./db_backend.py"]