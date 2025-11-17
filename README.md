1. Cómo ejecutar
Construir y levantar toda la infraestructura: 
cd docker
docker-compose up -d

2. Verificar los contenedores
docker ps

Debes ver:

mongo1

mongo2

mongo3

webapp

load-balancer

3. Probar la aplicación

Aplicación Flask:
-> http://localhost:5000

Balanceador Nginx:
-> http://localhost/

Comprobar conexión a MongoDB:
-> http://localhost/status

4. Ejecutar pruebas de carga
python scripts/load_test.py