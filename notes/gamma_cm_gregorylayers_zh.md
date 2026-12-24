# 按分母的每一层递推

设 \(n=N-1=kp+u,\ 0<u<p-k-1,\ p\) 为素数。固定 \(1\le j\le k\)，定义
\[
 m=k-j,\qquad T=n-j(p-1)=mp+u+j.
\]
记 \(H_r=X^a(1-X)^r,\ E=XC(X)=\sum_b d_b H_r(X^b)\)，其中 \(a,b\) 为正整数，\(d_b\) 为整数，\(g(s)=\sum d_b b^s,\ g(k)=0\)。沿用[截断和](gamma_cm_gregorysmall_zh.md)。则
\[
 \boxed{\quad r\ge T\quad\Longrightarrow\quad
 p^j S\equiv
 \begin{cases}
 (-1)^jg(r)/u&r=T,\\
 0&r>T
 \end{cases}\pmod p .\quad}
\]
这里要假设所有下标小于 \(p^2\)，对实际的 \(a_{\max}\le N\) 自动满足。更一般地当 \(r=T-h,\ 0\le h<u\)，且 \(g(r+1),\ldots,g(T)\) 模 \(p\) 全为零时，
\[
 p^j S\equiv
 (-1)^j g(r)\frac{(u-h-1)!}{u!}e_h(1,\ldots,u)\pmod p .
\]

## 将高阶下标平移到第一段

写 \(t=r-mp>j\)，取 \(\widetilde E=\sum_b d_b b^m H_t(X^b)\)。在 \(X=1-z\) 下有
\[
 E(1-z)-z^{mp}\widetilde E(1-z)
 \in p z^r\mathbb Z[z]+z^{r+p}\mathbb Z[z].
\]
这是因为 \((1-(1-z)^b)^{mp}\) 模 \(p\) 的首项为 \(b^mz^{mp}\)，下一项次数至少为 \((m+1)p\)。

设 \(Q=B E(1-z)/(1-z)\)。第一项误差在 \(p^jS\) 中模 \(p\) 为零。事实上非 \(p\) 倍数处所需的 \(B\) 次数至多 \(jp+u-t<(j+1)(p-1)\)，而在 \(p\) 倍数处至多 \(jp-t<j(p-1)\)。用 \(v_p(B_l)\ge-\lfloor l/(p-1)\rfloor\) 即可。第二项误差多出 \(p\) 次，同样消失。

因此可以平移下标，令 \(n'=jp+u\)，以 \(\widetilde E\) 代替 \(E\)。分母 \(i+mp\) 与 \(i\) 在非 \(p\) 倍数处模 \(p\) 相同。在 \(p\) 倍数处，\(\widetilde E\) 的幂矩函数为 \(g(m+s)M_{H_t}(s)\)，故直至 \(j\) 阶的幂矩及第 \(j\) 阶加权对数均消失。由[第二层证明](gamma_cm_gregorymulti_zh.md)，各 \(p\) 倍数位置的分子乘 \(p^{j-1}\) 后均模 \(p\) 为零，除以 \(i/p\) 或 \((i+mp)/p\) 不改变结论。这里当 \(j=1\) 时，若有多个 \(p\) 倍数下标 \(a\)，仍有 \(\sum_{p\mid a}c_a a/p=0\)，因为 \(a<p^2\) 且加权对数和为零。

若 \(t>u+j\)，低阶矩均消失。若 \(t=u+j-h\)，第 \(t\) 阶矩为 \((-1)^tt!g(m+t)\)，而 \(m+t\equiv r\bmod(p-1)\)，两处 \(g\) 模 \(p\) 相同。其后至 \(u+j\) 阶的矩按假设模 \(p\) 为零。代入第二层公式即得。

[精确检验](verify_gamma_cm_gregorylayers.py)检查了 3856 组截断与增量，包括 \(r=T,T+1,T+p\)。脚本对部分参数也检查了超出实际支集要求的形式截断。
## 同一素数的逐层顺序

固定 \(k\)，初值按 \(M(s)=2^{hs}P(2^s)\) 取，\(D=X-2^k,\ P=D[D(1)+(-hD(1)-D'(1))(X-1)]\)。于是 \(M_k=M'(0)=0\)。修正用
\(g(s)=3^k-2^k+(1-3^k)2^s+(2^k-1)3^s\)，使 \(g(0)=g(k)=0\)。处理 \(2<u<p-k-1\) 的各素数，依 \(T=n-j(p-1)\) 递增，一直到 \(\delta N,\ \delta<1/3\)。同一个 \(p\) 按 \(j=k,k-1,\ldots\) 依次出现。每次将 \(p^jS\) 调为 0 模 \(p\)。初步的可整性由首层公式或上次同余保证。若 \(g(T)\equiv0\)，退至多两步，按[多区间办法](gamma_cm_gregorymulti_zh.md)保护已处理的其他素数。若初等对称因子也消失，可在开始时排除该素数，全部排除素数之积为 \(N^{O_k(1)}\)，最后整体乘其 \(k\) 次幂。同一个素数的相邻层相隔 \(p-1\)，回退不影响前层。取奇数 \(a\sim(1/3-\delta)N/2\)，同样有指数小实端和严格分离。

[有理核验](verify_gamma_cm_gregoryorder.py)在 \(N=990,\ k=11\) 从 \(j=11\) 连续处理到 8，每一步都重新检查全部旧同余。

