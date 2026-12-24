# 贝塞尔逆函数的共同分母

用[收敛半径](gamma_quantum_mirror_zh.md)中的 W、Z。令 \(V=W\) 或 Z，\(v_n=[z^{n+1}]V(z)\)。对每个 \(p\ge5\) 和整数 \(n=pa+t,\ 0\le t<p\)，有
\[
 p^{3a}a!\,v_n\in\mathbb Z_p,\qquad
 p^{3a}a!\,v_n\equiv
 \begin{cases}
 (-2)^a v_t&V=W,\\
 (2(t+1))^a v_t&V=Z
 \end{cases}\pmod p .
\]
特别地，令 \(D_N\) 为 \(v_0,\ldots,v_N\) 的分母最小公倍数，则
\[
 v_p(D_N)=3\lfloor N/p\rfloor+v_p(\lfloor N/p\rfloor!)\quad(p\ge5).
\]

## 证明

先证对 \(j=pa+t\) 有 \(v_p(g_j)\ge-3a\)，且 \(a\ge1\) 时只有 \(j=p\) 取等号。I 的第 j 项分母赋值为 \(2a+2v_p(a!)\)，S 多出至多 \(1+\lfloor\log_p a\rfloor\)。当 \(a\ge2\) 时
\[
 2v_p(a!)+1+\lfloor\log_p a\rfloor<a .
\]
确实 \(2v_p(a!)\le(a-1)/2\)，对 \(a\ge6\) 有 \(1+\lfloor\log_p a\rfloor<(a+1)/2\)，小下标直接检查。对 \(a=1\)，有
\(p^3[z^{p+t}]S\equiv1/t!^2\bmod p\)，而 \(p^3[z^{p+t}]I\equiv0\)。因此在 \(Ig=2S\) 中按下标递推，得到 \(p^3g_p\equiv2\)，\(p^3 g_{p+t}\equiv0\) 对 \(0<t<p\) 成立。更高下标用同一递推，因每个下标至少 p 的 I 项都严格优于界，保持严格不等式。

现在展开 \(\exp(cg)\)，W 取 \(c=-1\)，Z 取 \(c=n+1\) 并把结果除以 \(n+1\)。对 n 的一个分拆，设下标至少 p 的因子共有 A 个，它们各自下标除以 p 的商之和为 u。下标小于 p 的因子共有 B 个。则 \(A\le u\le a,\ B<p(a-u+1)\)。大因子的重复次数阶乘之积整除 \(a!\)，小因子的相应乘积整除 \(B!\)，并且
\[
 v_p(B!)\le(a-u)+v_p((a-u)!)\le2(a-u).
\]
因此乘 \(p^{3a}a!\) 后至少余下 \(a-u\) 阶赋值。Z 情形在 n 正时已有至少一个 c，故外面除法不会损失。模 p 只留下 u=a 且大因子全为 \(g_p\) 的项。余下小因子恰好对应 t 的分拆，得到所述公式。若 \(t=p-1\) 且 \(a\ge1\)，先将小因子部分写成 \([z^t]\exp(cg)/c\)，这是 c 的 p 整系数多项式，故也可直接代入模 p 的 \(c=0\)。

取 \(t=0\) 得最大分母赋值确实达到。
## Z 的全部素数

对 Z，由[模判别式同余](gamma_quantum_delta_zh.md)，对 p 为 2 或 3，只要 \(\tau(n+1)\) 为 p 单位，就有 \(v_p(v_n)=-2n/(p-1)\)。由 Jacobi 三重积
\[
 \Delta(q)\equiv q\prod_{j\ge1}(1-q^{8j})^3
 \equiv\sum_{m\ge0}q^{(2m+1)^2}\pmod2.
\]
因此 \(v_2(D_N)=2N+O(\sqrt N)\)。由[拉马努金的模 3 同余](https://repository.ias.ac.in/8780/1/390.pdf#page=1)，对 \(3\nmid h\) 有 \(\tau(h^6)\equiv\sigma_1(h^6)\equiv1\bmod3\)，后一式按素数幂分解即可。故 \(v_3(D_N)=N+O(N^{5/6})\)。上界都直接来自缩放整性。

对 \(p\ge5\)，前文公式等于 \(3v_p(N!)-2\sum_{l\ge2}\lfloor N/p^l\rfloor\)。所以
\[
 \log D_N=3\log(N!)-C N+O(N^{5/6}),\qquad
 C=\log2+\frac{\log3}2+2\sum_{p\ge5}\frac{\log p}{p(p-1)}.
\]
对 \(p\le\sqrt N\)，逐个取整及截断素数幂的代价合计 \(O(\sqrt N\log N)\)。更大素数的尾和可用全体整数求和，代价亦为 \(O(\sqrt N\log N)\)。


