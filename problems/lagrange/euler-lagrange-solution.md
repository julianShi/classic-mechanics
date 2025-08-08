## Solution

### Step 1: Define the Lagrangian

Given:
- Kinetic energy: $T(x,\theta)=\frac{m}{2}\left(\dot{x}^{2} +( l+x)^{2}\dot{\theta }^{2}\right)$
- Potential energy: $V( x,\theta ) =\frac{kx^{2}}{2}-mg( l+x)\cos( \theta )$

The Lagrangian is:
$$L = T - V = \frac{m}{2}\left(\dot{x}^{2} +( l+x)^{2}\dot{\theta }^{2}\right) - \frac{kx^{2}}{2} + mg( l+x)\cos( \theta )$$

### Step 2: Apply Euler-Lagrange equation for the radial coordinate $x$

The Euler-Lagrange equation is:
$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{x}}\right) - \frac{\partial L}{\partial x} = 0$$

**Calculate $\frac{\partial L}{\partial \dot{x}}$:**
$$\frac{\partial L}{\partial \dot{x}} = m\dot{x}$$

**Calculate $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{x}}\right)$:**
$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{x}}\right) = m\ddot{x}$$

**Calculate $\frac{\partial L}{\partial x}$:**
$$\frac{\partial L}{\partial x} = \frac{\partial}{\partial x}\left[\frac{m}{2}(l+x)^2\dot{\theta}^2\right] - \frac{\partial}{\partial x}\left[\frac{kx^2}{2}\right] + \frac{\partial}{\partial x}[mg(l+x)\cos\theta]$$

$$= m(l+x)\dot{\theta}^2 - kx + mg\cos\theta$$

**First Euler-Lagrange equation:**
$$m\ddot{x} - m(l+x)\dot{\theta}^2 + kx - mg\cos\theta = 0$$

Rearranging:
$$\boxed{m\ddot{x} = m(l+x)\dot{\theta}^2 - kx + mg\cos\theta}$$

### Step 3: Apply Euler-Lagrange equation for the angular coordinate $\theta$

**Calculate $\frac{\partial L}{\partial \dot{\theta}}$:**
$$\frac{\partial L}{\partial \dot{\theta}} = m(l+x)^2\dot{\theta}$$

**Calculate $\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{\theta}}\right)$:**
$$\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{\theta}}\right) = m(l+x)^2\ddot{\theta} + 2m(l+x)\dot{\theta}\dot{x}$$

**Calculate $\frac{\partial L}{\partial \theta}$:**
$$\frac{\partial L}{\partial \theta} = \frac{\partial}{\partial \theta}[mg(l+x)\cos\theta] = -mg(l+x)\sin\theta$$

**Second Euler-Lagrange equation:**
$$m(l+x)^2\ddot{\theta} + 2m(l+x)\dot{\theta}\dot{x} + mg(l+x)\sin\theta = 0$$

Dividing by $m(l+x)$:
$$\boxed{(l+x)\ddot{\theta} + 2\dot{\theta}\dot{x} + g\sin\theta = 0}$$

### Final Newton's Equations of Motion:

The two coupled differential equations describing the motion of the spring pendulum are:

**Radial equation:**
$$\boxed{m\ddot{x} = m(l+x)\dot{\theta}^2 - kx + mg\cos\theta}$$

**Angular equation:**
$$\boxed{(l+x)\ddot{\theta} + 2\dot{\theta}\dot{x} + g\sin\theta = 0}$$

### Physical Interpretation:

1. **Radial equation**: The radial acceleration depends on:
   - Centrifugal force: $m(l+x)\dot{\theta}^2$ (outward)
   - Spring restoring force: $-kx$ (inward)
   - Gravitational component: $mg\cos\theta$ (radial component)

2. **Angular equation**: The angular acceleration depends on:
   - Coriolis-like term: $2\dot{\theta}\dot{x}$ (coupling between radial and angular motion)
   - Gravitational torque: $g\sin\theta$ (restoring torque)
   - Variable moment of inertia: $(l+x)$ (changes with radial position)

These equations capture the complex coupling between the radial oscillation of the spring and the pendular motion in the gravitational field.
