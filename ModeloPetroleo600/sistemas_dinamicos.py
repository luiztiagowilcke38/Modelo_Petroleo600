import numpy as np

"""
Módulo 37: Sistemas Dinâmicos e Atratores Caóticos
Autor: Luiz Tiago Wilcke

Equações de Lorenz (Simplificadas para Dinâmica de Preço):
dx/dt = sigma * (y - x)
dy/dt = x * (rho - z) - y
dz/dt = x * y - beta * z
"""

def sistema_lorenz_petroleo(estado, sigma=10, rho=28, beta=8/3, dt=0.01):
    """Iteração do sistema de Lorenz via Runge-Kutta 4ª ordem."""
    x, y, z = estado
    
    def derivadas(st):
        u, v, w = st
        du = sigma * (v - u)
        dv = u * (rho - w) - v
        dw = u * v - beta * w
        return np.array([du, dv, dw])
    
    # RK4
    k1 = derivadas(estado)
    k2 = derivadas(estado + k1 * dt / 2)
    k3 = derivadas(estado + k2 * dt / 2)
    k4 = derivadas(estado + k3 * dt)
    
    novo_estado = estado + (dt / 6) * (k1 + 2 * k2 + 2 * k3 + k4)
    return novo_estado

def estimar_expoente_lyapunov(trajetoria, perturbacao=1e-8):
    """Mede a sensibilidade às condições iniciais (Caos)."""
    d0 = perturbacao
    # Simplificação: Taxa de divergência exponencial
    d_final = np.linalg.norm(trajetoria[-1] - trajetoria[0])
    lambda_lyap = np.log(d_final / d0) / len(trajetoria)
    return lambda_lyap
