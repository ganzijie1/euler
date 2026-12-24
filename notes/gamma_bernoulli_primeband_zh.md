# 消去平方根附近的整段素数对数

取 \(N=\lceil e^{100}m\rceil,\ k=\lceil m/8\rceil\)，令 \(S\) 为 \(\sqrt N<p\le2\sqrt N\) 内的素数，\(s=|S|\)。可以从[奇数整化式](gamma_bernoulli_oddclear_zh.md)中消去 \(S\) 的全部对数，保留奇数节点和线性支撑 \(n\le N\)。误差仍严格为正，至多 \(e^{-1.8m}\)。

## 剩余类系数的最大公约数

固定 \(p\in S\)，令
\[
 R_p(z)=(1-z)^k\prod_{q\in S\setminus\{p\}}(1-z^q)=\sum_i r_i z^i.
\]
把系数按 \(i\bmod p\) 相加，得到 \(p\) 个整数 \(v_j\)，令 \(g_p=\gcd_j v_j\)。则
\[
 g_p\mid p^{\lfloor(k+s-1)/(p-1)\rfloor}.
\]
事实上，在本原 \(p\) 次单位根 \(\zeta\) 处，\(R_p(\zeta)=\sum_j v_j\zeta^j\) 的范数为 \(p^{k+s-1}\)，被 \(g_p^{p-1}\) 整除。

写 \(B=2^{k+s-1}\)，则 \(\sum|v_j|\le B\)。存在整数 \(u_j\)，\(\sum u_jv_j=g_p,\ \sum|u_j|\le2pB+1\)。取任一非零项作模数，将其他 Bézout 系数逐个模该项约减，再用等式确定余下的一个系数。

## 误差

每个 \(j\) 取一个奇数 \(a_j\in[N/2,N/2+2p+2]\) 满足 \(a_j+2j\equiv0\bmod p\)，考察 \(\sum_i r_i\log(a_j+2i)\)。由于 \(\sum_{q\in S}q=o(N)\)，充分大时全部节点小于 \(N\)。在 \(S\) 上赋值即整除指示函数，所以每个 \(q\ne p\) 的系数由因子 \(1-z^q\) 消去，\(p\) 的系数为 \(v_j\)。由 \(k\) 阶差分积分，该式绝对值至多 \(2^{s-1}(k-1)!(4/N)^k\)。按 \(u_j\) 组合后得到 \(V_p\)，其在 \(S\) 上只有系数 \(g_p\)，绝对值小于 \(e^{-12m}\)。

令 \(G=\prod_{p\in S}g_p\)，则
\[
 \log G\le(k+s)\sum_{p\in S}\log p/(p-1)
 \le (\log2/8+o(1))m.
\]
将原式乘 \(G\)，并减去 \(\sum_{p\in S}(G/g_p)b_pV_p\)。由[原系数上界](gamma_bernoulli_logmove_zh.md)修正绝对值至多 \(G e^{-5m}\)，保留严格正性。需要注意，这个证明只控制整数最大公约数和 Bézout 系数，直接取圆分域中逆元的各个共轭不保证同样的高度。
