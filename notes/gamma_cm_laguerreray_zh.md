# 同一有理序列在实数和素数幂下标的极限

令 \(A_n=p_n/Q_n\) 为[直接逼近](gamma_positive_laguerre_zh.md)，对奇素数 p 和 \(t=p^m\)，记
\[
 B_m=\frac{A_t-p A_{pt}}{1-p}.
\]
实数端 \(B_m\to\gamma\)，而 p 进端 \(B_m\to1\)。更精确地，充分大 m 时
\[
 v_p(B_m-1)=m-1,\qquad
 (B_m-1)/p^{m-1}\equiv2\pmod p .
\]

## 局部展开

设 \(w_k(x)=\prod_{i=0}^{k-1}(x-i)^2/k!\)。在 \(p\mathbb Z_p\) 取
\[
 Q(x)=\sum_{k\ge0}w_k(x),\qquad K(x)=\sum_{k\ge0} H_k w_k(x).
\]
代入 \(x=py\)，乘积系数赋值至少 \(2\lceil k/p\rceil-v_p(k!)\)，其线性增长足以覆盖 \(H_k\) 的分母，故为收敛解析函数，允许求导。在非负整数 n 处，超过 n 的项含二重零点。由[调和数公式](gamma_cm_laguerrepairedfull_zh.md)，
\[
 A_n=2H_n+\chi(n),\qquad
 \chi(x)=\frac{(1+x)^{-2}-Q'(x)-K(x)}{Q(x)}
\]
在 0 附近成立。特别地
\[
 \chi(0)=1,\qquad
 \chi'(0)=-2-2\sum_{k\ge1}(k-1)!/k.
\]
仅 \(k=p\) 项赋值为 \(-1\)。对 \(k=pu,\ u\ge2\)，有 \(v_p((k-1)!)\ge u-1\ge1+v_p(u)\)。故 Wilson 公式给出 \(p\chi'(0)\equiv2\bmod p\)。

另一方面
\[
 H_t-pH_{pt}=-p\sum_{1\le j\le pt,\ p\nmid j}1/j
\]
在 \(p^{m+2}\mathbb Z_p\) 中，由 j 和 \(pt-j\) 配对即得。于是
\[
 B_m=1+(1+p)t\chi'(0)+O_p(t^2)+O_p(p^{m+2}),
\]
最后一个误差的赋值至少 \(m+2\)，这就给出了结论。

## 比较的限制

若 \(\gamma=a/b\)，\(b>0\)，则对充分大 m，
\(v_p(bB_m-a)=v_p(b-a)\)，而实误差指数衰减。两点的局部信息可以同时成立。例如
\[
 a/b+(1-a/b+2p^{m-1})/(1+p^{p^m})
\]
也有相同的两个极限和 p 进首项，实误差更小。因此仍需约束其他素数处的分母或利用原方程。

## 对全部层数成立的首项

在整系数收敛级数环 \(\mathbb Z_p\langle y\rangle\) 中，
\[
 Q(py)\equiv1-py^2\pmod{p^2},\qquad
 K(py)\equiv-y^2+\mathbf1_{p=3}(y^3-y)^2\pmod p.
\]
事实上 \(w_p(py)\equiv-py^2\bmod p^2\)。其余正下标在 Q 中都被 \(p^2\) 整除。写 \(d=\lceil k/p\rceil\)。若 \(k>p\)，有 \(v_p(k!)\le d+v_p(d!)\)，所以 \(2d-v_p(k!)\ge d-v_p(d!)\)。该下界为整数且至少 \((d+1)/2\)。乘 \(H_k\) 时要大于 \(\lfloor\log_p k\rfloor\)，除 \(p=3,k=9\) 外这由同一界得到（对 \(d=2\) 直接取整）。对例外项，\(9!/3^4\equiv1\) 且 \(9H_9\equiv1\bmod3\)，乘积中 0、3、6 给出三个一次因子，故余项为 \((y^3-y)^2\)。

于是
\[
 \chi(py)\equiv (1+y)^2-\mathbf1_{p=3}(y^3-y)^2\bmod p.
\]
取 \(y=p^{m-1}\)，因 \(\chi(0)=1\)，可得 \(B_1-1\equiv3\bmod p\)，且对每个 \(m\ge2\)，
\(B_m-1\equiv2p^{m-1}\bmod p^m\)。


