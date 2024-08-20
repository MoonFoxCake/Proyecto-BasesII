# Proyecto-BasesII

## Set-up Docker

Clone el repositorio en una carpeta que le resulte cómoda. Primero, se necesitará construir la imagen de la aplicación que recibe los requests. Para esto, entre a la carpeta desde una terminal y ejecute:

```
docker build . -t (nombre)
```
Donde `(nombre)` es el nombre que Docker le colocará a la imagen. Por defecto, se recomienda colocarle `webapp`.
En el caso que le quiera colocar otro nombre, recuérdelo y reemplazelo en el archivo `docker-compose.yml` en el apartado de services -> webapp -> image.

Una vez acabe de instalar, se puede levantar el compose para correr el programa, los volúmenes serán creados automáticamente, ejecute:

```
docker compose up
```
Se abrirán tres programas: 
* La base de datos PostgreSQL en el puerto 5432
* El administrador ![pgadmin4](http://localhost:5050) en el puerto 5050
* El API en el puerto 8000

La documentación de los Endpoints del API se detallan a continuación para que realize pruebas.

## Endpoints

### /
![Static Badge](https://img.shields.io/badge/Method-GET-blue)

Endpoint para confirmar la conexión con el sistema.

&emsp;**Returns:**
    Mensaje de confirmación: "Connection acknowledge"
    
---
### /token
![Static Badge](https://img.shields.io/badge/Method-POST-yellow)

Endpoint para generar el token JWT para un usuario por un máximo de 30 minutos.

&emsp;**Request:**
En el form-data
    
| Key | Value |
| --- | ----- |
| username | #Username# |
| password | #Password# |

&emsp;**Returns:**
```json
    {
        "access_token": "Token JWT",
        "token_type": "bearer"
    }
```
`HTTP 404: User given was not found` -> El usuario no existe en la base de datos.

`HTTP 401: Invalid credentials` -> Contraseña incorrecta.

`HTTP 500: An internal error occurred` -> Error interno en el sistema.

---
### /registerUser
![Static Badge](https://img.shields.io/badge/Method-POST-yellow)

Endpoint para registrar un nuevo usuario en la base de datos. No se ocupa de un nivel de autorización.

&emsp;**Request:**
```json
    {
        "name": "Nombre del usuario",
        "mail": "Correo del usuario",
        "password": "Contraseña del usuario",
        "role": "1 = usuario normal, 2 = administrador"
    }
```

&emsp;**Returns:**

`HTTP 200: User created successfully` -> El usuario se creo correctamente.

`HTTP 500: An internal error occurred` -> Error interno en el sistema.

`HTTP 409: This element already exists on the database.` -> El usuario ya existe en la base de datos.

---
### /removeUser
![Static Badge](https://img.shields.io/badge/Method-POST-yellow)

Endpoint para eliminar un usuario de la base de datos. Requiere que el rol del token JWT sea 2 (administrador).

&emsp;**Request:**

**Headers:**
    "Authorization: (JWT TOKEN)"

**Body:**
```json
{
    "mail": "Correo del usuario a eliminar"
}
```

&emsp;**Returns:**

`HTTP 403: Not enough permission` -> El usuario no tiene los permisos necesarios.

`HTTP 401: Token is expired` -> El token tiene más de 30 minutos de antiguedad.

`HTTP 400: Invalid token` -> El token no cumple con las normas JWT.

`HTTP 200: User deleted successfully` -> El usuario se elimino correctamente.

`HTTP 500: An internal error occurred` -> Error interno en el sistema.

---
### /editUser
![Static Badge](https://img.shields.io/badge/Method-POST-yellow)

Endpoint para editar un usuario de la base de datos.
Requiere que el rol del token JWT sea 2 (administrador).

&emsp;**Request:**
    Headers:
        "Authorization: (JWT TOKEN)"

**Body:**
```json
{
    "name": "Nombre del usuario",
    "mail": "Correo del usuario",
    "password": "Contraseña del usuario",
    "role": "1 = usuario normal, 2 = administrador"
}
```

&emsp;**Returns:**

`HTTP 403: Not enough permission` -> El usuario no tiene los permisos necesarios.

`HTTP 401: Token is expired` -> El token tiene más de 30 minutos de antiguedad.

`HTTP 400: Invalid token` -> El token no cumple con las normas JWT.

`HTTP 200: Information edited successfully` -> El usuario se edito correctamente.

`HTTP 500: An internal error occurred` -> Error interno en el sistema.

---
### /createPost
![Static Badge](https://img.shields.io/badge/Method-POST-yellow)

Endpoint para crear un post en la base de datos.
No requiere autorizacion.

&emsp;**Request:**
```json
{
    "AuthorID": "ID del Usuario",
    "Texto": "Texto del post",
    "MediaType": "...",
    "MediaURL": "URL del multimedia",
    "Caption": "Caption del post",
}
```

&emsp;**Returns:**

`HTTP 200: Post created successfully` -> El usuario se edito correctamente.

`HTTP 500: An internal error occurred` -> Error interno en el sistema.
