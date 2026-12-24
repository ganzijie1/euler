# 任意素数幂层的 Frobenius 斜率首个偏差

令 \(p\ge3\) 为素数，\(s\ge1,\ d=(p^s-1)/2,\ 0\le r<p\)。使用[量子联络的有理零点](gamma_quantum_triangle_zh.md)
\[
 R_{pd+r}=-\frac{2\sum_{j=0}^d w_j(pH_{pd+r-pj}-H_j)}{(p-1)\sum_{j=0}^d w_j},
 \qquad w_j=\left(\frac{(pd+r)!}{(pd+r-pj)!\,p^j\,j!}\right)^2.
\]
写 \(a_p=2p\Gamma'_p(0)/(p-1)\)，其中 \(\Gamma_p\) 为 Morita 函数。下面将[第一层公式](gamma_quantum_digit_zh.md)推广到所有层。
\[
 \boxed{R_{pd+r}-a_p\equiv 2p^{E_s}\pmod {p^{E_s+1}},\qquad E_s=(p-1)p^{s-1}-s .}
\]

## 离散原函数的主项

写 \(v=v_p\)，取
\[
 b(X)=-2\log_p(-(p-1)!)+\sum_{m\ge1}
 \frac{2(-1)^mp^m}m\sum_{i=1}^{p-1}i^{-m}X^m.
\]
对每个单项式取零常数离散原函数
\[
 B_m(X)=\sum_{j=0}^m {m\brace j}\frac{X_{\underline{j+1}}}{j+1},
 \qquad B_m(X+1)-B_m(X)=X^m ,
\]
花括号为第二类 Stirling 数。令 \(f=\sum_m b_m B_m,\ b_m=[X^m]b\)。每项系数赋值至少为 \(v(b_m)-\lfloor\log_p(m+1)\rfloor\)，故级数及其导数在闭单位圆盘收敛。整数点上
\(f(k)=-2\log_p\Gamma_p(pk)\)，取 \(k=p^u\to0\) 即有 \(f'(0)=-2p\Gamma_p'(0)\)。

置 \(\delta=1/(p-1),\ \alpha=(p-2-\delta)/p\)。下面验证
\[
 [X^p]f\equiv 2p^{p-2}\pmod {p^{p-1}},\quad
 v([X^j]f)>\alpha j+\delta\quad(j\ge1,\ j\ne p).
\]
常数 \(b_0\) 赋值至少 1。对 \(1\le m\le p-2\)，由有限域幂和得 \(v(b_m)\ge m+1\)。对 \(m=p-1\)，有 \(b_m\equiv 2p^{p-1}\bmod p^p\)，最高项除以 \(p\) 给出所述主项，其余项赋值至少 \(p-2>\alpha(p-1)+\delta\)。对 \(m=p\)，幂和提供额外一位，故原函数项的赋值至少 \(p-1>\alpha(p+1)+\delta\)。对 \(p+1\le m<2p-2\)，原函数项的赋值至少 \(m\)。对 \(m\ge2p-2\)，置 \(l=\lfloor\log_p(m+1)\rfloor\)。此时
\(1+2l\le2(m+1)/p\)，可分 \(l=1\) 和 \(l\ge2\) 直接验证。故
\[
 v(b_m)-l\ge m-2l\ge(1-2/p)(m+1)>\alpha(m+1)+\delta .
\]
这就证明了所需估计。

## 指数展开中唯一的最低项

写
\[
 F_r(X)=\exp f(X)\prod_{i=1}^r(pX+i)^{-2},\qquad t=p^{s-1},\quad L=pt=2d+1 .
\]
对 \(j\ge1\)，有 \(v([X^j]F_r)\ge\alpha j+\delta\)。事实上 \(f^u/u!\) 的次数 \(j\) 项赋值至少
\(\alpha j+\delta s_p(u)\)，其中 \(s_p\) 为数位和。要取等必须每个因子都取次数 \(p\)，且 \(u\) 为 \(p\) 的幂。末段乘积的正次项赋值至少为其次数，严格高于所需界。于是次数 \(L\) 的系数恰有赋值
\[
 B=t(p-2)-v(t!)=\alpha L+\delta,\qquad
 [X^L]F_r\equiv (r!)^{-2}(2p^{p-2})^t/t!\pmod{p^{B+1}}.
\]
所有更高项赋值至少 \(B+1\)。

## 重节点与单位

写 \(U(n)=\prod_{1\le i\le n,\ p\nmid i}i\)，则 \(F_r(k)=U(pk+r)^{-2}\)，
\(F'_r(k)/F_r(k)=f'(0)-2pH_{pk+r}+2H_k\)，由差分递推及其导数得到。置 \(C=\sum_{k=0}^d\binom dk^2 F_r(k)\)，换元 \(k=d-j\) 得
\[
 (p-1)C(R_{pd+r}-a_p)
 =\sum_{k=0}^d\binom dk^2\big(F'_r(k)-2(H_k-H_{d-k})F_r(k)\big).
\]
对单项式 \(X^j\) 右侧泛函值为
\((d!)^2[x^{j-L}]\prod_{k=0}^d(1-kx)^{-2}\)，负次系数约定为零。这由部分分式在无穷远的展开给出。该公式在任意 \(d\) 都保留因子 \((d!)^2\)，故无需估计各个调和数的分母损失。逐项求和合法，因为 \(d\) 固定且幂级数及其导数收敛。

设 \(D=(p-1)/2\)。模 \(p\) 有 \(C\equiv(r!)^{-2}\binom{2d}d\equiv(r!)^{-2}(-1)^{Ds}\)，由 \(d\) 的每一位均为 \(D\) 及 Lucas 定理。故差的赋值为 \(B+2v(d!)=(p-1)t-s\)。写 \(\langle n!\rangle=n!/p^{v(n!)}\)。逐段剥离 \(p\) 的倍数，用 Wilson 定理得
\[
 \langle d!\rangle^2\equiv(D!)^{2s}\equiv(-1)^{(D+1)s},\qquad
 \langle t!\rangle\equiv(-1)^{s-1}\pmod p.
\]
组合以上各式并用 \(2^t\equiv2\bmod p\)，得到首位为 2。

[精确有理数核对](verify_gamma_quantum_tower.py)用下一层余数零的值代替 \(a_p\) 检查相邻层差。覆盖 \(p=5,7,11,13\) 分别至第 \(4,3,2,2\) 层的所有余数。该核对未独立计算 Morita 导数。该公式给出局部精度，尚未把实端斜率的有理性转化为局部条件。
