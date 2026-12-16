# Adivina el equipo

Juego de preguntas para 2 a 4 jugadores: adivina el club de fútbol a partir de su escudo más antiguo.

## Cómo se juega

- Modos 1 vs 1, 1 vs 1 vs 1 y 1 vs 1 vs 1 vs 1.
- Cada escudo empieza con un jugador distinto. Con el escudo más antiguo vale **3 puntos**.
- Si falla, aparece una pista (el escudo de la época siguiente, con nombres e iniciales tapados) y **rebota** al siguiente jugador por **2 puntos**, y luego por **1 punto**.
- Si nadie acierta, se revela el escudo actual.
- La respuesta se escribe; se aceptan errores de acentos y apodos (Barça, Spurs, Atleti, BVB…). El botón «Dar por buena» corrige una respuesta válida que el juego no reconoció.

Clubes (21): Chelsea, Manchester City, Manchester United, Arsenal, Liverpool, Tottenham, Real Madrid, Barcelona, Atlético de Madrid, Bayern, Leverkusen, Dortmund, Juventus, Milan, Inter, PSG, Flamengo, Boca Juniors, River Plate, Al Nassr y Galatasaray.

## Archivos

- `index.html`: el juego completo (HTML, CSS y JavaScript sin dependencias).
- `img/`: escudos recortados. `club-0` es el más antiguo, `club-1` y `club-2` son las pistas tapadas y `club-3` es el actual.
- `herramientas/recortar.py`: script con Pillow que recorta los escudos de las imágenes de evolución y tapa el texto. Las imágenes originales no están en el repositorio; ponlas en `originales/` y ejecuta `python3 herramientas/recortar.py originales`.

## Jugar en tu computadora

```bash
python3 -m http.server 8000
```

Luego abre http://localhost:8000 en el navegador.
