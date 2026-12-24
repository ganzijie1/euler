# Binet 逼近分数在大素数处的首项

沿用[最优正多项式](gamma_pollaczek_optimal_zh.md)中的奇数 \(n\) 与 \(q_n\)。写
\[
 A_{n,m}=\mathcal L\left(\frac{q_n(-m^2)^2-q_n(t)^2}{m^2+t}\right),
 \quad \mathcal L(t^j)=(-1)^j B_{2j+2}/(2j+2),\qquad
 R_{n,m}=A_{n,m}/q_n(-m^2)^2 .
\]
则 \(G(m)-R_{n,m}\) 等于用 \(u\) 最优多项式处理 \(w\) 的正余项。取奇素数 \(p\le n,\ p\nmid m\)，写 \(n=kp+r,\ 0\le r<p,\ H=(p-1)/2\)。若 \(k+r\le H\)，则
\[
 p^{2k+1}A_{n,m}\equiv
 -\frac{2^{4k-2}}{2k(k!)^2}m^{2k-2}r_r(2m)^2\pmod p.
\]
当右侧非零时，\(R_{n,m}\) 的既约分母至少含 \(p^{2k+1}\)，因 \(q_n(-m^2)=r_n(2m)/(2m)\) 在该处整。

## 生成函数与矩

由二项式展开
\[
 r_n(2X)=\sum_{j=1}^n 2^j\binom{2X}j\binom{n-1}{j-1}.
\]
因 \(k<p\)，乘 \(p^k\) 后只剩 \(j=kp+a,\ 0\le a\le r\)。每个完整的 \(p\) 因子块在下降阶乘中模 \(p\) 给出 \(2(X^p-X)\)，而 \(2^{kp+a}\equiv2^{k+a}\)。由 Wilson 和 Lucas 同余，
\[
 p^k r_n(2X)\equiv\frac{(-4)^k}{k!}(X^p-X)^k r_r(2X).
\]
当 \(r=0\) 时仅 \(a=0\) 贡献，约定 \(r_0=1\)。当 \(r>0\) 时 \(a=0\) 的末个二项式为零模 \(p\)。

令 \(f(t)\) 为 \(\mathcal L\) 内的多项式乘上 \(p^{2k}\)，则其系数在 \(p\) 处整。由 \(2\deg f+2\le2n-2<p(p-1)\) 及[幂和整性](gamma_harmonic_adaptive_zh.md)，
\[
 p\mathcal L(f)\equiv\sum_{\ell\ge1}
 \frac1\ell [X^{\ell(p-1)}] X^2 f(-X^2).
\]
事实上仅当 \(2j+2=\ell(p-1)\) 时有贡献，此时 \(p B_{2j+2}\equiv-1\)，且 \(2j+2\equiv-\ell\)。

## 提取系数

令 \(Y=X^2,\ c=m^2,\ U(Y)=Y^k r_r(2X)^2\)，这是次数 \(k+r\le H\) 且常数项为零的多项式。由上面的生成函数同余，
\[
 X^2 f(-X^2)\equiv \frac{2^{4k-2}}{(k!)^2}
 U(Y)\frac{(Y^H-1)^{2k}}{Y-c}.
\]
利用 \(c^H=1\)，拆开 \(U(Y)-U(c)\) 和 \(U(c)\)。前一项除以 \(Y-c\) 后次数小于 \(H\)，常数项为 \(U(c)/c\)。后一项使用 \((Y^H-1)/(Y-c)\) 的常数项 \(1/c\)。合并得除公共因子外第 \(\ell H\) 项系数为
\[
 (U(c)/c)(-1)^\ell\binom{2k-1}{\ell-1}.
\]
除以 \(\ell\) 后求和即为 \(-U(c)/(2kc)\)，结论成立。

[模素数核验](verify_gamma_pollaczek_prime.py)检查 8204 组参数，8049 组首项非零。[积分核验](verify_gamma_pollaczek_optimal.py)在 \(m=8,\ldots,256\) 的六个二次幂上取 \(n=m+1\)，检查范数、带 \(t\) 的矩、误差二倍界和渐近首项。
