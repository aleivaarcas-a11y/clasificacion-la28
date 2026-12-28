# Cómo se actualiza el panel de España

La página recalcula sola plazos, «en juego» y «por comprobar» según la fecha. Lo que hay que añadir a mano son los resultados, y todos van en `espana.json`. No se toca `index.html`.

1. `python3 comprobar.py` lista los procesos terminados sin resultado y los de los próximos 60 días.
2. Buscar cada resultado en la federación internacional, la española, el COI o el COE. Si solo lo da la prensa, hacen falta dos medios distintos. Sin fuente clara, se deja pendiente.
3. Escribir en `espana.json`:
   - `resultados`: clave `CÓDIGO|Nombre exacto del proceso`, con `r` (`si`, `no` o `cancelado`), `t` (primero el puesto o resultado de España y después a quién fue la plaza) `f` (enlace https) y, si hace falta, `f2` (segunda fuente).
   - `plazas`: solo si España ha ganado plaza. Campos `d`, `prueba`, `cantidad`, `unidad`, `deportistas`, `hombres`, `mujeres` (y `mixtas` si las hay, contadas en deportistas: entre todas suman `deportistas`), `fecha`, `proceso`, `como`, `fuente` y `nombres` (lista). De aquí sale la pestaña «Listado». Si la plaza es nominal, `nombres` es obligatorio: el deportista a quien va. Si es del país, son quienes la ganaron. El tipo (del país o nominal) lo pone la página según el reglamento; para corregirlo en un caso concreto, `tipo` con `P` o `D`. `cubre` (la unidad del proceso, p. ej. `conjuntos`) únicamente cuando esa plaza agota lo que España puede conseguir en toda esa unidad de la disciplina, mujeres y hombres incluidos.
   - `avances`: las buenas noticias de «En buen camino». Buenos puestos en rankings olímpicos, medallas en pruebas olímpicas y pases a fases previas, con `d`, `fecha` (la del hecho), `t` y `f`. Se añaden al principio y no se borran las antiguas: la página enseña la más reciente de cada disciplina y los informes usan todas las del periodo. En el informe salen en «Resultados y opciones de España», junto a las opciones que quedan y la próxima, que calcula la página. Admite `f2` como segunda fuente. Si un dato ha dejado de ser verdad (un español que ha perdido el puesto), se añade uno nuevo con la situación actual.
   - `sin_opcion`: procesos en los que España no puede conseguir plaza porque no participa o no se clasificó, con clave `CÓDIGO|Nombre exacto del proceso` y el motivo en una frase. No cuentan como opciones. Si una modalidad se queda sin plaza y sin opciones, la página la pone sola en rojo como «Sin opciones». Solo con fuente clara; si España recupera la opción, se quita la línea.
   - `cambios`: fechas o sedes nuevas de un proceso, con `inicio`, `fin`, `aprox`, `sede` y `nota`.
   - `actualizado`: la fecha de la revisión, también si no hay novedades.
4. Repetir `python3 comprobar.py`. Si da errores, no se sube nada.

Textos en castellano, frases cortas, sin guiones largos.
