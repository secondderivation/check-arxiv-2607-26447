# Selected implementation excerpts

Verbatim functions from the two project implementations, provided for inspection. The complete programs and their inputs are outside this documentary edition.

## A · rhs

Source file SHA-256 `9cc44c123c160de1d050228ed29dce6e619087b0d42f2619b3e01d036fe6db7e`.

```python
def rhs(N, u, A, lam):
    x1, x2, x3, x4, Ob, Or = np.exp(u[:6])
    eps, h, _ = eps_h(x1, x2, x3, x4, Ob, Or, A, lam)
    return [eps - h, 2*(2*eps - h), 3*eps - h, -(S6*lam*x1 + 2*h), -(3 + 2*h), -2*(2 + h), h]
```

## B · rates

Source file SHA-256 `4913079abdab7467c2d65ce41787e2b6b8753655dd393fac49cf5f3ec1e91c22`.

```python
def rates(X,beta,lam):
    x,u,g,v,b,r,ein=X
    t=(-1+2*beta)*x*x
    den=4*t+8*u+4*g+g*g
    ray=3+r+3*t+u-3*v
    en=g*ray-12*t-8*u-6*g+2*ROOT6*lam*x*v
    ep=en/den
    h=(g*ep-ray)/2
    return ep,h,den,ray
```
