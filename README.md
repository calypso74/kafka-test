docker-compose down
docker-compose up --build

docker-compose logs -f consumer
docker-compose logs -f producer