import numpy as np
import sympy as sym
from sympy import *
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.ticker import FormatStrFormatter

def length(x, y):
    return (x**2 + y**2)**0.5

x, y = sym.symbols('x y')

F_expr = y - sym.cos(x + 2*y) + sym.sin(x - 3*y)
Fdx = diff(F_expr, x)
Fdy = diff(F_expr, y)

def gradient_descent(t0, F, Fdx, Fdy, D):
    opt = True
    eps = 1e-8
    iterMax = 200
    stp_d = 3/4
    t = np.array(t0, dtype=float)
    step = 0.5
    fnk2 = -1e10
    fnk = F.subs([(x,t[0]),(y,t[1])])
    grad = np.array([Fdx.subs([(x,t[0]),(y,t[1])]), 
    Fdy.subs([(x,t[0]),(y,t[1])])])
    grad = np.float64(grad)
    grad = - grad/length(grad[0],grad[1])
    t2 = t + grad * step
    iterNr = 1
    while (abs(grad[0]) > eps or abs(grad[1]) > eps) and (length(t[0]-
    t2[0],t[1]-t2[1]) > eps) and (iterNr < iterMax):
        if (fnk >  fnk2) or opt:
            grad = np.array([Fdx.subs([(x,t[0]),(y,t[1])]), 
    Fdy.subs([(x,t[0]),(y,t[1])])])
            grad = np.float64(grad)
            grad = - grad/length(grad[0],grad[1])
            if fnk > fnk2:
               step = step * stp_d
        t2 = t
        t = t + grad * step
        fnk2 = fnk
        fnk = F.subs([(x,t[0]),(y,t[1])])
        iterNr += 1
        if t[0] < D[0] or t[0] > D[1] or t[1] < D[2] or t[1] > D[3]:
            return None
    return t

xmin, xmax = -5, 5
ymin, ymax = -2, 2
a = 5
b = 5
xstep = (xmax - xmin) / (a - 1)
ystep = (ymax - ymin) / (b - 1)

D = [xmin, xmax, ymin, ymax]
min_points = []
max_points = []

for i in range(b):
    for j in range(a):
        A = np.array([xmin + xstep*j, ymin + ystep*i])
        min_pt = gradient_descent(A, F_expr, Fdx, Fdy, D)
        if min_pt is not None:
            min_val = float(F_expr.subs([(x, min_pt[0]), (y, 
    min_pt[1])]).evalf())
            min_points.append((min_pt[0], min_pt[1], min_val))
        max_pt = gradient_descent(A, -F_expr, -Fdx, -Fdy, D)
        if max_pt is not None:
            max_val = float(F_expr.subs([(x, max_pt[0]), (y, 
    max_pt[1])]).evalf())
            max_points.append((max_pt[0], max_pt[1], max_val))

filt_min_points = []
filt_max_points = []

for i in range(len(min_points)):
    flag = True
    for j in range(len(filt_min_points)):
        if round(min_points[i][2], 6) == round(filt_min_points[j][2],6):
            flag = False
            break
    if flag:
        filt_min_points.append(min_points[i])

for i in range(len(max_points)):
    flag = True
    for j in range(len(filt_max_points)):
        if round(max_points[i][2], 6) == round(filt_max_points[j][2],6):
            flag = False
            break
    if flag:
        filt_max_points.append(max_points[i])

x_vals = np.linspace(-5, 5, 200)
y_vals = np.linspace(-2, 2, 200)
xx, yy = np.meshgrid(x_vals, y_vals)
zz_expr = sym.lambdify((x, y), F_expr, 'numpy')
zz = zz_expr(xx, yy)

fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')
surf = ax.plot_surface(xx, yy, zz, cmap=cm.coolwarm, linewidth=0, 
alpha=0.6)
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('F(x, y)')
ax.set_xlim(-5, 5)
ax.set_ylim(-2, 2)
ax.set_zlim(np.min(zz), np.max(zz))
ax.set_xticks(np.arange(-5, 6, 2))
ax.set_yticks(np.arange(-2, 3, 1))
ax.zaxis.set_major_formatter(FormatStrFormatter('%.02f'))
ax.view_init(elev=40, azim=210)

for p in filt_min_points:
    ax.scatter(p[0], p[1], p[2], color='blue')
for p in filt_max_points:
    ax.scatter(p[0], p[1], p[2], color='red')

plt.show()
