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




## CONFIGURACIÓN BASE DE DATOS (PRINCESAS)
## CONFIGURACIÓN BASE DE DATOS (GTA)
