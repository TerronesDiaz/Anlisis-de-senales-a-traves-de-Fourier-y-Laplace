# Análisis de Señales a través de Fourier y Laplace

Proyecto educativo que profundiza en los fundamentos matemáticos y computacionales de tres herramientas clave para el análisis de señales: **Series de Fourier**, **Transformada de Fourier** y **Transformada de Laplace**; y comprende su aplicación en la resolución de problemas reales.

## 📋 Descripción

Este proyecto implementa una aplicación de escritorio con interfaz gráfica que permite visualizar y analizar diferentes tipos de señales utilizando:

- **Series de Fourier**: Aproximación de señales periódicas mediante suma de sinusoides
- **Transformada de Fourier**: Análisis espectral de señales en el dominio de frecuencias
- **Transformada de Laplace**: Análisis de sistemas dinámicos y respuestas temporales

## 🚀 Características

- Interfaz gráfica intuitiva desarrollada con Tkinter
- Visualización interactiva de análisis de señales
- Múltiples ejemplos prácticos:
  - Onda cuadrada mediante Series de Fourier
  - Pulso rectangular y su espectro de frecuencias
  - Análisis espectral de señales compuestas
  - Funciones por partes con Transformada de Laplace
  - Respuesta de sistemas de segundo orden

## 📦 Requisitos

- Python 3.7 o superior
- Las dependencias se encuentran en `requirements.txt`

## 🔧 Instalación

1. Clona el repositorio:
```bash
git clone https://github.com/TerronesDiaz/Anlisis-de-senales-a-traves-de-Fourier-y-Laplace.git
cd Anlisis-de-senales-a-traves-de-Fourier-y-Laplace
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## 💻 Uso

Ejecuta la aplicación principal:

```bash
python main.py
```

O directamente:

```bash
python gui.py
```

## 📁 Estructura del Proyecto

```
.
├── main.py                 # Punto de entrada de la aplicación
├── gui.py                  # Interfaz gráfica de usuario
├── signal_analyzer.py      # Módulo de análisis de señales
├── visualizer.py          # Módulo de visualización
├── requirements.txt        # Dependencias del proyecto
└── README.md              # Este archivo
```

## 🎓 Aplicaciones

- **Comunicaciones**: Análisis de señales moduladas
- **Procesamiento de audio**: Identificación de frecuencias
- **Control de sistemas**: Análisis de estabilidad y respuesta temporal
- **Vibraciones**: Análisis de componentes armónicos
- **Telecomunicaciones**: Análisis espectral de señales

## 👤 Autor

**Terrones Díaz Francisco Javier**
- Universidad de Colima - Facultad de Telemática

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.
