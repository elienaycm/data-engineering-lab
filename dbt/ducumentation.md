| Instrucción | Explicación |
|---|---|
| FROM | Imagen base Python 3.12 sobre Debian Bookworm reducido; independiente de Python Windows. |
| WORKDIR | Directorio de trabajo dentro del contenedor. |
| COPY | Copia el requirements del contexto de construcción a la imagen. |
| RUN | Instala dependencias durante el build; `--no-cache-dir` evita guardar caché de pip; `-r` lee el archivo. |
| ENTRYPOINT | Ejecutable principal del contenedor; los argumentos de Compose se pasan a dbt. |

Dockerfile = receta; imagen = software empaquetado; contenedor = instancia ejecutable. No copiamos modelos porque utilizaremos un bind mount para editarlos sin reconstruir la imagen.

`name` identifica el proyecto; `version` es su versión propia, no la versión de dbt. `config-version: 2` identifica el formato YAML, no dbt v2. `profile` debe coincidir con la clave del futuro `profiles.yml`. `model-paths` es relativo al proyecto; `models` configura la carpeta staging y `+materialized: view` indica que sus modelos serán vistas.