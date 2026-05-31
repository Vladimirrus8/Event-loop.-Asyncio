export PGPASSWORD=secret
psql --host 127.0.0.1 -p 5431 -U swapi -d postgres -c "DROP DATABASE IF EXISTS swapi"
psql --host 127.0.0.1 -p 5431 -U swapi -d postgres -c "CREATE DATABASE swapi"-c "CREATE DATABASE swapi"