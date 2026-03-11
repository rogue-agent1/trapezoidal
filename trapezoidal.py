#!/usr/bin/env python3
"""Trapezoidal rule + adaptive integration — zero deps."""
import math

def trapezoid(f, a, b, n=100):
    h=(b-a)/n
    return h*(f(a)/2+sum(f(a+i*h) for i in range(1,n))+f(b)/2)

def adaptive_trapezoid(f, a, b, tol=1e-8):
    whole=trapezoid(f,a,b,1)
    def recurse(a,b,whole,tol,depth=0):
        mid=(a+b)/2
        left=trapezoid(f,a,mid,1); right=trapezoid(f,mid,b,1)
        if depth>50 or abs(left+right-whole)<3*tol: return left+right
        return recurse(a,mid,left,tol/2,depth+1)+recurse(mid,b,right,tol/2,depth+1)
    return recurse(a,b,whole,tol)

def test():
    assert abs(trapezoid(math.sin,0,math.pi,1000)-2.0)<1e-6
    assert abs(trapezoid(lambda x:x**2,0,1,1000)-1/3)<1e-5
    r=adaptive_trapezoid(math.sin,0,math.pi)
    assert abs(r-2.0)<1e-6
    print(f"∫sin(x)dx [0,π] = {r:.10f}"); print("All tests passed!")
if __name__=="__main__": test()
