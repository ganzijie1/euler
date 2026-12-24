# 用 Beta 函数计算跨越多个素数幂的分母首项

取[正余项分数](gamma_pollaczek_prime_zh.md)的 \(A_{n,m}\)，设 \(p\ge5,\ p\nmid m,\ p^2<n<p^a\)，且
\[
 H=(p-1)/2,\quad n=kp+r,\quad k=TH+v,\quad
 0\le r<p,\quad a<v<H,\quad 2v+2a<p,\quad (2k\bmod p)>2a .
\]
写 \(Y=X^2,\ c=m^2,\ B_r(Y)=r_r(2X)^2=\sum_i b_iY^i\)。设
\[
 D=2k\binom{2k+T}{T},\qquad
 W_u=\sum_{uH<v+i\le (u+1)H} b_i c^i\quad(0\le u\le2).
\]
则
\[
 pD(n!)^2 A_{n,m}\equiv
 -\frac{4^{2k}(r!)^2}4 c^{k-1}
 \sum_{u=0}^2 W_u\prod_{j=1}^u\frac{T+j}{2v+j}\pmod p .
\]
这允许 \(p\mid D\)。[核验](verify_gamma_pollaczek_beta.py)中 18 组均通过，16 组右端非零，其中全部样本有两组 \(p\mid D\)。

## 矩的简化

对系数在 \(p\) 处整且无常数项的多项式 \(P\)，置
\[
 \Phi(P)=\sum_{s\ge1}[Y^s]P\,\frac{p B_{2s}}{2s},\qquad
 \Psi(P)=\sum_{\ell\ge1}\frac{[Y^{\ell H}]P}{\ell}.
\]
则 \(\Phi(P)-\Psi(P)\in p\mathbb Z_{(p)}\)。非 \(H\) 倍数项用[幂和整性](gamma_harmonic_adaptive_zh.md)。对 \(b=(p-1)\ell\)，有
\[
 (1-p^{b-1})pB_b=\sum_{i=1}^{p-1}\sum_{j=0}^b
 \binom bj i^{b-j}p^jB_j.
\]
这是 Bernoulli 多项式的乘法公式。右边 \(j=0\) 部分模 \(p^{1+v_p(b)}\) 为 \(p-1\)，其余项为零，因 \(v_p(\binom bj)\ge v_p(b)-v_p(j)\)，且 \(j\ge2\) 时 \(j-1-v_p(j)\ge1\)。因此 \(pB_b/b-1/\ell\in p\mathbb Z_{(p)}\)。

令 \(F=(n!r_n(2X))^2/4,\ \Delta F=(F(Y)-F(c))/(Y-c)\)。由定义 \(p(n!)^2 A_{n,m}=\Phi(\Delta F-F(c)/c)\)。后者的输入无常数项。下文在 \(\Psi\) 中忽略常数项。因次数小于 \(p^a\)，输入系数模 \(p^a\) 已足够确定 \(\Psi\bmod p\)。

## 对下降阶乘分块

设 \(Z=Y^H-1\)。模 \(p^a\) 可以将 \(F\) 写成主项
\[
 \frac{4^{2k}(r!)^2}4 Y^k B_r(Y)Z^{2k}
\]
加上系数为 \(p\) 倍数的 \(Y^iZ^d\) 的线性组合，其中
\[
 2k-a<d\le2k,\quad 2i\ge d,\quad i+Hd\le n .
\]
为证此式，展开
\(n!r_n(2X)=\sum_{j=1}^n 2^j\binom{n-1}{j-1}(n!/j!)(2X)^{\underline j}\)。
每项若有 \(l=\lfloor j/p\rfloor\) 个完整块，标量至少含 \(p^{k-l}\)，每个完整块为 \(2XZ+pE(X)\)，其中 \(E\) 在 \(p\) 处整且次数至多 \(p\)。平方后每少保留一个 \(XZ\) 就至少多一个 \(p\)。取偶次幂部分即得范围。保留全部 \(2k\) 块时，每个因子中末尾的 \(r\) 项按 Lucas 同余合并为 \(4^k r!r_r(2X)\) 乘 \((XZ)^k\)，包括 \(r=0\) 时的单项。故主项以外的系数均可取为 \(p\) 的倍数。

## 除差与 Beta 值

对上述单项式作除差。由 \(Z(c)\equiv0\bmod p\)，可舍去含 \(Z(c)^a\) 的项。其余项为
\[
 Z(c)^j Y^i Z^{d-j-1}\frac{Y^H-c^H}{Y-c},\qquad 0\le j<a .
\]
令 \(t=\lfloor(i-1)/H\rfloor,\ b=(t+1)H-i,\ l=d-j\)。因 \(0\le b<H\)，末因子中只有 \(Y^b c^{H-1-b}\) 能贡献。因此该项经 \(\Psi\) 后为
\[
 Z(c)^j c^{H-1-b}(-1)^{l-1}
 \mathrm B(t+1,l),\qquad
 \mathrm B(t+1,l)=\frac{t!(l-1)!}{(t+l)!}.
\]
这由二项式求和或积分得到。由指标范围有 \(T\le t\le T+a+1,\ 2k-2a<l\le2k\)。从 \(\mathrm B(T+1,2k)=1/D\) 出发，先增加 \(t\)，各步比值为 \((t+1)/(t+l+1)\)，分母模 \(p\) 为 \(2v+1,\ldots,2v+(t_{\rm end}-T)\)。再减少 \(l\)，比值为 \((t+l)/(l-1)\)，分母也均为单位。故乘 \(D\) 后全部整，带额外 \(p\) 因子或 \(j>0\) 的项消失。

主项中取 \(i=k+i'\)，则 \(t=T+u\) 且 \(c^{H-1-b}\equiv c^{k+i'-1}\)。保留 \(j=0\) 即得开头的三项公式。
