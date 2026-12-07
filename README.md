# Portafolio Técnico DevOps: Sistema de Gestión Documental Administrativo

Este repositorio contiene la solución técnica y la infraestructura como código (IaC) para la plataforma de **Gestión de Documentos Administrativos** de la Unidad Administrativa. La arquitectura sustituye el manejo informal de archivos en carpetas compartidas por un entorno contenerizado, reproducible, seguro y automatizado mediante **Docker Compose** y **GitHub Actions**.

---

## 1. Estructura del Repositorio

La organización del proyecto sigue la estructura mínima recomendada para un repositorio DevOps estandarizado:

```text
.
├── .github/
│   └── workflows/
│       └── ci-pipeline.yml      # Pipeline de CI/CD automatizado con pruebas y DevSecOps
├── api/
│   ├── src/                     # Código fuente de la API Python Flask (app.py)
│   ├── requirements.txt         # Dependencias del backend (Flask, etc.)
│   └── Dockerfile               # Receta de empaquetado para la API basada en python:3.12-slim
├── frontend/
│   ├── src/                     # Interfaz web estática (index.html, styles.css)
│   └── Dockerfile               # Receta de empaquetado del Frontend basada en nginx:alpine
├── .env.example                 # Plantilla declarativa de variables de entorno (sin secretos)
├── .gitignore                   # Reglas de exclusión de Git para evitar fugas de información
├── compose.yaml                 # Definición declarativa multicontenedor (IaC)
└── README.md                    # Manual de instalación, configuración, ejecución y pruebas
```

---

## 2. Requisitos Previos e Instalación

Para ejecutar la solución de forma local en cualquier computador personal se requiere:

* **Docker Desktop** (versión 4.20+ con motor Docker Compose v2 y soporte para WSL 2 en Windows / Docker Engine en Linux y macOS).
* **Git** (versión 2.30+ para clonar y gestionar versiones).
* **Navegador Web** (Chrome, Firefox, Edge o Safari).

---

## 3. Configuración y Prácticas de Seguridad (DevSecOps)

### A. Gestión de Variables de Entorno y Secretos
* **Nunca se deben publicar credenciales reales en el repositorio.**
* Las variables parametrizables se documentan en el archivo `.env.example`:
  ```env
  HOST_PORT=8080
  APP_ENV=development
  API_URL=http://api:5000
  ```
* Para configurar el entorno local, cree una copia llamada `.env`:
  ```bash
  cp .env.example .env
  ```

### B. Protección mediante `.gitignore`
El archivo `.gitignore` previene la subida accidental de archivos sensibles y temporales:
```gitignore
# Archivos de entorno y secretos
.env
.env.local
*.pem
*.key

# Registros y logs
*.log
logs/

# Archivos del sistema y temporales
.DS_Store
Thumbs.db
```

### C. Principio de Mínimo Privilegio y Segmentación de Red
* **Aislamiento de la API:** El servicio `api` expone el puerto `5000` de forma interna dentro de la red privada `devops-red-privada`. **No se expone el puerto 5000 hacia el host anfitrión.**
* **Exposición Unificada:** Únicamente el puerto `8080` del servicio `frontend` (Nginx) se publica hacia el computador anfitrión, actuando como Proxy Inverso.

---

## 4. Guía de Ejecución Local y Despliegue

### Paso 1: Levantar los servicios en segundo plano
```bash
docker compose up -d --build
```

### Paso 2: Verificar el estado de los contenedores y los Healthchecks
```bash
docker compose ps
```
*Compruebe que el servicio `api` se encuentre en estado `Up (healthy)` antes de acceder al frontend.*

### Paso 3: Validar la Infraestructura como Código (IaC)
```bash
docker compose config
```

---

## 5. Pruebas y Verificación de la Solución

1. **Acceso al Frontend Web:**
   Abra el navegador en `http://localhost:8080`. Se desplegará la interfaz de catálogo de documentos.
2. **Prueba del Endpoint de Salud (`/health`):**
   ```bash
   curl -i http://localhost:8080/health
   ```
   *Respuesta esperada:* `HTTP/1.1 200 OK` con JSON `{"status": "healthy", "service": "api-documentos"}`.
3. **Prueba del Endpoint Contextual (`/api/documentos`):**
   ```bash
   curl -i http://localhost:8080/api/documentos
   ```
   *Respuesta esperada:* Estructura JSON con la lista de documentos administrativos.
4. **Verificación de Comunicación Interna por DNS:**
   El frontend redirecciona las peticiones hacia `http://api:5000` utilizando la resolución DNS interna de Docker Compose.
5. **Monitoreo de Registros y Logs:**
   ```bash
   docker compose logs -f
   ```
6. **Detención Ordenada del Entorno:**
   ```bash
   docker compose down
   ```

---

## 6. Integración Continua con GitHub Actions (`ci-pipeline.yml`)

El pipeline automatizado en `.github/workflows/ci-pipeline.yml` ejecuta las siguientes etapas ante cada `push` o `pull_request` a `main`:

1. **Checkout del Código:** Clona el repositorio en el runner `ubuntu-latest`.
2. **Validación de `compose.yaml`:** Copia `.env.example` a `.env` y ejecuta `docker compose config`.
3. **Build de Imágenes:** Compila los contenedores de `frontend` y `api`.
4. **Testing de Endpoints:** Verifica la respuesta HTTP de `/health` y `/api/documentos`.
5. **Escaneo de Vulnerabilidades (DevSecOps Complementario):** Analiza las imágenes con **Trivy** (`aquasecurity/trivy-action`) en busca de CVEs de severidad `CRITICAL` o `HIGH`.
6. **Deploy Simulado:** Muestra el comando declarativo de liberación sin publicar en servidores externos.

---

## 7. Análisis de Resultados y Propuestas de Mejora Continua

### Análisis del Resultado Obtenido
La implementación logró erradicar el problema de las diferencias de entorno (*"funciona en mi máquina"*), garantizando ejecuciones 100% reproducibles localmente. La segmentación de red y la automatización CI aportaron calidad, trazabilidad y visibilidad técnica al ciclo de vida del software.

### Propuestas de Mejora Continua

1. **Automatización (CI/CD):**
   * Implementar un pipeline de **Despliegue Continuo (CD)** completo con aprobación manual (*Gate Approval*) hacia un entorno Staging.
   * Incorporar pruebas de carga automatizadas con herramientas como K6 o JMeter en el pipeline.
2. **Configuración e Infraestructura (IaC):**
   * Migrar la orquestación a **Kubernetes** o **Docker Swarm** para habilitar escalado horizontal automático (*HPA*).
   * Gestionar los secretos con **HashiCorp Vault** o GitHub Encrypted Secrets en lugar de archivos `.env` locales.
3. **Integración y Observabilidad:**
   * Implementar un stack de observabilidad unificado con **Prometheus**, **Grafana** y **Loki** para métricas de tiempo de respuesta, errores y agregación de logs.
   * Configurar políticas de rotación de logs en Docker Compose para evitar saturación de disco.
4. **Seguridad Integrada (DevSecOps):**
   * Configurar los `Dockerfile` para ejecutar las aplicaciones con usuarios no privilegiados (`USER 1000:1000`).
   * Implementar firma digital de imágenes con **Cosign** y análisis estático de código (SAST) con **SonarQube** o **CodeQL**.
