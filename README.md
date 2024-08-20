# Proyecto-BasesII

## Endpoints

### /
Endpoint para confirmar la conexión con el sistema.
**Returns:**
    Mensaje de confirmación: "Connection acknowledge"
### /token
Endpoint para generar el token JWT para un usuario por un máximo de 30 minutos.
**Request:**
    form-data
    | Key | Value |
    | --- | ----- |
    | username | #Username# |
    | password | #Password# |
**Returns:**
```json
    {
        "access_token": Token JWT,
        "token_type": "bearer"
    }
```
### /registerUser
Endpoint para registrar un nuevo usuario en la base de datos. No se ocupa de un nivel de autorización.
**Request:**
```json
    {
        "name": "Nombre del usuario",
        "mail": "Correo del usuario",
        "password": "Contraseña del usuario",
        "role": "1 = usuario normal, 2 = administrador"
    }
```
**Returns:**
`HTTP 200: User created successfully` -> El usuario se creo correctamente.
`HTTP 500: An internal error occurred` -> Error interno en el sistema.
`HTTP 409: This element already exists on the database.` -> El usuario ya existe en la base de datos.

### /removeUser
Endpoint para eliminar un usuario de la base de datos. Requiere que el rol del token JWT sea 2 (administrador).
**Request:**
    Headers:
        "Authorization: (JWT TOKEN)"
    Body:
    ```json
    {
        "mail": "Correo del usuario a eliminar"
    }
    ```
**Returns:**
`HTTP 403: Not enough permission` -> El usuario no tiene los permisos necesarios.
`HTTP 200: User deleted successfully` -> El usuario se elimino correctamente.
`HTTP 500: An internal error occurred` -> Error interno en el sistema.

### /editUser
Endpoint para editar un usuario de la base de datos.
Requiere que el rol del token JWT sea 2 (administrador).

**Request:**
    Headers:
        "Authorization: (JWT TOKEN)"
    Body:
    ```json
    {
        "name": "Nombre del usuario",
        "mail": "Correo del usuario",
        "password": "Contraseña del usuario",
        "role": "1 = usuario normal, 2 = administrador"
    }
    ```
**Returns:**
`HTTP 403: Not enough permission` -> El usuario no tiene los permisos necesarios.
`HTTP 200: Information edited successfully` -> El usuario se edito correctamente.
`HTTP 500: An internal error occurred` -> Error interno en el sistema.

### /createPost
Endpoint para crear un post en la base de datos.
No requiere autorizacion.

**Request:**
    ```json
    {
        "AuthorID": "ID del Usuario",
        "Texto": "Texto del post",
        "MediaType": "...",
        "MediaURL": "URL del multimedia",
        "Caption": "Caption del post",
    }
    ```
**Returns:**
`HTTP 200: Post created successfully` -> El usuario se edito correctamente.
`HTTP 500: An internal error occurred` -> Error interno en el sistema.