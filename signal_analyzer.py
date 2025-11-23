"""
Módulo de análisis de señales: Series de Fourier, Transformada de Fourier y Transformada de Laplace
Autor: Terrones
Universidad de Colima - Facultad de Telemática
"""

import numpy as np
from scipy import signal
from scipy.fft import fft, fftfreq
from typing import Tuple, Dict, Any


class FourierSeriesAnalyzer:
    """Analizador de Series de Fourier."""
    
    @staticmethod
    def compute_square_wave_series(t: np.ndarray, n_terms: int = 50) -> np.ndarray:
        """
        Calcula la serie de Fourier de una onda cuadrada.
        
        f(t) = (4/π) * Σ[sin((2k+1)t)/(2k+1)], k = 0, 1, 2, ...
        
        Args:
            t: Array de valores de tiempo
            n_terms: Número de términos de la serie
            
        Returns:
            Array con la aproximación de la onda cuadrada
        """
        result = np.zeros_like(t)
        for k in range(n_terms):
            n = 2 * k + 1
            result += (4 / (n * np.pi)) * np.sin(n * t)
        return result
    
    @staticmethod
    def get_square_wave_data() -> Tuple[np.ndarray, np.ndarray, Dict[int, np.ndarray]]:
        """
        Genera datos para visualización de serie de Fourier de onda cuadrada.
        
        Returns:
            Tupla con (tiempo, onda_original, aproximaciones)
            donde aproximaciones es un dict con {n_terminos: aproximacion}
        """
        t = np.linspace(0, 4 * np.pi, 1000)
        original = signal.square(t)
        
        terms = [1, 5, 10, 50]
        approximations = {}
        
        for n_term in terms:
            approximations[n_term] = FourierSeriesAnalyzer.compute_square_wave_series(t, n_term)
        
        return t, original, approximations


class FourierTransformAnalyzer:
    """Analizador de Transformada de Fourier."""
    
    @staticmethod
    def analyze_rectangular_pulse(pulse_duration: float = 1.0, 
                                   sampling_rate: int = 1000,
                                   time_range: Tuple[float, float] = (-2, 2)) -> Dict[str, Any]:
        """
        Analiza un pulso rectangular en el dominio del tiempo y frecuencia.
        
        Args:
            pulse_duration: Duración del pulso en segundos
            sampling_rate: Frecuencia de muestreo en Hz
            time_range: Rango de tiempo (inicio, fin)
            
        Returns:
            Diccionario con datos del análisis
        """
        t = np.linspace(time_range[0], time_range[1], int(sampling_rate * (time_range[1] - time_range[0])))
        pulse = np.where(np.abs(t) <= pulse_duration / 2, 1.0, 0.0)
        
        # Calcular FFT
        N = len(pulse)
        yf = fft(pulse)
        xf = fftfreq(N, 1 / sampling_rate)
        
        return {
            'time': t,
            'signal': pulse,
            'frequency': xf,
            'magnitude': np.abs(yf),
            'pulse_duration': pulse_duration
        }
    
    @staticmethod
    def analyze_composite_signal(frequencies: Tuple[float, float, float] = (50, 120, 200),
                                 amplitudes: Tuple[float, float, float] = (1.0, 0.5, 0.3),
                                 sampling_rate: int = 1000,
                                 duration: float = 1.0) -> Dict[str, Any]:
        """
        Analiza una señal compuesta por múltiples sinusoides.
        
        Args:
            frequencies: Tupla con las frecuencias en Hz
            amplitudes: Tupla con las amplitudes correspondientes
            sampling_rate: Frecuencia de muestreo en Hz
            duration: Duración de la señal en segundos
            
        Returns:
            Diccionario con datos del análisis
        """
        t = np.linspace(0, duration, int(sampling_rate * duration), endpoint=False)
        f1, f2, f3 = frequencies
        a1, a2, a3 = amplitudes
        
        composite_signal = (a1 * np.sin(2 * np.pi * f1 * t) +
                           a2 * np.sin(2 * np.pi * f2 * t) +
                           a3 * np.sin(2 * np.pi * f3 * t))
        
        # Calcular FFT
        N = len(composite_signal)
        yf = fft(composite_signal)
        xf = fftfreq(N, 1 / sampling_rate)
        
        return {
            'time': t,
            'signal': composite_signal,
            'frequency': xf,
            'magnitude': np.abs(yf),
            'frequencies': frequencies,
            'amplitudes': amplitudes
        }


class LaplaceTransformAnalyzer:
    """Analizador de Transformada de Laplace."""
    
    @staticmethod
    def piecewise_function(t: np.ndarray, breakpoint: float = 2.0) -> np.ndarray:
        """
        Calcula una función definida por partes.
        
        f(t) = { t,  si 0 ≤ t < breakpoint
                { breakpoint,  si t ≥ breakpoint
        
        Args:
            t: Array de valores de tiempo
            breakpoint: Punto de discontinuidad
            
        Returns:
            Array con los valores de la función
        """
        return np.where(t < breakpoint, t, breakpoint)
    
    @staticmethod
    def second_order_system_response(omega_0: float = 2 * np.pi,
                                     zeta: float = 0.3) -> Dict[str, Any]:
        """
        Simula la respuesta de un sistema de segundo orden.
        
        Sistema: d²y/dt² + 2ζω₀(dy/dt) + ω₀²y = ω₀²u(t)
        
        Args:
            omega_0: Frecuencia natural (rad/s)
            zeta: Factor de amortiguamiento
            
        Returns:
            Diccionario con datos de la respuesta del sistema
        """
        # Sistema en el dominio de Laplace: G(s) = ω₀²/(s² + 2ζω₀s + ω₀²)
        num = [omega_0 ** 2]
        den = [1, 2 * zeta * omega_0, omega_0 ** 2]
        system = signal.TransferFunction(num, den)
        
        # Respuesta al escalón
        t, y = signal.step(system)
        
        # Calcular características
        overshoot = (np.max(y) - 1) * 100
        settling_indices = np.where(np.abs(y - 1) < 0.02)[0]
        settling_time = t[settling_indices[0]] if len(settling_indices) > 0 else None
        
        return {
            'time': t,
            'response': y,
            'omega_0': omega_0,
            'zeta': zeta,
            'overshoot': overshoot,
            'settling_time': settling_time
        }

