# yachai.back v1.0.2
 
## Requirements

### 1. Instalar las dependencias

```
conda install --file requirements.txt
```

### 2. Configurar MySQL localmente

Asegurarse que está instalado y está corriendo, después:

```sql
CREATE DATABASE chatbot_db;
CREATE USER 'django_user'@'localhost' IDENTIFIED BY 'user_secret_password';
GRANT ALL PRIVILEGES ON chatbot_db.* TO 'django_user'@'localhost';
FLUSH PRIVILEGES;
```

> You can run these commands from the MySQL shell: `mysql -u root -p`

### 3. Configurar las variables de entorno

Seguir la estructura del example.env

### 4. Aplicar migrations

Once your virtual environment is active:

```
python manage.py makemigrations
# python manage.py sqlmigrate chatbot 0001
python manage.py migrate
```

### 5. Ejecutar

```
python manage.py runserver 0.0.0.0:8000
```

### Docker (develop only)
Initialize the container

```
docker run --name chatbot_bd_container   -e MYSQL_ROOT_PASSWORD=root_secret_password   -e MYSQL_DATABASE=chatbot_db   -e MYSQL_USER=django_user   -e MYSQL_PASSWORD=user_secret_password   -p 3307:3306   -v mysql_data:/var/lib/mysql   -d mysql:8.0
```

Check if is running 

```
docker ps
```

Turn on if necessary

```
docker start chatbot_bd_container
```

#### Usage

```
http://localhost:8000/chatbot/api/conversation/
```

### 6.Deployment server
```
gunicorn config.asgi:application     -k uvicorn.workers.UvicornWorker     --workers 1     --worker-connections 1000     --timeout 120     --bind 0.0.0.0:8691
```
