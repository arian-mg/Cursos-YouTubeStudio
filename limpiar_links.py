import os
import re

carpeta = "capitulos"

for archivo in os.listdir(carpeta):
    if archivo.endswith(".html") and archivo.startswith("capitulo"):
        ruta = os.path.join(carpeta, archivo)
        with open(ruta, 'r', encoding='utf-8') as f:
            contenido = f.read()
        
        # Quitar secciones de enlaces de referencia
        patron = r'<section class="content-section">.*?<h2>🔗 Recursos de Referencia</h2>.*?</ul>.*?</section>'
        contenido = re.sub(patron, '', contenido, flags=re.DOTALL)
        
        # También quitar cualquier enlace individual a support.google.com
        contenido = re.sub(r'<li><a href="https://support\.google\.com/youtube/answer/[^"]*"[^>]*>[^<]+</a></li>', '', contenido)
        
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contenido)
        
        print(f"Limpiado: {archivo}")

print("¡Listo! Todos los enlaces rotos eliminados.")