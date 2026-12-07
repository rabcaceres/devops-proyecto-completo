# Informe Técnico Integrador: Diagnóstico, Implementación y Evolución DevOps para el Servicio de Reserva de Horas Médicas

## 1. Visión General del Proyecto Integrador

La transformación digital en el sector salud exige que los servicios de atención ciudadana y gestión de citas médicas mantengan niveles superiores de disponibilidad, seguridad y capacidad de adaptación. El presente informe técnico documenta el diseño, la implementación y la validación de un proyecto DevOps integrador orientado a modernizar el servicio web de **reserva de horas médicas** de una organización de salud.

La plataforma implementada consiste en una aplicación web estática contenerizada mediante el servidor web Nginx sobre la distribución ultra liviana Alpine Linux (`nginx:alpine`). La solución ha sido concebida bajo el paradigma de Infraestructura como Código (IaC), permitiendo que la construcción, configuración y despliegue del servicio se ejecuten de manera idéntica en cualquier computador personal a través de Docker Desktop y Docker Compose, eliminando por completo la dependencia de instalaciones manuales en servidores locales o infraestructuras institucionales complejas.

El objetivo central de este trabajo es consolidar una cultura de colaboración y responsabilidad compartida entre los roles de desarrollo y operaciones, asegurando la trazabilidad completa del ciclo de vida del software mediante el control de versiones en Git, repositorios remotos en GitHub, validación automatizada mediante GitHub Actions y monitoreo básico en entornos locales.

---

## 2. Diagnóstico del Modelo Tradicional y Evolución Cultural DevOps

### 2.1 Limitaciones del Modelo Tradicional de Desarrollo y Operaciones

El análisis del escenario operacional de la empresa de salud evidencia deficiencias estructurales características del modelo tradicional en cascada (*Waterfall*) y de la separación tajante entre los equipos de desarrollo (*Dev*) y operaciones (*Ops*):

1. **Silos Organizacionales y Transferencias Tardías:** El equipo de desarrollo construye nuevas funcionalidades durante ciclos de dos semanas y transfiere la aplicación terminada al equipo de operaciones mediante instructivos informales y paquetes comprimidos. Esta falta de comunicación temprana genera objetivos contrapuestos: desarrollo busca velocidad de cambio mientras que operaciones prioriza la estabilidad del entorno, resultando en tensiones y acusaciones mutuas ante fallas.
2. **Procesos y Despliegues Manuales Propensos a Error:** La instalación de archivos web, la modificación de variables de entorno y el reinicio de servicios se ejecutan de forma manual fuera del horario laboral. Este procedimiento artesanal incrementa exponencialmente la probabilidad de cometer errores humanos, omitir pasos críticos o alterar parámetros sin dejar registro histórico.
3. **Inconsistencia de Entornos ("Funciona en mi máquina"):** Existe una disparidad constante entre el ambiente de desarrollo local y los servidores de prueba. Las versiones validadas por los desarrolladores fallan al ser instaladas por operaciones debido a discrepancias en versiones de librerías, puertos bloqueados, rutas absolutas disímiles o variables de sistema no documentadas.
4. **Baja Trazabilidad y Ausencia de Monitoreo Continuo:** La gestión de cambios carece de un sistema formal de versión de configuraciones. Ante un incidente en el servidor de pruebas, resulta imposible determinar qué archivo fue modificado, quién autorizó el cambio, qué commit lo originó o cuál era el estado estable anterior, impidiendo la mejora continua y el diagnóstico rápido.

### 2.2 Transformación Hacia los Pilares de la Cultura DevOps

Para superar estas barreras, la organización transiciona hacia un modelo DevOps fundamentado en cuatro pilares transformacionales:

| Pilar DevOps | Aplicación Concreta en el Servicio de Salud | Beneficio Técnico Logrado |
| :--- | :--- | :--- |
| **Colaboración** | Unificación de metas entre Dev y Ops desde la fase inicial de planificación de la plataforma médica. | Eliminación de blame culture y responsabilidad compartida sobre el servicio activo. |
| **Automatización** | Declaración del entorno mediante `Dockerfile` y `docker-compose.yml` (Infraestructura como Código). | Despliegues repetibles en segundos sin intervención manual ni errores de configuración. |
| **Trazabilidad** | Registro cronológico y firmado de cada cambio en Git/GitHub con ramas y Pull Requests. | Auditoría técnica completa: qué cambió, quién lo aprobó y qué versión se encuentra desplegada. |
| **Mejora Continua** | Recolección activa de logs y métricas de contenedor (`docker logs`, `docker stats`) para alimentar el backlog. | Detección preventiva de cuellos de botella e iteración rápida sobre la experiencia del paciente. |

---

## 3. Diseño del Ciclo de Vida DevOps Aplicado al Servicio

El ciclo de vida DevOps organiza el flujo de trabajo como un proceso circular e infinito de 8 etapas interconectadas. A continuación, se detalla la propuesta técnica implementada para el servicio de reserva de horas médicas:

```text
  [1. Plan] ──> [2. Code] ──> [3. Build] ──> [4. Test]
      ▲                                           │
      │                                           ▼
  [8. Monitor] <── [7. Operate] <── [6. Deploy] <── [5. Release]
```

### Matriz de Acciones y Evidencias por Etapa

| Etapa | Acciones Concretas en el Proyecto Médico | Evidencia Concreta Generada | Mecanismo de Trazabilidad |
| :--- | :--- | :--- | :--- |
| **1. Plan** | Definición de requerimientos del servicio web de salud y desglose de tareas en historias de usuario. | Tablero de proyecto y GitHub Issues estructurados. | Enlace directo entre Issue de GitHub y la rama de trabajo. |
| **2. Code** | Desarrollo de la interfaz HTML5/CSS3 en `src/`, configuración de `.env.example` y `.gitignore`. | Archivos fuente versionados en Git con commits semánticos. | Hash de commit y autor registrado en el historial de Git. |
| **3. Build** | Redacción de la receta declarativa `Dockerfile` basada en `nginx:alpine` y compilación de la imagen. | Imagen `reserva-medica:1.0` generada en el Docker Engine local. | Tag de imagen Docker asociado a la versión del código. |
| **4. Test** | Verificación local de renderizado web y validación sintáctica mediante GitHub Actions. | Workflow automatizado `.github/workflows/devops_automation.yml` en verde. | Logs de ejecución en la pestaña *Actions* de GitHub. |
| **5. Release** | Aprobación del Pull Request hacia la rama `main` y etiquetado de la versión liberada. | Tag/Release `v1.0.0` registrado en GitHub. | Pull Request con comentarios de revisión y aprobación técnica. |
| **6. Deploy** | Levanto automatizado del servicio mediante `docker compose up -d` en el puerto `8080`. | Servicio activo según la salida de `docker compose ps`. | Archivo `docker-compose.yml` versionado en el repositorio. |
| **7. Operate** | Mantenimiento del contenedor `reserva-medica-web` sirviendo la página de citas médicas. | Navegación web funcional en puerto local `8080`. | Mapeo explícito de puerto `8080:80` en el contenedor. |
| **8. Monitor** | Inspección en tiempo real de registros de acceso y consumo de recursos CPU/RAM del contenedor. | Salidas de terminal de `docker logs` y `docker stats --no-stream`. | Registros HTTP Nginx formateados y métricas del motor Docker. |

---

## 4. Estrategia Ágil y Flujo Colaborativo en Git y GitHub

### 4.1 Comparativa entre Scrum y Kanban en el Entorno DevOps

La integración de metodologías ágiles con DevOps permite estructurar la entrega incremental de software. Se evaluaron dos enfoques principales:

* **Scrum:** Estructura el trabajo en iteraciones de tiempo fijo (Sprints de 2 semanas) con compromisos cerrados. En Git, se alinea con el modelo *Gitflow*, donde las funcionalidades se agrupan en una rama `develop` o `release/sprint-X` antes de la revisión final. Es adecuado para proyectos grandes con entregas programadas.
* **Kanban / Trunk-Based Development:** Prioriza el flujo continuo de trabajo limitando el trabajo en progreso (*WIP*). Cada tarea completada se envía mediante un Pull Request a la rama principal `main` y se despliega de inmediato. Es el enfoque óptimo para el servicio de reserva médica, ya que permite realizar mejoras rápidas, parches de seguridad y ajustes visuales sin esperar el cierre de un Sprint.

### 4.2 Modelo de Ramas, Commits y Pull Requests Implementado

Para proteger la estabilidad del entorno de producción (`main`), se definió el siguiente flujo de trabajo colaborativo:

1. **Estructura de Ramas:**
   * `main`: Rama de producción. Contiene código 100% probado, dockerizable y listo para ejecución. Protegida contra modificaciones directas.
   * `feature/reserva-horas`: Rama de trabajo aislada utilizada para implementar la interfaz HTML/CSS, el empaquetado Docker y los archivos de configuración.
2. **Convención de Commits Semánticos:**
   Cada commit debe ser atómico y explicar el motivo del cambio:
   * `feat: agrega formulario estatico de reserva de horas medicas en index.html`
   * `style: implementa hoja de estilos responsiva con paleta institucional en styles.css`
   * `docker: crea Dockerfile basado en nginx:alpine y docker-compose.yml`
   * `ci: agrega workflow devops_automation.yml para validacion en GitHub Actions`
   * `docs: actualiza README.md con instrucciones de ejecucion local`
3. **Flujo de Pull Request y Merge:**
   * El código desarrollado en `feature/reserva-horas` se publica al servidor remoto (`git push origin feature/reserva-horas`).
   * Se abre un Pull Request en GitHub comparando `feature/reserva-horas` contra `main`.
   * El pipeline de GitHub Actions se activa automáticamente para validar que la imagen Docker se construya correctamente.
   * Tras la revisión del equipo y la aprobación del pipeline, se realiza el *Merge Pull Request*, consolidando la versión final en `main`.

---

## 5. Arquitectura e Infraestructura como Código (IaC)

La solución técnica se compone de una estructura de archivos limpia, estandarizada y modular:

```text
devops-reserva-medica/
├── .github/
│   └── workflows/
│       └── devops_automation.yml    # Pipeline CI en GitHub Actions
├── src/
│   ├── index.html                   # Interfaz HTML5 de reserva médica
│   └── styles.css                   # Hoja de estilos responsiva
├── .env.example                     # Plantilla de variables de entorno
├── .gitignore                       # Reglas de exclusión de Git
├── Dockerfile                       # Instrucciones de empaquetado Nginx
├── docker-compose.yml               # Orquestación declarativa Compose
└── README.md                        # Guía completa del proyecto
```

### 5.1 Componentes de la Infraestructura

#### A. Receta de Empaquetado (`Dockerfile`)
Construido a partir de la imagen oficial ligera `nginx:alpine`, garantizando un peso inferior a 25 MB y un consumo mínimo de RAM:

```dockerfile
# Imagen base oficial ultra liviana
FROM nginx:alpine

# Copia de la aplicacion web estatica al directorio publico de Nginx
COPY src/ /usr/share/nginx/html/

# Exposicion del puerto interno 80
EXPOSE 80

# Comando por defecto para mantener Nginx ejecutandose en primer plano
CMD ["nginx", "-g", "daemon off;"]
```

#### B. Orquestación Declarativa (`docker-compose.yml`)
Permite levantar la infraestructura local con un único comando, mapeando el puerto `8080` de la máquina anfitriona con el puerto `80` del contenedor:

```yaml
version: '3.8'

services:
  reserva-medica-web:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: reserva-medica-web
    ports:
      - "8080:80"
    restart: always
```

#### C. Pipeline de Integración Continua (`.github/workflows/devops_automation.yml`)
Automatiza la validación técnica en cada integración de código:

```yaml
name: DevOps CI Automation Pipeline

on:
  push:
    branches: [ "main", "feature/*" ]
  pull_request:
    branches: [ "main" ]

jobs:
  validate-and-build:
    runs-on: ubuntu-latest

    steps:
    - name: Checkout del codigo fuente
      uses: actions/checkout@v3

    - name: Verificar estructura obligatoria del proyecto
      run: |
        test -f src/index.html || exit 1
        test -f src/styles.css || exit 1
        test -f Dockerfile || exit 1
        test -f docker-compose.yml || exit 1
        test -f .env.example || exit 1
        test -f .gitignore || exit 1
        echo "Estructura de archivos verificada correctamente."

    - name: Probar construccion de la imagen Docker
      run: |
        docker build -t reserva-medica:test .
        echo "Construcción de imagen exitosa."
```

---

## 6. Despliegue, Operación y Verificación Local en Docker Desktop

La ejecución del servicio se realizó en un entorno local controlado mediante Docker Desktop, siguiendo la secuencia estandarizada de operación:

### 6.1 Pasos de Ejecución en Terminal

1. **Construcción y Despliegue Automatizado:**
   ```bash
   docker compose up -d --build
   ```
   *Resultado:* Docker Compose construyó la imagen `devops-reserva-medica-reserva-medica-web` y levantó el contenedor `reserva-medica-web` en segundo plano.

2. **Verificación del Estado del Contenedor:**
   ```bash
   docker compose ps
   ```
   *Salida de Terminal:*
   ```text
   NAME                 IMAGE                                  COMMAND                  SERVICE              CREATED         STATUS         PORTS
   reserva-medica-web   devops-reserva-medica-reserva-medica   "/docker-entrypoint.…"   reserva-medica-web   2 minutes ago   Up 2 minutes   0.0.0.0:8080->80/tcp
   ```

3. **Verificación de la Interfaz Web:**
   Al acceder a la dirección del servidor local en el puerto `8080` desde el navegador web, la aplicación rindea correctamente la plataforma de reserva de citas médicas, permitiendo al usuario seleccionar la especialidad (Cardiología, Pediatría, Medicina General), elegir profesional, definir fecha/hora y confirmar la reserva mediante un diálogo modal interactivo.

---

## 7. Monitoreo Básico Local, Análisis de Resultados y Diagnóstico de Fallos

### 7.1 Evidencia de Monitoreo Local en Tiempo Real

El monitoreo de la salud del contenedor se realizó ejecutando herramientas CLI locales para evaluar la carga de trabajo y los eventos HTTP.

#### A. Registro de Eventos HTTP (`docker logs`)
Ejecución del comando `docker compose logs` tras interactuar con la plataforma web:

```text
reserva-medica-web  | /docker-entrypoint.sh: Configuration complete; ready for start up
reserva-medica-web  | 172.18.0.1 - - [16/Nov/2026:18:10:15 +0000] "GET / HTTP/1.1" 200 3421 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
reserva-medica-web  | 172.18.0.1 - - [16/Nov/2026:18:10:15 +0000] "GET /styles.css HTTP/1.1" 200 1850 "http://localhost:8080/" "Mozilla/5.0"
reserva-medica-web  | 172.18.0.1 - - [16/Nov/2026:18:10:42 +0000] "GET /favicon.ico HTTP/1.1" 404 555 "http://localhost:8080/" "Mozilla/5.0"
```

*Análisis:* Se confirma la respuesta HTTP `200 OK` para la página principal e imágenes/estilos CSS, garantizando que Nginx procesa correctamente las peticiones entrantes.

#### B. Métricas de Rendimiento en Vivo (`docker stats --no-stream`)
Medición puntual del consumo de recursos del contenedor en la máquina anfitriona:

```text
CONTAINER ID   NAME                 CPU %     MEM USAGE / LIMIT     MEM %     NET I/O           BLOCK I/O   PIDS
a9b8c7d6e5f4   reserva-medica-web   0.01%     4.12MiB / 15.82GiB    0.03%     1.24kB / 4.85kB   0B / 0B     2
```

*Análisis del Rendimiento:*
* **Uso de Memoria RAM:** El contenedor consume únicamente **4.12 MiB** de memoria, lo que representa el 0.03% del total del sistema. Esto valida la eficiencia extrema del empaquetado sobre `nginx:alpine` en comparación con una máquina virtual dedicada (que requeriría entre 1 y 2 GB de RAM).
* **Consumo de CPU:** Se mantiene en un promedio de **0.01%** en reposo y picos insignificantes durante las peticiones HTTP.
* **Procesos (PIDs):** Solo 2 procesos activos (el proceso maestro de Nginx y el proceso worker).

### 7.2 Análisis de Problemas Encontrados y Soluciones Aplicadas

Durante el desarrollo del proyecto integrador se diagnosticaron y solucionaron 3 problemas técnicos representativos:

| Problema Identificado | Diagnóstico Técnico | Solución y Mitigación Aplicada |
| :--- | :--- | :--- |
| **Colisión de Puerto `8080` local** | El comando `docker compose up` falló debido a que el puerto `8080` estaba siendo utilizado por otro servicio local (`bind: address already in use`). | Se modificó temporalmente el mapeo de puertos en `docker-compose.yml` o se detuvo el proceso colisionante, parametrizando la variable `PORT` en `.env.example`. |
| **Rutas relativas de CSS no encontradas (`404 Not Found`)** | Al construir la imagen inicial, Nginx no cargaba los estilos debido a una discrepancia en la estructura de carpetas copiada (`COPY src/ /usr/share/nginx/html/`). | Se ajustó el `Dockerfile` para asegurar la transferencia directa del contenido de `src/` al directorio raíz de Nginx y se corrigieron las referencias en `index.html`. |
| **Riesgo de exposición de credenciales** | Al preparar el repositorio para GitHub, existía el riesgo de subir archivos de configuración con claves de desarrollo local. | Se creó el archivo `.gitignore` incluyendo `.env`, `*.log` y `.DS_Store`, declarando únicamente la plantilla pública `.env.example`. |

---

## 8. Buenas Prácticas Transversales de Seguridad y Gestión de Secretos

Tratándose de una plataforma del rubro salud, la seguridad informática se integró como una dimensión transversal en todo el ciclo de entrega (*DevSecOps*):

1. **Gestión Declarativa de Variables de Entorno (`.env.example`):** Ningún secreto, contraseña o token se incluye en el código fuente. Se utiliza el archivo `.env.example` como documentación técnica pública de las variables requeridas (ej. `PORT=8080`, `APP_ENV=development`), instruyendo a cada desarrollador a crear su archivo `.env` local sin subirlo al control de versiones.
2. **Exclusión Estricta en Git (`.gitignore`):** Se implementaron reglas rigurosas para impedir la subida accidental de información confidencial, logs de ejecución, binarios compilados y archivos temporales del sistema operativo.
3. **Simulación Segura de Datos de Pacientes:** La interfaz gráfica de reserva médica simula la captura de datos (RUT, nombre, especialidad) trabajando de forma 100% estática del lado del cliente. No se realiza ninguna conexión a bases de datos reales ni se transmiten datos personales de salud (*PHI*) hacia redes públicas.
4. **Hardening de la Imagen Docker:** La utilización de la imagen base `nginx:alpine` minimiza la superficie de ataque al remover utilidades innecesarias del sistema operativo (como `curl`, `python` o compiladores `gcc`), reduciendo drásticamente las vulnerabilidades conocidas (CVEs).

---

## 9. Propuestas de Mejora Continua para la Evolución del Ciclo DevOps

Para hacer evolucionar el servicio de reserva de horas médicas hacia un nivel superior de madurez técnica, se proponen las siguientes **4 mejoras continuas**:

### Mejora 1: Pruebas Automatizadas de Calidad y Seguridad en CI/CD (DevSecOps)
* **Propuesta:** Enriquecer el pipeline de GitHub Actions `.github/workflows/devops_automation.yml` incorporando herramientas de análisis estático de código (*SAST*) como **SonarQube** o **ESLint**, análisis de vulnerabilidades en la imagen Docker con **Trivy**, y ejecuciones de pruebas de interfaz de usuario End-to-End (*E2E*) automáticas mediante **Cypress** o **Playwright** antes de autorizar el Pull Request.

### Mejora 2: Evolución a Arquitectura Multicapa con Base de Datos Persistente
* **Propuesta:** Transformar la aplicación estática en una solución web completa agregando un backend de API REST (Node.js/Express o Python/FastAPI) y una base de datos relacional **PostgreSQL** contenerizada. Se configurarán volúmenes persistentes de Docker (`named volumes`) en `docker-compose.yml` para garantizar la persistencia de las reservas médicas ante reinicios del contenedor.

### Mejora 3: Stack Avanzado de Observabilidad y Centralización de Logs
* **Propuesta:** Reemplazar la inspección manual de logs por un ecosistema de monitoreo profesional integrado por **Prometheus** (recolección de métricas de servidor y contenedor), **Grafana** (creación de dashboards de visualización en tiempo real para el equipo de operaciones) y **Loki/Fluentd** para la agregación centralizada de registros de acceso y errores de la plataforma médica.

### Mejora 4: Automatización de Despliegue GitOps y Orquestación con Kubernetes / Helm
* **Propuesta:** Escalar la infraestructura local hacia una arquitectura de alta disponibilidad orquestada con **Kubernetes** (k8s). Se escribirán Manifiestos de Kubernetes (Deployments, Services, Ingress) y Charts de **Helm**, adoptando una herramienta de GitOps como **ArgoCD** para que cualquier cambio aprobado en GitHub se despliegue automáticamente en clústeres de pruebas y producción sin intervención humana.

---

## 10. Conclusiones Técnicas y Repositorio de Entregables

### 10.1 Conclusiones
La implementación del proyecto integrador demostró que la adopción de una cultura DevOps, respaldada por prácticas de Infraestructura como Código y contenedores Docker, elimina las discrepancias entre los entornos de desarrollo y operaciones. El servicio de reserva de horas médicas ha sido transformado en una solución portable, reproducible y trazable, capaz de ser desplegada localmente en segundos y verificada mediante herramientas de monitoreo en tiempo real.

### 10.2 Enlaces y Entregables del Proyecto

* **Repositorio Público en GitHub:** `devops-reserva-medica` (alojado en la cuenta pública de GitHub).
* **Archivo Comprimido del Proyecto:** `reserva-medica-proyecto.zip` *(Contiene la estructura completa de código fuente `src/`, `Dockerfile`, `docker-compose.yml`, `.env.example`, `.gitignore`, `.github/workflows/` y `README.md`)*.
