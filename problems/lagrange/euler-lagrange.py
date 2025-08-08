#!/usr/bin/env python3
"""
Solve Euler-Lagrange equations for two-dimensional spring pendulum
"""

import sympy as sp
from sympy import symbols, cos, sin, diff, simplify, Function

# Define variables and parameters
t = symbols('t', real=True, positive=True)
x, theta = symbols('x theta', real=True)
l, m, g, k = symbols('l m g k', real=True, positive=True)

# Define x and theta as functions of time
x = Function('x')(t)
theta = Function('theta')(t)

# Define derivatives
x_dot = diff(x, t)
x_ddot = diff(x_dot, t)
theta_dot = diff(theta, t)
theta_ddot = diff(theta_dot, t)

print("Two-Dimensional Spring Pendulum - Euler-Lagrange Analysis")
print("="*60)
print()

# Define kinetic energy
T = (m/2) * (x_dot**2 + (l + x)**2 * theta_dot**2)
print("Kinetic Energy:")
print(f"T = {T}")
print()

# Define potential energy
V = k*x**2/2 - m*g*(l + x)*cos(theta)
print("Potential Energy:")
print(f"V = {V}")
print()

# Define Lagrangian
L = T - V
print("Lagrangian L = T - V:")
print(f"L = {simplify(L)}")
print()

# Euler-Lagrange equation for x coordinate
print("Applying Euler-Lagrange equation for x:")
print("d/dt(∂L/∂ẋ) - ∂L/∂x = 0")
print()

# Calculate ∂L/∂ẋ
dL_dx_dot = diff(L, x_dot)
print(f"∂L/∂ẋ = {dL_dx_dot}")

# Calculate d/dt(∂L/∂ẋ)
d_dt_dL_dx_dot = diff(dL_dx_dot, t)
print(f"d/dt(∂L/∂ẋ) = {d_dt_dL_dx_dot}")

# Calculate ∂L/∂x
dL_dx = diff(L, x)
print(f"∂L/∂x = {dL_dx}")
print()

# First Euler-Lagrange equation
eq1 = d_dt_dL_dx_dot - dL_dx
eq1_simplified = simplify(eq1)
print("First Euler-Lagrange equation (for x):")
print(f"{eq1_simplified} = 0")
print()

# Euler-Lagrange equation for θ coordinate
print("Applying Euler-Lagrange equation for θ:")
print("d/dt(∂L/∂θ̇) - ∂L/∂θ = 0")
print()

# Calculate ∂L/∂θ̇
dL_dtheta_dot = diff(L, theta_dot)
print(f"∂L/∂θ̇ = {dL_dtheta_dot}")

# Calculate d/dt(∂L/∂θ̇)
d_dt_dL_dtheta_dot = diff(dL_dtheta_dot, t)
print(f"d/dt(∂L/∂θ̇) = {d_dt_dL_dtheta_dot}")

# Calculate ∂L/∂θ
dL_dtheta = diff(L, theta)
print(f"∂L/∂θ = {dL_dtheta}")
print()

# Second Euler-Lagrange equation
eq2 = d_dt_dL_dtheta_dot - dL_dtheta
eq2_simplified = simplify(eq2)
print("Second Euler-Lagrange equation (for θ):")
print(f"{eq2_simplified} = 0")
print()

print("="*60)
print("FINAL NEWTON'S EQUATIONS:")
print("="*60)
print(f"Equation 1 (radial): {eq1_simplified} = 0")
print(f"Equation 2 (angular): {eq2_simplified} = 0")
print("="*60)