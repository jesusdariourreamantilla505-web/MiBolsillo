# MiBolsillo
proyecto que nos dejo el profesor el dia 3 de diciembre de 2026

# MiBolsillo

Programa en Python por consola para registrar gastos, listarlos y ver el total gastado, trabajando en pareja con Git y GitHub.

## Integrantes y qué hizo cada uno
* **Estudiante A:** [Jesus Dario Urrea Mantilla] — Repo inicial, `main.py`, `.gitignore`, `README.md`, rama `feature/registrar-gasto`, conflicto y `git revert`.
* **Estudiante B:** [Edward Camilo Diaz] — Clonó el repo, trabajó `feature/listar-total` y `fix/validar-valor`, sincronizó cambios y apoyó en la documentación.

## Enlace al repositorio
https://github.com/jesusdariourreamantilla505-web/MiBolsillo.git

## Comandos de Git utilizados
* `git config --global user.name` / `user.email`: configura autoría de los commits.
* `git init` / `git remote add origin`: crea el repo local y lo conecta a GitHub.
* `git clone`: descarga el repo remoto a la PC.
* `git checkout -b` / `git checkout`: crea y cambia de ramas.
* `git add` / `git commit -m`: guarda cambios en el historial.
* `git pull` / `git push`: baja y sube cambios con GitHub.
* `git merge`: une una rama a `main`.
* `git revert`: deshace un commit creando uno nuevo sin borrar el historial.

## Lo que hice como Estudiante B (Edward)
1. Puse mi nombre y mi correo en Git con `git config --global user.name` y `git config --global user.email`.
2. Cloné el repo de mi compañero con `git clone` y antes de trabajar hice `git pull origin main` para tener lo último.
3. Hice la rama `feature/listar-total` con `git checkout -b`. Ahí agregué:
   * Que al final de la lista salga cuántos gastos hay.
   * Que al ver el total salga cuánto se gastó en cada categoría.
   * Que salga cuál fue el gasto más caro.
4. La subí con `git push`, la uní a `main` con `git merge` y después la borré.
5. Hice la rama `fix/validar-valor`. Ahora el programa no deja poner letras, números negativos ni cero en el valor; si pasa, te lo vuelve a pedir.
6. También la uní a `main`, la subí y la borré.

## Capturas
**Clone:**

![clone](capturas/clone.png)

**Pull:**

![pull](capturas/pull.png)

**Push:**

![push](capturas/push.png)

**Merge:**

![merge](capturas/merge.png)

**Conflicto:**

![conflicto](capturas/conflicto.png)

**Revert:**

![revert](capturas/revert.png)

## Revert
Para probar `git revert` dañamos el programa a propósito: en el commit `fix: cambiar suma por resta en categorias para prueba de revert` el total por categoría restaba en vez de sumar, y además el código quedó mal acomodado.

Ese commit ya estaba subido a GitHub, así que no lo borramos. Usamos `git revert`, que crea un commit nuevo que deja todo como estaba antes. Así en el historial se ve el commit con el error y justo después el commit `Revert "..."` que lo arregla. Después subimos todo con `git push`.

## Conflicto de merge
Los dos cambiamos la misma línea: el título del menú en `main.py`. En `main` quedó `MIBOLSILLO - CONTROL DE GASTOS` y en la rama `feature/registrar-gasto` se puso `MIBOLSILLO - MIS GASTOS`. Al hacer `git merge feature/registrar-gasto` Git no supo cuál dejar y salió el conflicto.

Lo resolvimos en VS Code eligiendo **Accept Current Change**.

* **Por qué Current:** deja el título que ya estaba en `main`, "CONTROL DE GASTOS", que dice mejor para qué sirve el programa.
* **Por qué no Incoming:** se perdía el título de `main` y "MIS GASTOS" dice menos.
* **Por qué no Both:** salían los dos títulos, uno debajo del otro, y el menú se veía repetido y feo.