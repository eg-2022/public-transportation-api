# API Pública para Sistema de Transporte Público

## Índice

- [API Pública para Sistema de Transporte Público](#api-pública-para-sistema-de-transporte-público)
  - [Índice](#índice)
  - [¿Qué uso tiene esta API?](#qué-uso-tiene-esta-api)
  - [Endpoints](#endpoints)
  - [¿Cómo puedo probar la API?](#cómo-puedo-probar-la-api)
  - [Requisitos previos](#requisitos-previos)
    - [Windows + WSL](#windows--wsl)
    - [GNU/Linux](#gnulinux)
  - [Instalación y ejecución del proyecto](#instalación-y-ejecución-del-proyecto)
  - [Tests](#tests)
    - [Pasos para usar Swagger UI](#pasos-para-usar-swagger-ui)
    - [Posibles respuestas](#posibles-respuestas)
  - [Hoja de ruta](#hoja-de-ruta)
    - [Prioridad alta](#prioridad-alta)
    - [Prioridad media](#prioridad-media)
    - [Prioridad baja](#prioridad-baja)
  - [Notas importantes](#notas-importantes)
  - [Contribuciones](#contribuciones)
  - [Hecho con](#hecho-con)

## ¿Qué uso tiene esta API?

Por el momento, la RESTful API permita ser consumida los endpoints que serán mencionados en el siguiente punto, el objetivo de esta API es el poder proveer a cualquier página que requiera los horarios de alguna ruta en específico o todas las rutas disponibles, además del poder conocer las estaciones en las que hace paradas cada ruta.

## Endpoints

A continuación, una lista de los endpoints disponibles para ser consumidos:

- `GET /routes`: Devuelve todas las rutas del sistema, con sus respectivos horarios y estaciones.
- `GET /route/{route_id}`: Devuelve una ruta específica si se le asigna el identificador correspondiente, de otra manera si no se asigna, no se devuelve una respuesta válida 
  
  **Ejemplo:** Si se quiere consultar la ruta 29-A, se hacer de la siguiente manera: `/route/29-A`

## ¿Cómo puedo probar la API?

Para probar la API localmente, se tienen que seguir estos pasos en este orden:

1. Requisitos previos
2. Instalación y ejecución del proyecto
3. Testing (por el momento, con Swagger UI)

## Requisitos previos

### Windows + WSL

> [!IMPORTANT]
> Se recomienda que utilices Windows 10 en adelante para poder utilizar los beneficios de WSL, además de utilizar la versión 2 de WSL, que permitirá tener un pequeño sistema GNU/Linux corriendo junto a Windows.

1. Para instalar WSL 2 en nuestro sistema, abriremos una terminal PowerShell con permisos de adminstrador presionando `Windows + X`.
2. Ejecutamos el siguiente comando:
   
   ```pwsh
    wsl --install
   ```

> [!NOTE]
> Por defecto, WSL instalará Ubuntu si se ejecuta sin ningún parámetro extra. Para poder ver que otras distros hay disponibles para WSL, puedes ejecutar: `wsl --list --online` en una terminal PowerShell.
> 
> Para instalar una distro distinta a Ubuntu, por ejemplo Debian, ejecutar el siguiente comando: `wsl --install Debian`.
3. Comprobar la instalación del subsistema con el siguiente comando:

    ```pwsh
    wsl --list --verbose
    ```
    Si se instaló correctamente, debe aparecer un elemento en referencia a la distribución que se haya escogido(en caso de no solo haber ejecutado `wsl --install` sin un parámetro extra).
4. Luego agregamos por defecto la distribución que nos salga al ejecutar `wsl --list --verbose`. A continuación un ejemplo de como cambiar el subsistema GNU/Linux por defecto a Debian:

   ```pwsh
   wsl --set-default Debian
   ```
> [!TIP]
> Más información relacionada a WSL se encuentra disponible en la plataforma de [Microsoft Learn](https://learn.microsoft.com/es-es/windows/wsl/install).
5. Ahora dependiendo de la distribución GNU/Linux que hayamos instalado, ejecutaremos uno de los siguientes comandos para actualizar repositorios y paquetes:
   
    ```bash
    # Debian, Ubuntu y sistemas basados en Debian o Ubuntu
    sudo apt update && sudo apt upgrade 
    
    # Fedora
    sudo dnf upgrade --refresh

    # OpenSUSE Leap
    sudo zypper ref && sudo zypper up
    ```
6. Ahora vamos a instalar el gestor de paquetes Python: `uv`, para poder instalar la versión recomendada de Python de este proyecto, el cuál se encuentra en el archivo [`.python-version`](/.python-version), además de instalar las respectivas dependencias del proyecto. Para ello, se debe ejecutar el siguiente comando:
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
> [!TIP]
> Más información relacionada a uv se encuentra disponible en su respectiva [documentación](https://docs.astral.sh/uv/#installation).
7. Comprobar que `uv` se haya instalado correctamente con el siguiente comando:

    ```bash
    # Si devuelve un número de versión, significa que uv se ha instalado correctamente 
    uv --version
    ```

### GNU/Linux

> [!IMPORTANT]
> Como buena práctica, siempre que se vaya a instalar una distribución GNU/Linux en tu ordenador personal o un servidor, es necesario el verificar la integridad y autenticidad de un archivo.
>
> Como referencia para realizar las verificaciones con PGP y sha256sum, se tiene a la [wiki de Debian](https://wiki.debian.org/VerifyISOImage) en el que la mayoría de distribuciones siguen pasos similares, pero no siempre todas las distribuciones son iguales, así que es importante tener esta consideración. Cada distribución GNU/Linux sigue sus propias reglas de verificación de integridad y autenticidad.

1. Primero, se debe realizar una verificación de integridad de la imagen ISO o el archivo donde se encuentre el checksum firmado por PGP de nuestra distribución GNU/Linux.
> [!NOTE]
> - Para verificar la autenticidad con la firma PGP pública del equipo de desarrollo de la distribución de nuestra elección podremos utilizar lo siguiente: **`gpg`** si nos encontramos en una distribución GNU/Linux, o utilizar **`gpg4win`** si estamos en Windows.
>  
> - En caso de descargar la ISO desde WSL por medio de `cURL`, pues se utilizaría `gpg`(sin instalar `gpg4win` en Windows), como lo haríamos en una distribución GNU/Linux previamente instalada.
> - Si la firma PGP es la correcta y el archivo de checksums no ha sido alterado por terceros, entonces nos tiene que devolver algo similar a la siguiente salida, pero que coincidan con las llaves públicas que hayamos importado previamente:
>
> ```bash
> gpg: Signature made Fri Jun  4 12:02:38 1999 CDT using DSA key ID BB7576AC
> gpg: Good signature from "Alice (Judge) <alice@cyb.org>"
> ```

> [!TIP]
> - Más información al respecto de las claves PGP y el uso de la herramienta `gpg` en el [manual oficial de GnuPG](https://www.gnupg.org/gph/en/manual/x135.html).
2. Luego verificaremos la integridad del documento de checksums(el cual debe estar firmada con la clave PGP previamente mencionada) con herramientas como `sha256sum` (o similares) en Linux, o `CertUtil` en Windows.
    - En `GNU/Linux`, los comandos y formatos de hash más comúnes son los siguientes:
    
        ```bash
        # MD5
        md5sum -c checksum.md5 --ignore-missing

        # SHA256
        sha256sum -c checksum.sha256 --ignore-missing

        #SHA512
        sha512sum -c checksum.sha512 --ignore-missing
        ```
        **NOTA:** Mantener en consideración que si bien los formatos más comúnes para generar los hashes de integridad son MD5, SHA256 y SHA512, pero en caso de encontrar un formato no mencionado en este repositorio, intentar comprobar si el sistema contiene la herramienta para comprobar el archivo de checksum, de no ser así, instalar la herramienta correspondiente desde el gestor de paquetes del sistema GNU/Linux.
    - En `Windows`, los comandos serían de la siguiente manera:
        
        ```pwsh
        # MD5
        CertUtil -hashfile "checksum.md5" MD5

        # SHA256
        CertUtil -hashfile "checksum.sha256" SHA256

        # SHA512
        CertUtil -hashfile "checksum.sha512" SHA512
        ```
        **NOTA:** Aquí no es necesario comprobar si existe la herramienta para poder generar el hash de un archivo y comprobar su autenticidad, sólo se requiere cambiar el último parámetro por el formato en el que se encuentre el checksum, aún así, tener en consideración que si `CertUtil` no soporta el formato del checksum, entonces se debe de instalar una herramienta externa (es muy improbable que suceda, pero no hay posibilidad cero).

        **NOTA 2:** `CertUtil` no comprueba si es válido o no el hash de un archivo, sólo lo genera, para comprobarlo se puede hacer el uso de scripts o de un `diff checker` online. Eso estará a consideración de cada persona.
3. Al comprobar que la autenticidad e integridad de una ISO es válida, podremos bootear nuestra imagen dentro de una memoria USB o un CD/DVD para nuestro equipo. La herramienta está a disposición de cada persona.
    
    Entre las aplicaciones para bootear equipos, el equipo recomienda utilizar cualquiera de las siguientes:
    - `dd` para Linux
    - `Balena Etcher` para múltiples plataformas
    - `Rufus` exclusivo de Windows.
> [!CAUTION]
> Si se utiliza el comando `dd` incorrectamente, se puede borrar accidentalmente la partición donde está el sistema operativo instalado y dañar todo su contenido, el utilizar este comando está bajo la responsabilidad de cada usuario. Se recomienda el uso de `dd` si se sabe que se está haciendo, de lo contrario, optar por `Balena Etcher`.
4. Una vez inicializado e instalado el sistema GNU/Linux en el equipo correspondiente, verificamos que la versión de nuestro sistema sea correcta con los siguientes comandos:
    ```bash
    # Devuelve el nombre del kernel, hostname en la red, versión de kernel, fecha de compilación del kernel, arquitectura del CPU y nombre del sistema operativo
    uname -a

    # Devuelve el nombre del sistema operativo, codename y/o pretty name y versión del sistema operativo.
    cat /etc/os-release

    # En caso de usar Debian, Ubuntu, derivados de estos dos sistemas o sistemas que lo tengan disponible, se puede ejecutar este comando alternativo:
    lsb_release -a
    ```
5. Ahora dependiendo de la distribución GNU/Linux que hayamos instalado, ejecutaremos uno de los siguientes comandos para actualizar repositorios y paquetes:
   
    ```bash
    # Debian, Ubuntu y sistemas basados en Debian o Ubuntu
    sudo apt update && sudo apt upgrade 
    
    # Fedora
    sudo dnf upgrade --refresh

    # OpenSUSE Leap
    sudo zypper ref && sudo zypper up
    ```
6. Ahora vamos a instalar el gestor de paquetes Python: `uv`, para poder instalar la versión recomendada de Python de este proyecto, el cuál se encuentra en el archivo [`.python-version`](/.python-version), además de instalar las respectivas dependencias del proyecto. Para ello, se debe ejecutar el siguiente comando:
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
> [!TIP]
> Más información relacionada a uv se encuentra disponible en su respectiva [documentación](https://docs.astral.sh/uv/#installation).
7. Comprobar que `uv` se haya instalado correctamente con el siguiente comando:

    ```bash
    # Si devuelve un número de versión, significa que uv se ha instalado correctamente 
    uv --version
    ```

## Instalación y ejecución del proyecto

A partir de este punto, la instalación es igual tanto para WSL como para una distribución GNU/Linux nativa, así que los siguientes pasos aplica para ambos flujos de trabajo.

1. Primero, procederemos a clonar el repositorio del proyecto y acceder a su respectiva carpeta, con el siguiente comando:
 
    ```bash
    git clone https://github.com/eg-2022/public-transportation-api.git && cd public-transportation-api/
    ```
2. Una vez dentro del proyecto, instalamos la versión de Python del proyecto con el siguiente comando:
    ```bash
    uv python install
    ```
3. Procedemos a instalar el entorno virtual usando `uv`:
    ```bash
    uv venv
    ```
4. Después de haber instalado el entorno virtual, procedemos a instalar las dependencias del proyecto con el siguiente comando:
    ```bash
    uv sync
    ```
5. Ahora podremos ejecutar el proyecto con uno de los siguientes comandos:
   ```bash
    # Sin acceder al entorno virtual
    uv run fastapi dev

    # Accediendo al entorno virtual
    source .venv/bin/activate && fastapi dev
   ```

## Tests

De momento, sólo se tiene contemplado el comprobar respuestas HTTP del tipo `GET` usando la herramienta **Swagger UI**, por el momento no hay tests unitarios o de integración disponibles, pero se tiene contemplado incluirlos. Se pueden realizar las pruebas con **Swagger UI,** pero sólo de manera manual desde el endpoint `/docs`.

Para comprobar el funcionamiento de la API, se tiene que acceder al endpoint [`/docs`](https://localhost:8000/docs) ubicado en el puerto 8000.

### Pasos para usar Swagger UI

1. Dar click en uno de los endpoints disponibles, en este ejemplo, daremos click al endpoint `/route/{route_id}`.
2. Damos click en `Try it out`.
3. Luego nos dirigmos al campo vacío `rout_id` y agregamos un valor, si es un valor válido deberá devolvernos un código HTTP `200 OK`; de lo contrario, se tiene que devolver un código HTTP `404 NOT FOUND`.

Aquí se demuestra un ejemplo gráfico de como comprobar uno de los endpoints de la API, todos los endpoints están documentados para explicar que tienen que devolver:

![Testing endpoints with Swagger UI](/img/testing_swagger_ui.gif)

### Posibles respuestas

- `200 OK`: Significa que el endpoint ha logrado devolver un recurso exitosamente, en este caso, la API sólo devuelve un JSON. 
- `400 BAD REQUEST`: Significa que no se ha asignado algún parámetro de ruta a alguno de los endpoints que lo requiera, como por ejemplo el endpoint `/route/{route_id}`.
- `404 NOT FOUND`: Significa que no existe el recurso consultado y por ende, se devuelve la repuesta que el recurso consultado no ha sido encontrado.

## Hoja de ruta

Estos son los objetivos de nuestra hoja de ruta que se buscan cumplir, y como equipo, nos reservamos el derecho tanto de agregar como remover objetivos a alcanzar. Por el momento, estos son los objetivos según prioridad.

> [!NOTE]
> Las prioridades indican el orden en que se abordarán las tareas, no su nivel de importancia o criticidad dentro del proyecto. Una tarea en prioridad baja puede ser igual de importante, pero se realizará en una etapa posterior.

### Prioridad alta

- [x] Crear archivo `README.md`
- [ ] Definir un archivo `Dockerfile` para replicablidad
- [ ] Conectar a una base de datos
- [ ] Definir tests unitarios para el proyecto

### Prioridad media

- [ ] Recopilar problemas comúnes al ejecutar el proyecto, y agregarlos al `README.md`
- [ ] Crear un repositorio de frontend de prueba
- [ ] Crear un archivo `docker-compose.yaml` para automatizar despliegue de API y repositorios terceros

### Prioridad baja
- [ ] Sistema de permisos donde permitan específicos usuarios el subir contenido
- [ ] Sistema de integración y despliegue continua (GitHub actions, pipelines de Jenkins, etc.)

## Notas importantes

**Abril 15, 2026:** Se está considerando agregar lo más pronto posible un Dockerfile para automatizar el despliegue de la API de una manera bastante fácil, además de un apartado de **problemas comúnes** para facilitar el troubleshooting del proyecton con el testing, ejecución y/o despliegue.


## Contribuciones

> [!IMPORTANT]
> En caso de cualquier consulta, duda o problema, no dudar de realizar un pull request al proyecto; el colaborador que esté disponible en ese momento responderá a la pull request. _***Como sugerencia,*** se puede enviar el pull request con el formato de un ticket._

## Hecho con

- [FastAPI](https://fastapi.tiangolo.com/)
- [uv](https://docs.astral.sh/uv)
- [Swagger UI](https://swagger.io/tools/swagger-ui/)