# Generador de Diagramas para YouTube Studio
# Ejecutar con: python generar_diagramas.py
# Requiere: pip install pillow

from PIL import Image, ImageDraw, ImageFont
import os

# Colores YouTube Studio
COLORES = {
    'rojo': (255, 0, 0),
    'rojo_oscuro': (200, 0, 0),
    'blanco': (255, 255, 255),
    'negro': (15, 15, 15),
    'gris_oscuro': (30, 30, 30),
    'gris': (60, 60, 60),
    'gris_claro': (100, 100, 100),
    'azul': (61, 144, 255),
    'verde': (45, 212, 191),
    'amarillo': (251, 191, 36),
    'naranja': (249, 115, 22),
}

DIMENSIONES = (800, 600)

def crear_fondo():
    img = Image.new('RGB', DIMENSIONES, COLORES['negro'])
    return img

def dibujar_panel(draw, titulo, elementos, descripciones):
    # Título
    draw.rectangle([(50, 30), (750, 90)], fill=COLORES['rojo'])
    draw.text((400, 55), titulo, fill=COLORES['blanco'], anchor='mm')
    
    y = 130
    for i, (elem, desc) in enumerate(zip(elementos, descripciones)):
        # Icono/marco
        box = [(70, y), (130, y+60)]
        draw.rectangle(box, fill=COLORES['gris_oscuro'], outline=COLORES['gris'], width=2)
        
        # Texto
        draw.text((150, y+20), elem, fill=COLORES['blanco'])
        draw.text((150, y+45), desc, fill=COLORES['gris_claro'])
        
        # Flecha
        if i < len(elementos) - 1:
            draw.line([(100, y+70), (100, y+90)], fill=COLORES['gris'])
        
        y += 90

def diagrama_acceso_youtube_studio():
    img = crear_fondo()
    draw = ImageDraw.Draw(img)
    
    # Título
    draw.rectangle([(50, 20), (750, 80)], fill=COLORES['rojo'])
    draw.text((400, 50), "Como Acceder a YouTube Studio", fill=COLORES['blanco'], anchor='mm')
    
    # Opciones
    opts = [
        ("1. youtube.com", "Desde el navegador web"),
        ("2. studio.youtube.com", "URL directa (mas rapida)"),
        ("3. App Movil", "En tu telefono/tablet"),
        ("4. Desde Video", "Estadisticas de un video"),
    ]
    
    y = 120
    for opt, desc in opts:
        draw.rectangle([(100, y), (700, y+70)], fill=COLORES['gris_oscuro'], outline=COLORES['gris'])
        draw.text((120, y+25), opt, fill=COLORES['azul'])
        draw.text((120, y+50), desc, fill=COLORES['gris_claro'])
        y += 90
    
    return img

def diagrama_subir_video():
    img = crear_fondo()
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([(50, 20), (750, 80)], fill=COLORES['rojo'])
    draw.text((400, 50), "Proceso para Subir un Video", fill=COLORES['blanco'], anchor='mm')
    
    pasos = [
        "1. Entra a Studio",
        "2. Haz clic en Subir",
        "3. Selecciona archivo",
        "4. Completa datos",
        "5. Configura opciones",
        "6. Publica",
    ]
    
    for i, paso in enumerate(pasos):
        x = 80 + (i * 120)
        # Circulo numero
        draw.ellipse([(x, 120), (x+50, 170)], fill=COLORES['verde'])
        draw.text((x+25, 145), str(i+1), fill=COLORES['negro'], anchor='mm')
        # Texto
        draw.text((x+25, 200), paso, fill=COLORES['blanco'], anchor='mm')
        
        # Flecha (excepto ultimo)
        if i < len(pasos)-1:
            draw.line([(x+65, 145), (x+90, 145)], fill=COLORES['gris'])
    
    return img

def diagrama_panel_control():
    img = crear_fondo()
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([(50, 20), (750, 80)], fill=COLORES['rojo'])
    draw.text((400, 50), "Panel de Control - Metricas", fill=COLORES['blanco'], anchor='mm')
    
    metricas = [
        ("Suscriptores", "Gente que te sigue"),
        ("Vistas", "Veces visto tu contenido"),
        ("Horas de visualizacion", "Tiempo total visto"),
        ("Ingresos", "Dinero estimado"),
    ]
    
    for i, (metrica, desc) in enumerate(metricas):
        x = 60 + (i * 190)
        draw.rectangle([(x, 120), (x+170, 230)], fill=COLORES['gris_oscuro'], outline=COLORES['azul'], width=2)
        draw.text((x+85, 150), metrica, fill=COLORES['azul'], anchor='mm')
        draw.text((x+85, 190), "0", fill=COLORES['blanco'], anchor='mm')
        draw.text((x+85, 215), desc, fill=COLORES['gris_claro'], anchor='mm')
    
    return img

def diagrama_secciones_menu():
    img = crear_fondo()
    draw = ImageDraw.Draw(img)
    
    draw.rectangle([(50, 20), (750, 60)], fill=COLORES['rojo'])
    draw.text((400, 40), "Secciones del Menu", fill=COLORES['blanco'], anchor='mm')
    
    secciones = [
        (100, "1. Panel", "Resumen general"),
        (160, "2. Contenido", "Todos tus videos"),
        (220, "3. Comentarios", "Gestionar comentarios"),
        (280, "4. Estadisticas", "Analiticas profundas"),
        (340, "5. Monetizacion", "Configurar ingresos"),
    ]
    
    for y, titulo, desc in secciones:
        draw.rectangle([(80, y), (720, y+45)], fill=COLORES['gris_oscuro'])
        draw.text((100, y+22), titulo, fill=COLORES['blanco'])
        draw.text((300, y+22), desc, fill=COLORES['gris_claro'])
    
    return img

def generar_todos():
    # Crear directorio si no existe
    os.makedirs('img', exist_ok=True)
    
    print("Generando diagramas...")
    
    # Diagramas principales
    diagrama_acceso_youtube_studio().save('img/diagrama_acceso.png')
    print("  - diagrama_acceso.png")
    
    diagrama_subir_video().save('img/diagrama_subir.png')
    print("  - diagrama_subir.png")
    
    diagrama_panel_control().save('img/diagrama_panel.png')
    print("  - diagrama_panel.png")
    
    diagrama_secciones_menu().save('img/diagrama_menu.png')
    print("  - diagrama_menu.png")
    
    print("Listo! Imagenes guardadas en /img")

if __name__ == '__main__':
    generar_todos()