# 对称乘积在素数幂附近的局部跳变

取[对称整数指数乘积](gamma_fredholm_centered_zh.md)中的 \(D,w_j,m_j\)。对 \(5\le p\le 2n\) 令 \(q=p^e\le 2n<p^{e+1},\ A=q/p\)。用[局部 Gamma 规则](gamma_polynomial_local_zh.md)定义
\[
 X_{n,p}=\sum_{j=1}^n m_j\big(F_p(1-j/D)-F_p(1+j/D)\big).
\]
则 \(X_{n,p}\) 为 \(p\) 进整数，且
\[
 X_{n,p}\equiv {\bf1}_{\,q\le2n<q+A}\pmod p .
\]
这是对选定局部规则的计算。尚未证明这种规则来自普通周期的几何比较。

## 化为求导

定义整数上的奇函数
\[
 f(t)=
 \begin{cases}
 t(1-\log_p(t/D)),&q\nmid t,\\
 0,&q\mid t .
 \end{cases}
\]
取 \(\log_p p=0\)。对 \(q\mid j\)，两个 Morita 对数均属于 \(p\mathbb Z_p\)。其余项用 [Diamond 展开](gamma_fredholm_local_zh.md)，两项之差为 \(2f(j)/D\) 加 \(p\) 进整数环中被 \(p\) 整除的余项。因 \(m_j\) 为整数，故 \(X_{n,p}\) 与 \(f\) 在 \(-n,\ldots,n\) 上的插值多项式的零点导数模 \(p\) 相同。

## 第 q 阶差分

记 \(\Delta f(t)=f(t+1)-f(t)\)。对 \(v_p(i)=s<e\) 有
\[
 f(t+i)-f(t)\equiv i\,{\bf1}_{p^s\mid t}\pmod {p^{s+1}}.
\]
若 \(p^s\mid t\)，两项都可用自变量本身代替。否则展开 \(\log_p(1+i/t)\)，线性部分只剩 \(-i\log_p(t/D)\)，高阶项赋值至少为 \(s+1\)。同理 \(f(t+q)-f(t)\equiv0\bmod p^{e+1}\)。所以 \(f\) 是 1-Lipschitz 的，且
\[
 q^{-1}\Delta^q f(t)\equiv
 \sum_{i=1}^{q-1}(-1)^{q-i}\binom{q-1}{i-1}{\bf1}_{p^{v_p(i)}\mid t}
 \equiv-{\bf1}_{A\mid t}\pmod p .
\]
最后一步中每个带符号的二项式系数都同余于 1，而 \(v_p(i)=s\) 的个数为 \((p-1)p^{e-1-s}\)。记 \(g(t)={\bf1}_{A\mid t}\)。因 \(\Delta^A g\equiv0\bmod p\)，所有 \(k\ge q+A\) 的差分均被 \(p^{e+1}\) 整除。

## 恢复导数

令 \(P\) 为从 \(-n\) 开始的 Newton 插值，截到次数 \(q+A-1\)。对所有整数 \(t\ge-n\) 有 \(P(t)\equiv f(t)\bmod p^{e+1}\)。写 \(P(t)=\sum b_k\binom tk\)。则 \(b_k=\Delta^kP(0)\)，故 \(k\ge q\) 时 \(q\mid b_k\)。对 \(1\le k<q\) 有 \(v_p(b_k)\ge\lfloor\log_p k\rfloor\)。后者可由 1-Lipschitz 性直接归纳。若 \(p^a\le k<p^{a+1}\)，在 \(\Delta^{k-p^a}((1+\Delta)^{p^a}-1)f\) 中，左式被 \(p^a\) 整除，展开后第 \(i<p^a\) 项的系数赋值为 \(a-v_p(i)\)，其差分阶 \(k-p^a+i\ge i\)，由归纳得证。

比较 \(P'(0)\) 与 \((P(q)-P(0))/q\)。对 \(1\le k\le q\)，相应项只差乘子 \(\prod_{i=1}^{k-1}(1-q/i)\equiv1\bmod p\)。对 \(q<k<q+A\)，导数项 \(b_k(-1)^{k-1}/k\) 被 \(p\) 整除。于是 \(P'(0)\equiv0\bmod p\)。

实际插值若多出 \(k\ge q+A\) 的项，由 \(k\le2n<pq\)，其零点导数均被 \(p\) 整除。若 \(2n<q+A\)，则少了 \(k=q+r,\ 2n-q<r<A\) 的项。由 Vandermonde 展开，
\[
 q\left.\frac{d}{dt}\binom{t+n}{q+r}\right|_{t=0}\equiv\binom nr\pmod p .
\]
故实际导数同余于 \(\sum_{2n-q<r<A}\binom nr\Delta^r g(-n)\)。写 \(n=(p-1)A/2+u\)，则 \(A/2<u<A\)，且 \(2n-q=2u-A<u\)。模 \(p\) 时 \(\binom nr\equiv\binom ur\) 对 \(r<A\) 成立，而 \(\Delta^r g(-n)\) 在 \(r<u\) 时为 0，在 \(r=u\) 时为 1。仅留下 1，证毕。
