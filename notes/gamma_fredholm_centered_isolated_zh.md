# 哪个高阶差分能改变模 p 的值

沿用[公共子序列](gamma_fredholm_centered_kronecker_zh.md)的 \(v^{(m)},U_{m,p}\)。取 \(B=D_n,\ q=p^e\le2n<pq,\ p\ge5,\ e\ge2,\ A=q/p\)。令 \(m_\pm=(q\pm A)/2\)。则对 \(m_-<m\le n\)，
\[
 U_{m,p}\equiv
 \begin{cases}
 -2q/B,&m=m_+,\\
 0,&m\ne m_+
 \end{cases}
 \pmod p .
\]
这里 \(U_{m,p}\) 表示向量 \(v^{(m)}\) 作用于该组局部 Gamma 对数的值。端点 \(m_-\) 未纳入。

## 差分降到一个周期

记 \(f=f_e\) 为[区间公式](gamma_fredholm_centered_window_zh.md)中在 \(p^e\) 倍数处置零的奇函数，保留同一个 \(\log_p B\)。由向量的二项式表达式，合并 \(j\) 和 \(-j\) 两个系数得
\[
 U_{m,p}\equiv(2/B)\Delta^{2m-1} f(1-m)\pmod p .
\]
先证明
\[
 q^{-1}\Delta^{q-A} f(x)\equiv
 \begin{cases}
 1/2-x/A,& A\mid x,\\
 0,&A\nmid x
 \end{cases}
 \pmod p .
\]

令 \(E\) 为步长 \(A\) 的前向差分，则 \(\Delta^A=E+pD(\Delta)\) 对某个整系数多项式 \(D\) 成立。由于
\[
 f_e-f_{e-1}\equiv x{\bf1}_{A\mid x}\pmod {p^e},
\]
后者除以 \(A\) 后模 \(p\) 的步长 \(A\) 二次差分为零，结合前篇 \(\Delta^{A+A/p}f_{e-1}\equiv0\bmod p^e\)，得 \(\Delta^{2A}f_e\equiv0\bmod p^e\)。又 1-Lipschitz 性给出 \(\Delta^A f_e\equiv0\bmod p^{e-1}\)。直接展开 \((\Delta^A-pD)^{p-1}\)，含一到 \(p-3\) 个 \(pD\) 的项均有至少 \(2A\) 次差分。含 \(p-2\) 个的项有 \(A\) 次差分。最后一项需另估计。

事实上 \(pD=\Delta^A-E=-\sum_{i=1}^{A-1}\binom Ai\Delta^i\)。在 \((pD)^{p-1}\) 的每一项中，令最小的系数赋值为 \(b\ge1\)，对应的指数 \(i\) 满足 \(v_p(i)=e-1-b\)。故总赋值至少为 \((p-1)b+e-1-b\ge e+1\)，这里使用[差分的赋值下界](gamma_fredholm_centered_window_zh.md)。于是
\(\Delta^{q-A}f_e\equiv E^{p-1}f_e\bmod p^{e+1}\)。

若 \(A\nmid x\)，令 \(v_p(x)=s\le e-2\)，在 \(x+At\) 展开对数。次数 \(r\ge p-1\) 的系数赋值至少为 \(s+r(e-1-s)-v_p(r(r-1))\ge e+1\)，低次项被差分消去。若 \(x=Ak\)，则
\[
 f_e(Ak)/A\equiv(1+\log_p B) k^p\bmod p^2
\]
对单位由费马商展开得到，对 \(p\mid k\) 两边都为零模 \(p^2\)。用 \(\Delta^{p-1}k^p=p!(k+(p-1)/2)\) 和 Wilson 定理得到上式。

## 余下的中心差分

令 \(m=m_-+r,\ r\ge1\)。在降阶后的公式上还需取 \(2r-1\) 阶差分，区间从 \(-m_-+1-r\) 到 \(-m_-+r\)。当 \(r<A\) 时，唯一的 \(A\) 倍数是 \(-m_-\)，它恰使 \(1/2-x/A\) 为零模 \(p\)。当 \(r=A\) 时，新增右端点贡献 \(-1\)。当 \(r>A\) 时，余下的阶数至少为 \(2A\)，而降阶后函数的步长 \(A\) 二次差分为零模 \(p\)。这就证明了所述唯一性。
