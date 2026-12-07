# Imagen base liviana de Nginx basada en Alpine Linux
FROM nginx:alpine

# Copiar la interfaz web estatica hacia el directorio por defecto de Nginx
COPY ./src /usr/share/nginx/html

EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
