# `dexonline-ds`


## Setup

- download database dump:
```
wget https://dexonline.ro/static/download/dex-database.sql.gz
```

- start `mariadb` server
```
docker compose up -d mariadb
```

- create database called `dexonline`
```
docker compose exec mariadb \
  mariadb -u root --password=secret -e 'CREATE DATABASE dexonline'
```

- restore database from dump
```
gunzip < dex-database.sql.gz \
  | docker compose exec -T mariadb \
    mariadb -u root --password=secret dexonline
```


## Obtaining inflection statistics

- run `export.sql` to get `export.csv`

- run `main.py` to get `stats.txt`
```
python3 -m main > stats.txt
```
