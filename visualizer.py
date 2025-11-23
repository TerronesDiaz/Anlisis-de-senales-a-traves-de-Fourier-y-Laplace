"""
Módulo de visualización de análisis de señales
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import Optional
from pathlib import Path


class SignalVisualizer:
    """Clase para visualizar resultados de análisis de señales."""
    
    def __init__(self):
        """Inicializa el visualizador con configuración de estilo."""
        plt.style.use('seaborn-v0_8-darkgrid')
        plt.rcParams['figure.figsize'] = (12, 4)
        plt.rcParams['font.size'] = 10
    
    def plot_fourier_series(self, t: np.ndarray, original: np.ndarray, 
                           approximations: dict, save_path: Optional[str] = None) -> plt.Figure:
        """
        Visualiza la aproximación de onda cuadrada mediante serie de Fourier.
        
        Args:
            t: Array de tiempo
            original: Onda cuadrada original
            approximations: Diccionario {n_terminos: aproximacion}
            save_path: Ruta opcional para guardar la figura
            
        Returns:
            Figura de matplotlib
        """
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Aproximación de Onda Cuadrada mediante Serie de Fourier', 
                     fontsize=16, fontweight='bold')
        
        terms = sorted(approximations.keys())
        
        for idx, (ax, n_term) in enumerate(zip(axes.flatten(), terms)):
            approximation = approximations[n_term]
            
            ax.plot(t, original, 'k--', linewidth=1.5, label='Onda original', alpha=0.7)
            ax.plot(t, approximation, 'b-', linewidth=2, 
                   label=f'Aproximación ({n_term} términos)')
            ax.set_xlabel('Tiempo (t)', fontsize=11)
            ax.set_ylabel('Amplitud', fontsize=11)
            ax.set_title(f'Aproximación con {n_term} término{"s" if n_term > 1 else ""}', 
                        fontsize=12)
            ax.legend(loc='upper right')
            ax.grid(True, alpha=0.3)
            ax.set_ylim([-1.5, 1.5])
        
        plt.tight_layout()
        
        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_fourier_transform_pulse(self, data: dict, save_path: Optional[str] = None) -> plt.Figure:
        """
        Visualiza la transformada de Fourier de un pulso rectangular.
        
        Args:
            data: Diccionario con datos del análisis
            save_path: Ruta opcional para guardar la figura
            
        Returns:
            Figura de matplotlib
        """
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        fig.suptitle('Transformada de Fourier de un Pulso Rectangular', 
                     fontsize=16, fontweight='bold')
        
        # Señal en el dominio del tiempo
        ax1.plot(data['time'], data['signal'], 'b-', linewidth=2)
        ax1.set_xlabel('Tiempo (s)', fontsize=11)
        ax1.set_ylabel('Amplitud', fontsize=11)
        ax1.set_title('Señal en el Dominio del Tiempo', fontsize=12)
        ax1.grid(True, alpha=0.3)
        ax1.set_ylim([-0.2, 1.2])
        
        # Espectro de frecuencias (solo frecuencias positivas)
        idx_positivos = data['frequency'] >= 0
        ax2.plot(data['frequency'][idx_positivos], 
                data['magnitude'][idx_positivos], 'r-', linewidth=2)
        ax2.set_xlabel('Frecuencia (Hz)', fontsize=11)
        ax2.set_ylabel('Magnitud |F(ω)|', fontsize=11)
        ax2.set_title('Espectro de Frecuencias', fontsize=12)
        ax2.grid(True, alpha=0.3)
        ax2.set_xlim([0, 50])
        
        plt.tight_layout()
        
        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_spectral_analysis(self, data: dict, save_path: Optional[str] = None) -> plt.Figure:
        """
        Visualiza el análisis espectral de una señal compuesta.
        
        Args:
            data: Diccionario con datos del análisis
            save_path: Ruta opcional para guardar la figura
            
        Returns:
            Figura de matplotlib
        """
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        fig.suptitle('Análisis Espectral de Señal Compuesta', fontsize=16, fontweight='bold')
        
        # Señal en el tiempo
        ax1.plot(data['time'][:500], data['signal'][:500], 'b-', linewidth=1.5)
        ax1.set_xlabel('Tiempo (s)', fontsize=11)
        ax1.set_ylabel('Amplitud', fontsize=11)
        ax1.set_title('Señal en el Dominio del Tiempo', fontsize=12)
        ax1.grid(True, alpha=0.3)
        
        # Espectro de frecuencias
        idx_positivos = data['frequency'] >= 0
        f1, f2, f3 = data['frequencies']
        ax2.stem(data['frequency'][idx_positivos][:400], 
                data['magnitude'][idx_positivos][:400], 
                'r', markerfmt='ro', basefmt=' ')
        ax2.set_xlabel('Frecuencia (Hz)', fontsize=11)
        ax2.set_ylabel('Magnitud', fontsize=11)
        ax2.set_title(f'Espectro: Componentes en {f1} Hz, {f2} Hz y {f3} Hz', fontsize=12)
        ax2.grid(True, alpha=0.3)
        ax2.set_xlim([0, 250])
        
        plt.tight_layout()
        
        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_piecewise_function(self, t: np.ndarray, f_t: np.ndarray, 
                                breakpoint: float = 2.0, 
                                save_path: Optional[str] = None) -> plt.Figure:
        """
        Visualiza una función definida por partes.
        
        Args:
            t: Array de tiempo
            f_t: Valores de la función
            breakpoint: Punto de discontinuidad
            save_path: Ruta opcional para guardar la figura
            
        Returns:
            Figura de matplotlib
        """
        fig, ax = plt.subplots(figsize=(10, 6))
        
        ax.plot(t, f_t, 'b-', linewidth=2.5)
        ax.axvline(x=breakpoint, color='r', linestyle='--', linewidth=1.5, 
                  alpha=0.7, label=f't = {breakpoint} (discontinuidad)')
        ax.set_xlabel('Tiempo (t)', fontsize=12)
        ax.set_ylabel('f(t)', fontsize=12)
        ax.set_title('Función Definida por Partes - Ejercicio 2', fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=11)
        
        # Añadir ecuación como texto (usando formato simple y robusto)
        try:
            # Intentar con LaTeX simple
            ax.text(3.5, 1.0, 
                   r'$f(t) = t$ si $0 \leq t < 2$' + '\n' + r'$f(t) = 2$ si $t \geq 2$', 
                   fontsize=12, bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5),
                   verticalalignment='center')
        except Exception:
            # Si falla LaTeX, usar texto plano
            ax.text(3.5, 1.0, 
                   'f(t) = t si 0 ≤ t < 2\nf(t) = 2 si t ≥ 2', 
                   fontsize=12, bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5),
                   verticalalignment='center')
        
        plt.tight_layout()
        
        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_system_response(self, data: dict, save_path: Optional[str] = None) -> plt.Figure:
        """
        Visualiza la respuesta de un sistema de segundo orden.
        
        Args:
            data: Diccionario con datos de la respuesta
            save_path: Ruta opcional para guardar la figura
            
        Returns:
            Figura de matplotlib
        """
        fig, ax = plt.subplots(figsize=(12, 6))
        
        ax.plot(data['time'], data['response'], 'b-', linewidth=2.5, 
               label='Respuesta del sistema')
        ax.axhline(y=1, color='r', linestyle='--', linewidth=1.5, 
                  alpha=0.7, label='Valor final')
        ax.set_xlabel('Tiempo (s)', fontsize=12)
        ax.set_ylabel('Salida y(t)', fontsize=12)
        
        zeta = data['zeta']
        omega_0 = data['omega_0']
        ax.set_title(f'Respuesta al Escalón: Sistema de Segundo Orden '
                    f'(ζ={zeta}, ω₀={omega_0:.2f} rad/s)', 
                    fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=11)
        
        # Calcular y mostrar características
        overshoot = data['overshoot']
        settling_time = data['settling_time']
        
        info_text = f'Sobrepaso: {overshoot:.1f}%'
        if settling_time:
            info_text += f'\nTiempo de establecimiento: {settling_time:.2f} s'
        
        ax.text(0.6 * data['time'][-1], 0.2, info_text, fontsize=12, 
               bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
        
        plt.tight_layout()
        
        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    @staticmethod
    def close_all():
        """Cierra todas las figuras abiertas."""
        plt.close('all')

