import numpy as np
import sympy as sym
from sympy import *

def length(x, y):
    return (x**2 + y**2)**0.5

x, y = sym.symbols('x y')

F_expr = y - sym.cos(x + 2*y) + sym.sin(x - 3*y)
Fdx = diff(F_expr, x)
Fdy = diff(F_expr, y)

def gradient_descent(t0, F, Fdx, Fdy, D):
    opt = True                                  #option: the gradient descent
    #opt = false                                #option: the steapest descent
    eps = 1e-8                                  #desired accuracy for solution
    iterMax = 200                              #security measure for while loop
    stp_d = 1/2                                 #the convergence speed is sensitive to the step's multiplier value
    stp_d = 3/4
    #stp_d = 19/20
    t = np.array(t0, dtype=float)                                  #initial solution (approximate solution for the minimum point) (pradinis taskas)
    step = 0.5
    #-----------
    #Extremum point search start --->
    fnk2 = -1e10                                #the function's value in the previous iteration (negative infinity as initial value)
    fnk = F.subs([(x,t[0]),(y,t[1])])           #goal function's value at the point t
    #subs yra sintakses praktikumo teorijoje, symbolic
    grad = np.array([Fdx.subs([(x,t[0]),(y,t[1])]), Fdy.subs([(x,t[0]),(y,t[1])])]) #gradient's vector calculation - inserting numerical values to symbolical partial derivatives, converting to mathematical vector (numpy "vector)
    #virs imame daline isvestine x ir y atzvilgiu, istatydami 1 ir 1 (duoti)
    grad = np.float64(grad)                     #symbolical type's variable convertion to a float type's variable
    grad = - grad/length(grad[0],grad[1])       #grad/length(grad) - unit vector( vector with a length of 1)
    t2 = t + grad * step                        #single use: calculation of next point's coordinates  for stop condition check in next "while" loop. IMPORTANT: t2 becomes numpy "vector" not a ordinary list
    #main loop: iterate until grad vector becomes close to zero OR the length between two successive (consecutive) iteration solution point approaches zero
    iterNr = 1
    while (abs(grad[0]) > eps or abs(grad[1]) > eps) and (length(t[0]-t2[0],t[1]-t2[1]) > eps) and (iterNr < iterMax):
        #abs, nes nesvarbu is kurios puses, svarbiausia, kad nebutu arti nulio
        #(apie while kol nors viena daline isvestine nera arti nulio tol eik toliau                                       
        #in the following "if" condition two strategies cross out: whether grad vector is calculated on each iteration, whether in cases when function changes its monotony, depending on 'opt' value (Option variable)
        if (fnk >  fnk2) or opt:                #target function monotony check (combined with primary option for DESCENT)
            #salyga teisinga, kai persokame minimuma (fnk > fnk2)
            grad = np.array([Fdx.subs([(x,t[0]),(y,t[1])]), Fdy.subs([(x,t[0]),(y,t[1])])])
            grad = np.float64(grad)
            grad = - grad/length(grad[0],grad[1]) #gradiento ilgis
            if fnk > fnk2:                      #the overpassing of extremum point detected
               step = step * stp_d              #therefore current step is reduced
       
        t2 = t                                  #droping previous iteration solution point's value and taking current value, t2 stores previous t point's coordinates
        t = t + grad * step                     #essential line: GRADIENT DESCENT
        fnk2 = fnk                              #droping previous iteration function value and taking current value
        fnk = F.subs([(x,t[0]),(y,t[1])])       #upadating current iteration function value after stepping in gradient direction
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
            min_val = float(F_expr.subs([(x, min_pt[0]), (y, min_pt[1])]).evalf())
            min_points.append((min_pt[0], min_pt[1], min_val))

        max_pt = gradient_descent(A, -F_expr, -Fdx, -Fdy, D)
        if max_pt is not None:
            max_val = float(F_expr.subs([(x, max_pt[0]), (y, max_pt[1])]).evalf())
            max_points.append((max_pt[0], max_pt[1], max_val))

'''print("\nLokalūs minimumai")
for p in min_points:
    print(f"({p[0]:.6f}, {p[1]:.6f}) -> F = {p[2]:.6f}") #-> F = {p[2]:.6f}'''

'''print("\nLokalūs maksimumai")
for p in max_points:
    print(f"({p[0]:.6f}, {p[1]:.6f} -> F = {p[2]:.6f})") # -> F = {p[2]:.6f}'''
     
filt_min_points = []
filt_max_points = []

print("\nLokalūs minimumai")
for i in range(len(min_points)):
    flag = True
    for j in range(len(filt_min_points)):
        if round(min_points[i][2], 6) == round(filt_min_points[j][2], 6):
            flag = False
            break
    if flag:
        filt_min_points.append(min_points[i])

for p in filt_min_points:
    print(f"({p[0]:.6f}, {p[1]:.6f}) -> F = {p[2]:.6f}")

print("\nLokalūs maksimumai")
for i in range(len(max_points)):
    flag = True
    for j in range(len(filt_max_points)):
        if round(max_points[i][2], 6) == round(filt_max_points[j][2], 6):
            flag = False
            break
    if flag:
        filt_max_points.append(max_points[i])
for p in filt_max_points:
    print(f"({p[0]:.6f}, {p[1]:.6f}) -> F = {p[2]:.6f})") # -> F = {p[2]:.6f}
