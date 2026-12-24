import mpmath as m

m.mp.dps = 44
q = 2*m.euler
a = q-1


def f(s):
    return -m.log(s)-q*q/(s+a)


def inverse_step(s, x):
    target = f(s)
    for _ in range(22):
        t = 2*m.sqrt(x)
        i = m.besseli(0,t)
        error = -q-2*m.besselk(0,t)/i-target
        if abs(error) < m.mpf("1e-35"):
            return x
        x -= error*x*i*i
    raise ArithmeticError((s,x))


def continuation(t):
    # Start on the real axis outside the support, approach t from above.
    x = inverse_step(4, m.mpf(".3"))
    for z in [4+1j, t+1j, t]:
        start = continuation.current
        for k in range(1,65):
            x = inverse_step(start+(z-start)*m.mpf(k)/64, x)
        continuation.current = z
    continuation.current = m.mpf(4)
    return x


continuation.current = m.mpf(4)


if __name__ == "__main__":
    b = m.findroot(lambda x:f(x)+q, (m.mpf(".0001"), m.mpf(".001")),
                   solver="bisect", maxsteps=180)
    print("b", b)
    for t in map(m.mpf, [".07", ".18", ".45"]):
        s = m.findroot(lambda x:f(x)-f(t), (b,a*a), solver="bisect", maxsteps=180)
        x = continuation(t)
        y = continuation(s)
        print(t, m.nstr(s,12), m.nstr(x,10), m.nstr(abs(x-y),5), flush=True)
        assert x.imag < 0 and abs(x-y) < m.mpf("1e-30")
