"""
Interfaz gráfica de usuario para análisis de señales
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from pathlib import Path
from typing import Optional

from signal_analyzer import (
    FourierSeriesAnalyzer,
    FourierTransformAnalyzer,
    LaplaceTransformAnalyzer
)
from visualizer import SignalVisualizer


class SignalAnalysisGUI:
    """Interfaz gráfica principal para análisis de señales."""
    
    def __init__(self, root: tk.Tk):
        """
        Inicializa la interfaz gráfica.
        
        Args:
            root: Ventana principal de tkinter
        """
        self.root = root
        self.root.title("Análisis de Señales - Fourier y Laplace")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Inicializar componentes
        self.analyzer_fourier_series = FourierSeriesAnalyzer()
        self.analyzer_fourier_transform = FourierTransformAnalyzer()
        self.analyzer_laplace = LaplaceTransformAnalyzer()
        self.visualizer = SignalVisualizer()
        
        # Variables de estado
        self.current_figure: Optional[plt.Figure] = None
        self.current_analysis_type: Optional[str] = None
        
        # Crear interfaz
        self._create_widgets()
    
    def _create_widgets(self):
        """Crea los widgets de la interfaz."""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Título
        title_label = ttk.Label(
            main_frame,
            text="Análisis de Señales",
            font=('Arial', 18, 'bold')
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Panel de controles (izquierda)
        control_frame = ttk.LabelFrame(main_frame, text="Opciones de Análisis", padding="10")
        control_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Botones de análisis
        ttk.Label(control_frame, text="Series de Fourier", font=('Arial', 10, 'bold')).grid(
            row=0, column=0, sticky=tk.W, pady=(0, 5)
        )
        ttk.Button(
            control_frame,
            text="Onda Cuadrada",
            command=self._analyze_fourier_series,
            width=25
        ).grid(row=1, column=0, pady=5, sticky=(tk.W, tk.E))
        
        ttk.Separator(control_frame, orient='horizontal').grid(
            row=2, column=0, sticky=(tk.W, tk.E), pady=10
        )
        
        ttk.Label(control_frame, text="Transformada de Fourier", font=('Arial', 10, 'bold')).grid(
            row=3, column=0, sticky=tk.W, pady=(0, 5)
        )
        ttk.Button(
            control_frame,
            text="Pulso Rectangular",
            command=self._analyze_fourier_pulse,
            width=25
        ).grid(row=4, column=0, pady=5, sticky=(tk.W, tk.E))
        ttk.Button(
            control_frame,
            text="Señal Compuesta",
            command=self._analyze_composite_signal,
            width=25
        ).grid(row=5, column=0, pady=5, sticky=(tk.W, tk.E))
        
        ttk.Separator(control_frame, orient='horizontal').grid(
            row=6, column=0, sticky=(tk.W, tk.E), pady=10
        )
        
        ttk.Label(control_frame, text="Transformada de Laplace", font=('Arial', 10, 'bold')).grid(
            row=7, column=0, sticky=tk.W, pady=(0, 5)
        )
        ttk.Button(
            control_frame,
            text="Función por Partes",
            command=self._analyze_piecewise_function,
            width=25
        ).grid(row=8, column=0, pady=5, sticky=(tk.W, tk.E))
        ttk.Button(
            control_frame,
            text="Sistema 2do Orden",
            command=self._analyze_system_response,
            width=25
        ).grid(row=9, column=0, pady=5, sticky=(tk.W, tk.E))
        
        ttk.Separator(control_frame, orient='horizontal').grid(
            row=10, column=0, sticky=(tk.W, tk.E), pady=10
        )
        
        # Botón para guardar
        self.save_button = ttk.Button(
            control_frame,
            text="Guardar Gráfica",
            command=self._save_figure,
            width=25,
            state='disabled'
        )
        self.save_button.grid(row=11, column=0, pady=10, sticky=(tk.W, tk.E))
        
        # Botón para cerrar figura
        self.close_button = ttk.Button(
            control_frame,
            text="Cerrar Gráfica",
            command=self._close_figure,
            width=25,
            state='disabled'
        )
        self.close_button.grid(row=12, column=0, pady=5, sticky=(tk.W, tk.E))
        
        # Panel de visualización (derecha)
        plot_frame = ttk.LabelFrame(main_frame, text="Visualización", padding="10")
        plot_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        plot_frame.columnconfigure(0, weight=1)
        plot_frame.rowconfigure(0, weight=1)
        
        # Canvas para matplotlib
        self.canvas_frame = ttk.Frame(plot_frame)
        self.canvas_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.canvas_frame.columnconfigure(0, weight=1)
        self.canvas_frame.rowconfigure(0, weight=1)  # Fila para el canvas
        self.canvas_frame.rowconfigure(1, weight=0)  # Fila para la toolbar
        
        # Mensaje inicial
        self.initial_label = ttk.Label(
            self.canvas_frame,
            text="Seleccione un análisis para comenzar",
            font=('Arial', 12)
        )
        self.initial_label.grid(row=0, column=0)
        
        # Información del análisis
        self.info_text = tk.Text(
            plot_frame,
            height=8,
            wrap=tk.WORD,
            font=('Arial', 9),
            state='disabled'
        )
        self.info_text.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def _clear_plot_area(self):
        """Limpia el área de visualización."""
        for widget in self.canvas_frame.winfo_children():
            widget.destroy()
    
    def _display_figure(self, figure: plt.Figure):
        """
        Muestra una figura de matplotlib en el canvas.
        
        Args:
            figure: Figura de matplotlib a mostrar
        """
        self._clear_plot_area()
        self.current_figure = figure
        
        # Crear frame para el canvas (usando grid)
        canvas_container = ttk.Frame(self.canvas_frame)
        canvas_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        canvas_container.columnconfigure(0, weight=1)
        canvas_container.rowconfigure(0, weight=1)
        
        # Crear canvas de matplotlib
        canvas = FigureCanvasTkAgg(figure, canvas_container)
        canvas.draw()
        canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Frame separado para la barra de herramientas (usa pack internamente)
        toolbar_frame = ttk.Frame(self.canvas_frame)
        toolbar_frame.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        # Barra de herramientas en su propio frame
        toolbar = NavigationToolbar2Tk(canvas, toolbar_frame)
        toolbar.update()
        
        # Habilitar botones
        self.save_button.config(state='normal')
        self.close_button.config(state='normal')
    
    def _update_info(self, text: str):
        """
        Actualiza el texto informativo.
        
        Args:
            text: Texto a mostrar
        """
        self.info_text.config(state='normal')
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(1.0, text)
        self.info_text.config(state='disabled')
    
    def _analyze_fourier_series(self):
        """Analiza y visualiza serie de Fourier de onda cuadrada."""
        try:
            t, original, approximations = self.analyzer_fourier_series.get_square_wave_data()
            fig = self.visualizer.plot_fourier_series(t, original, approximations)
            self._display_figure(fig)
            self.current_analysis_type = 'fourier_series'
            
            info = """SERIE DE FOURIER - ONDA CUADRADA

La gráfica muestra cómo la serie de Fourier aproxima una onda cuadrada mediante suma de sinusoides.

Observaciones:
• Con pocos términos (1-5), la aproximación es pobre y presenta oscilaciones (fenómeno de Gibbs)
• A medida que aumentan los términos (10-50), la aproximación mejora significativamente
• La serie converge a la onda cuadrada original, demostrando el teorema de convergencia de Fourier
• Este resultado valida que cualquier señal periódica puede descomponerse en sinusoides

Aplicación: Síntesis de señales periódicas, análisis armónico"""
            
            self._update_info(info)
        except Exception as e:
            messagebox.showerror("Error", f"Error al analizar serie de Fourier:\n{str(e)}")
    
    def _analyze_fourier_pulse(self):
        """Analiza y visualiza transformada de Fourier de pulso rectangular."""
        try:
            data = self.analyzer_fourier_transform.analyze_rectangular_pulse()
            fig = self.visualizer.plot_fourier_transform_pulse(data)
            self._display_figure(fig)
            self.current_analysis_type = 'fourier_pulse'
            
            info = """TRANSFORMADA DE FOURIER - PULSO RECTANGULAR

La transformada de Fourier del pulso rectangular muestra:

• En el dominio del tiempo: un pulso rectangular de duración T = 1.0 s
• En el dominio de frecuencias: un espectro con forma sinc (sin(x)/x)
• El espectro muestra que un pulso limitado en tiempo tiene componentes en todas las frecuencias
• La magnitud máxima está en ω = 0 (componente DC)

Este resultado es fundamental en comunicaciones y procesamiento de señales."""
            
            self._update_info(info)
        except Exception as e:
            messagebox.showerror("Error", f"Error al analizar transformada de Fourier:\n{str(e)}")
    
    def _analyze_composite_signal(self):
        """Analiza y visualiza señal compuesta."""
        try:
            data = self.analyzer_fourier_transform.analyze_composite_signal()
            fig = self.visualizer.plot_spectral_analysis(data)
            self._display_figure(fig)
            self.current_analysis_type = 'composite_signal'
            
            f1, f2, f3 = data['frequencies']
            a1, a2, a3 = data['amplitudes']
            
            info = f"""ANÁLISIS ESPECTRAL - SEÑAL COMPUESTA

Análisis espectral de señal compuesta por tres sinusoides:

• Componente 1: {f1} Hz (amplitud {a1})
• Componente 2: {f2} Hz (amplitud {a2})
• Componente 3: {f3} Hz (amplitud {a3})

El espectro de frecuencias identifica claramente las tres componentes.
Esto demuestra la capacidad de la FFT para descomponer señales complejas.

Aplicación: Identificación de frecuencias en audio, vibraciones, telecomunicaciones."""
            
            self._update_info(info)
        except Exception as e:
            messagebox.showerror("Error", f"Error al analizar señal compuesta:\n{str(e)}")
    
    def _analyze_piecewise_function(self):
        """Analiza y visualiza función por partes."""
        try:
            t = np.linspace(0, 5, 1000)
            f_t = self.analyzer_laplace.piecewise_function(t)
            fig = self.visualizer.plot_piecewise_function(t, f_t)
            self._display_figure(fig)
            self.current_analysis_type = 'piecewise'
            
            info = """TRANSFORMADA DE LAPLACE - FUNCIÓN POR PARTES

Función definida por partes:
• Para 0 ≤ t < 2: f(t) = t (función lineal creciente)
• Para t ≥ 2: f(t) = 2 (función constante)
• Transformada de Laplace: F(s) = 1/s² - e^(-2s)/s²

La gráfica muestra la discontinuidad en t = 2.
Esta función es útil para modelar sistemas con cambios abruptos.

Aplicación: Análisis de sistemas de control, circuitos con conmutación."""
            
            self._update_info(info)
        except Exception as e:
            messagebox.showerror("Error", f"Error al analizar función por partes:\n{str(e)}")
    
    def _analyze_system_response(self):
        """Analiza y visualiza respuesta de sistema de segundo orden."""
        try:
            data = self.analyzer_laplace.second_order_system_response()
            fig = self.visualizer.plot_system_response(data)
            self._display_figure(fig)
            self.current_analysis_type = 'system_response'
            
            overshoot = data['overshoot']
            settling_time = data['settling_time']
            zeta = data['zeta']
            omega_0 = data['omega_0']
            
            info = f"""TRANSFORMADA DE LAPLACE - SISTEMA DE SEGUNDO ORDEN

Sistema de segundo orden con ζ = {zeta} (subamortiguado) y ω₀ = {omega_0:.2f} rad/s

Características:
• Sobrepaso máximo: {overshoot:.1f}%"""
            
            if settling_time:
                info += f"\n• Tiempo de establecimiento: {settling_time:.2f} s"
            
            info += """

La respuesta muestra oscilaciones amortiguadas que convergen al valor final.
La transformada de Laplace permite analizar la estabilidad y comportamiento dinámico.

Aplicación: Diseño de controladores, análisis de circuitos RLC, sistemas mecánicos."""
            
            self._update_info(info)
        except Exception as e:
            messagebox.showerror("Error", f"Error al analizar sistema:\n{str(e)}")
    
    def _save_figure(self):
        """Guarda la figura actual en un archivo."""
        if self.current_figure is None:
            messagebox.showwarning("Advertencia", "No hay gráfica para guardar.")
            return
        
        # Sugerir nombre de archivo basado en el tipo de análisis
        default_names = {
            'fourier_series': 'serie_fourier_onda_cuadrada.png',
            'fourier_pulse': 'transformada_fourier_pulso.png',
            'composite_signal': 'analisis_espectral_señal.png',
            'piecewise': 'funcion_partes_laplace.png',
            'system_response': 'respuesta_sistema_laplace.png'
        }
        
        default_name = default_names.get(self.current_analysis_type, 'grafica.png')
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("PDF files", "*.pdf"), ("All files", "*.*")],
            initialfile=default_name,
            title="Guardar gráfica"
        )
        
        if file_path:
            try:
                self.current_figure.savefig(file_path, dpi=300, bbox_inches='tight')
                messagebox.showinfo("Éxito", f"Gráfica guardada en:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Error al guardar la gráfica:\n{str(e)}")
    
    def _close_figure(self):
        """Cierra la figura actual."""
        if self.current_figure:
            plt.close(self.current_figure)
            self.current_figure = None
            self.current_analysis_type = None
        
        self._clear_plot_area()
        self.initial_label = ttk.Label(
            self.canvas_frame,
            text="Seleccione un análisis para comenzar",
            font=('Arial', 12)
        )
        self.initial_label.grid(row=0, column=0)
        
        self.save_button.config(state='disabled')
        self.close_button.config(state='disabled')
        self._update_info("")


def main():
    """Función principal para ejecutar la aplicación."""
    root = tk.Tk()
    app = SignalAnalysisGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

