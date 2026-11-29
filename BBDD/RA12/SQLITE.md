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
 





## CONFIGURACIÓN BASE DE DATOS (PRINCESAS)

<img width="359" height="70" alt="image" src="https://github.com/user-attachments/assets/6a793f4a-21b6-4c27-999d-e1651005988e" />

## CONFIGURACIÓN BASE DE DATOS (GTA)

<img width="375" height="92" alt="image" src="https://github.com/user-attachments/assets/552417f5-66cb-4e93-8a12-85713c527d83" />

## BASES CREADAS

<img width="341" height="64" alt="image" src="https://github.com/user-attachments/assets/e29f5ddc-57be-4dbe-af7d-6dba1efff05c" />


