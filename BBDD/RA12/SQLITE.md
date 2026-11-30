## 1. CONFIGURACION DE LA BASEDE DATOS (FRUTITAS)

<img width="407" height="21" alt="image" src="https://github.com/user-attachments/assets/bf832e74-d3a9-4b3d-9e6f-ef1b9fc703ae" />

- 1.1 CREACION DE TABLAS Y ESTRUCTURAS

- Mandarinas:

<img width="952" height="60" alt="image" src="https://github.com/user-attachments/assets/3169d408-60c6-492c-b78c-71c5c924b69c" />

- Melocotones:

<img width="954" height="63" alt="image" src="https://github.com/user-attachments/assets/4294c733-b6c7-4ebc-87f1-9f5fa750b433" />

-Caquis: 

<img width="949" height="92" alt="image" src="https://github.com/user-attachments/assets/c8120eb6-d60f-481e-8deb-377fbb09e24a" />

- Resultado:

<img width="319" height="93" alt="image" src="https://github.com/user-attachments/assets/958ade32-565b-48da-9e16-f44071a26644" />


- 1.2 TAMAÑO Y MÁS

SQLite guarda todo en un único archivo, dividido en páginas de tamaño fijo.

<img width="211" height="33" alt="image" src="https://github.com/user-attachments/assets/d993861d-2851-49b8-b356-d4055ca39687" />

<img width="279" height="85" alt="image" src="https://github.com/user-attachments/assets/3268b5f1-6e77-4770-ab0d-e90eb4818981" />

En estas capturas vemos el tamaño que tiene el archivo que son 4096 byte, el número total de páginas (5) y las páginas libres (0).

¿Cuándo aumenta?

El archivo no crece fila a fila, sino por páginas.

Mientras la página actual tenga hueco, insertar filas no cambia el tamaño.
Cuando se llena, SQLite divide la página o reserva una nueva y el archivo crece 4 KB (o lo que valga page_size).
Los índices también ocupan páginas propias, así que cada índice extra aumenta el tamaño.

¿Cómo optimizarlo?

1.Recuperar espacio con (VACUUM), este reconstruye el archivo sin huecos.
2.Activar (auto_vacuum) para que se vaya compactando solo, hay que hacerlo antes de crear tabla, o ejecutar (vacuum) después de cambairlo.

- 2. OPTIMIZACIÓN DEL RENDIMIENTO Y MANTENIMIENTO
 
<img width="577" height="132" alt="image" src="https://github.com/user-attachments/assets/807259ef-74b0-4331-9d7e-c820a75d2935" />

<img width="942" height="273" alt="image" src="https://github.com/user-attachments/assets/ad1c1ec4-c6ad-4ba0-a14c-9230641eaa71" />

<img width="838" height="739" alt="image" src="https://github.com/user-attachments/assets/cafebeb8-08a3-4866-9d66-be937ff8f063" />


- 3. COPIAS DE SEGURIDAD Y RESTAURACIÓN

- Realización de una copia de seguridad con el nombre frutitas_bonitas_bonitas.db

<img width="709" height="45" alt="image" src="https://github.com/user-attachments/assets/69a34f09-3b37-472b-b65c-ebee496ce835" />

<img width="854" height="174" alt="image" src="https://github.com/user-attachments/assets/11c4a040-4b04-49c8-ad2e-61d345dce899" />

-  Realiza la restauración desde la copia de seguridad

<img width="405" height="120" alt="image" src="https://github.com/user-attachments/assets/8fbdbc3c-1626-4e0b-b302-46ad60b86a08" />

<img width="448" height="142" alt="image" src="https://github.com/user-attachments/assets/49cae213-a6c8-4c42-95a0-dba9cc30ebc4" />

-  Automatización de backups

Script:

<img width="644" height="374" alt="image" src="https://github.com/user-attachments/assets/78a6490a-1b43-4a19-8685-1d1eeda53dc9" />

Permisos y comprobación del gaurdado.

<img width="883" height="194" alt="image" src="https://github.com/user-attachments/assets/351c40e2-63c2-4fb0-b85b-22aa5b3871e2" />

Para ejecutarlo todos los días a las 23:59:59.

<img width="487" height="232" alt="image" src="https://github.com/user-attachments/assets/568fb277-ee7e-4dce-92b3-c5dea331d64c" />

- 4. PREGUNTAS
 
 - ¿Cómo impactan los cambios en el PRAGMA en el rendimiento y la seguridad de la base de     datos?

  Los PRAGMA son comandos que cambian cómo funciona SQLite.

  Los que afectan al rendimiento:

  cache_size, temp_store = MEMORY, mmap_size y journal_mode.

  Los que afectan a la seguridad:
 
  synchronous, foreign_keys = ON, secure_delete, query_only y integrity_check

 - ¿Qué mecanismos adicionales usarías para proteger una base de datos SQLite en un           entorno de producción?

  Permisos del archivo, Cifrado, Control de acceso desde la aplicación, Evitar inyección     SQL, Copias de seguridad automáticas, Monitorización y mantenimiento

 - ¿Qué diferencia existe entre los modos de journaling como DELETE, TRUNCATE y WAL en        SQLite?

   DELETE: antes de modificar la base de datos, SQLite guarda una copia de las páginas        originales en un archivo journal.
    
   TRUNCATE: funciona igual que DELETE, pero al terminar, en vez de borrar el archivo lo      deja vacío.
    
   WAL (Write-Ahead Log): funciona al revés. Los cambios nuevos se añaden a un archivo        aparte (-wal) y el archivo principal no se toca hasta un checkpoint, que pasa los          cambios del -wal al archivo principal. Crea también un archivo -shm.



## CONFIGURACIÓN BASE DE DATOS (PRINCESAS)

<img width="359" height="70" alt="image" src="https://github.com/user-attachments/assets/6a793f4a-21b6-4c27-999d-e1651005988e" />

<img width="507" height="262" alt="image" src="https://github.com/user-attachments/assets/a1d5183f-6c5f-4280-b576-5e7b36181a0c" />


## CONFIGURACIÓN BASE DE DATOS (GTA)

<img width="375" height="92" alt="image" src="https://github.com/user-attachments/assets/552417f5-66cb-4e93-8a12-85713c527d83" />

## BASES CREADAS

<img width="341" height="64" alt="image" src="https://github.com/user-attachments/assets/e29f5ddc-57be-4dbe-af7d-6dba1efff05c" />


