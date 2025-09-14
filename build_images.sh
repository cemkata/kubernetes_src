#! /bin/bash
cd web_db_connect
docker build -t localhost:32000/web_db_connect:latest .
docker push localhost:32000/web_db_connect:latest
cd ..
cd db
docker build -t localhost:32000/db:latest .
docker push localhost:32000/db:latest
cd ..
cd webColors_env
docker build -t localhost:32000/webcolors_env:latest .
docker push localhost:32000/webcolors_env:latest 
cd ..
cd webColors_file
docker build -t localhost:32000/webcolors_file:latest .
docker push localhost:32000/webcolors_file:latest
cd ..
