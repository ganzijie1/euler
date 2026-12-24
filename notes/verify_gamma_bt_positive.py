from verify_gamma_bt_glue import columns, image, h, evaluate


def check(n):
    level = (n+4).bit_length()
    vals = list(columns(n, level).values())
    initial = image(vals)[2]
    if initial == 1:
        return
    data = {i:h(2*i)-h(i) for i in range(1,n+5)}
    for k in (n+3,n+4):
        vals.append(evaluate(list(range(2,n+1))+[k],data,level))
        if image(vals)[2] == 1:
            print(n,initial,k,flush=True)
            return
    for k in (n+3,n+4):
        for j in range(2,n+1):
            vals.append(evaluate([i for i in range(1,n+1) if i!=j]+[k],data,level))
            if image(vals)[2] == 1:
                print(n,initial,k,j,flush=True)
                return
    print("remaining",n,initial,image(vals),flush=True)


if __name__ == "__main__":
    for n in range(3,81):
        check(n)
