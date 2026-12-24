from math import isqrt


def check():
    scale = 10000
    target = 1697
    for j in range(-scale,scale):
        # x in [j/scale, (j+1)/scale]
        a = isqrt((10*scale+6*(j+1))*scale)+1
        b = isqrt((2*scale-2*j)*scale)+1
        u = max(abs(scale-2*j),abs(scale-2*(j+1)))
        v = max(abs(2*j),abs(2*(j+1)))
        left = (8*scale+2*(a+b))**200*(u*v)**3
        assert left*100**200 < target**200*scale**206, j
    assert 1600**200*6**3 < target**200


if __name__ == "__main__":
    check()
    print("20000 intervals verified")
