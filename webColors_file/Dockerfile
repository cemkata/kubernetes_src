FROM alpine
LABEL maintainer="angel@home.lab"
RUN apk add --update python3 py3-pip
# Or any preferred Python version.
##ADD main.py .
COPY . /src
WORKDIR /src
RUN pip install -r requirements.txt --break-system-packages
EXPOSE 80
CMD ["python3", "./test_app.py"] 
#ENTRYPOINT ["python", "./test_app.py"]