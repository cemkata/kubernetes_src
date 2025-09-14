small python projects to play with docker/kubernetes:

 webColors_file - renders a simple page but loads the color from a file -- /etc/web-colors/COLOR
 
 webColors_env - renders a simple page but loads the color from a envierment value -- COLOR
 
 web_db_connect and db - are client server app to test and work with files and folders and conection between two pods/containers. The connection is http and it is simple CRUD app.
 
 db - needs the file "/etc/DABASEPATH.ini", where the working path for the database is stored. The port is hard coded as 3306

 web_db_connect - needs 2 envierment value: DB_SERVER, DB_PORT
