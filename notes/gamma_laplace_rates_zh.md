# 无形式群整性时的局部分母速率

设 \(L(x)=\sum_{j\ge1}c_jx^j/j,\ c_1=1,\ f=L^{-1},\ g=e^L-1\)。固定 \(k\ge1,\ p>2k+1\) 为素数，假设所有 \(c_j\in\mathbb Z_p\)。沿用[幂的公分母](gamma_laplace_coordinate_zh.md)。

* 若 \(c_{ip}\equiv0\pmod p\) 对 \(1\le i<k\) 成立，则 \(v_p(d_m(f))\le m/(kp-1)\)。若又有 \(c_{kp}\ne0\bmod p\)，则 \(v_p(d_m(f))\ge\lfloor m/(kp)\rfloor\)。
* 若 \(c_{ip}\equiv c_i\pmod p\) 对 \(1\le i<k\) 成立，则 \(v_p(d_m(g))\le m/(k(p-1))\)。若又有 \(c_{kp}\not\equiv c_k\pmod p\)，则 \(v_p(d_m(g))\ge\lfloor m/(kp)\rfloor\)。

## 证明

第一种情形下 \(L\) 在次数小于 \(kp\) 处均整。在次数 \(j\ge kp\) 处，系数赋值至少为 \(-(j-1)/(kp-1)\)。若 \(p^2\mid j\)，用 \(p^a-1\ge a(kp-1)\) 对 \(a\ge2\) 成立。由 \(L(f)=x\) 递推，这一线性赋值界对 \(f\) 也成立，因为复合中各因子的次数减一相加等于总次数减一。若 \(c_{kp}\ne0\bmod p\)，则 \(f\) 在第 \(kp\) 次的系数恰有赋值 \(-1\)。

第二种情形下取 \(H=\prod_{1\le i<k}(1-x^i)^{-b_i}\)，使 \(\log H\) 匹配 \(L\) 在 \(1,\ldots,k-1\) 次的系数。递推 \(i b_i=c_i-\sum_{d\mid i,\ d<i}db_d\) 得 \(b_i\in\mathbb Z_p\)，故 \(H\) 整。写 \(V=L-\log H\)。其次数至少为 \(k\)，并且 \(j<kp\) 的系数整，因为当 \(j=ip,\ i<k\) 时 \(j[x^j]\log H=c_i\)。若 \(j\ge kp\)，有
\[
 v_p([x^j]V)\ge -(j-k)/(k(p-1)).
\]
当 \(v_p(j)\le1\) 直接成立，较高幂由 \(p^a\ge k(1+a(p-1))\) 得出。故 \(V^r/r!\) 在次数 \(n\) 处的赋值至少为
\[
 -(n-kr)/(k(p-1))-r/(p-1)=-n/(k(p-1)).
\]
这也控制了 \(H\exp V\) 及 \(g\) 的各次幂。

若 \(c_{kp}\not\equiv c_k\)，需单独核对指数的第 \(kp\) 项。令 \(v=[x^k]V\)。来自 \(V\) 的贡献乘 \(p\) 后为 \(c_{kp}/k-[x^{kp}](p\log H)\)，来自 \(V^p/p!\) 的贡献乘 \(p\) 后模 \(p\) 为 \(-v\)，其余项均整。因 \(p[x^{kp}]\log H=[x^k]\log H\)，总和为 \((c_{kp}-c_k)/k\bmod p\)。更低次数均整，因此乘回 \(H\) 不改变该判断。

两种情形下，减去次数小于 \(kp\) 的整系数截断后，取 \(\lfloor m/(kp)\rfloor\) 次幂的最低次系数就给出下界。因展开只用到整系数多项式乘各次幂，仍受 \(d_m\) 控制。

## 有理微分的例子

取 \(L(x)=(-\log(1-x)+\arctan x)/2\)。则 \(c_j=(1+\sin(\pi j/2))/2\)。对 \(p\equiv1\bmod4\)，第一侧 \(k=1\)，第二侧 \(e^L\) 在 \(\mathbb Z_p\) 上整，因为 \(\sqrt{-1}\in\mathbb Z_p\)，用两条对数表达反正切后得到整指数的二项式级数。对 \(p\equiv3\bmod4\)，第一侧 \(k=2\)，第二侧 \(k=1\)。由模 4 的素数定理及分部求和，
\[
 \log d_m(f)=(3/4+o(1))m\log m,\qquad
 \log d_m(g)=(1/2+o(1))m\log m.
\]
这里对 2 用固定指数界，因 \(L(2x)/2\) 在零点各阶导数的 2 进分母有界，或将缩放换成 \(4x\) 直接得到整数导数。故在[有理微分定理](gamma_laplace_rational_form_zh.md)中去掉形式群整性确实会改变结论。

