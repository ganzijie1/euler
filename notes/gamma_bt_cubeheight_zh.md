# 窗口固定而权重超过任意固定指数

令 \(f_j(n)=G((2^j n)^{-2})\)，\(0\le j<r\)。存在仅依赖于 \(r\) 的正常数 \(c_r,D_r\)，使所有充分大的整数 \(n\) 满足
\[
 0<\max|a_j|\le \exp(c_r(\log n)^2/\log\log n)
 \quad\Longrightarrow\quad
 \left|\sum_j a_j f_j(n)\right|
 \ge \exp(-D_r(\log n)^2/\log\log n)
\]
对整向量成立。

取[消失阶估计](gamma_bt_cubecontact_zh.md)中的 \(h\ge2,\ M=O_r(h)\)。形式展开系数 \(g_{j,k}\) 取到 \(k\le M+h+2\) 为止。它们可同时乘一个正整数 \(D\) 清分母，且
\[
 \log D,\quad \log(1+\max|Dg_{j,k}|)=O_r(h\log h).
\]
例如令 \(m=M+h+2\)，可取 \(D=2^{rm}((m+1)!)^2\)，由伯努利数递推得 \((k+1)!B_k\) 是整数，且 \(|B_k|\ll k!\)。

在负次项约束的 \(rh\) 行中选可逆的 \(rh\) 列作主元。逐个非主元列，用克拉默法构造整数核基（在有理数域上成基），行列式界给出所有 \(Q\) 的系数至多 \(\exp(O_r(h^2\log h))\)。再乘 \(D\) 使 \(P_j\) 也为整系数，仍满足这一界。

对 \(Q\) 中每个 \(X^k\)，把 \(f_j\) 截断到 \(k+h\) 阶。由 Binet 积分中 \(1/(1+t(2^jn)^{-2})\) 的有限几何展开，余项受下一非零项控制。乘以 \(n^k\) 后绝对值至多 \((m!)O(1)n^{-h-1}\)。由负次项消失，存在常数 \(C_r\ge1\) 使
\[
 \max_j |Q(n)f_j(n)-P_j(n)|\le e^{C_r h^2\log h} n^{-h-1},\qquad
 |Q(n)|\le e^{C_r h^2\log h}n^M .
\]
取 \(h=\lfloor \log n/(4C_r\log\log n)\rfloor\)，则前式至多 \(n^{-3h/4}\)。当 \(\max|a_j|\le n^{h/2}\) 时，取在 \(n\) 处满足 \(\sum a_jP_j(n)\ne0\) 的一行，利用整性即得结论。

## 回到 \(u_d\)

取 \(n=2^d\)，按[固定窗口公式](gamma_bt_cubepade_zh.md)换元。对固定 \(L\)，存在 \(c,D>0\)，使非零整数权重 \(\max_{0\le j\le L}|b_j|\le e^{cd^2/\log d}\) 满足
\[
 \left|\sum_{j=0}^L b_j(u_{d+j}-U)\right|\ge e^{-Dd^2/\log d}.
\]
反过来令 \(s=\max\{j:b_j\ne0\}\)，\(M_*=2^{d+s+1}\)。对 \(M_*/2<p<M_*\)，有
\[
 p\sum_j b_j u_{d+j}\equiv-\tfrac43 (d+s)b_s\pmod p.
\]
因此该有理组合的分母对数至少为 \((1/2-o(1))M_*\)，因为右端的分子对数为 \(o(M_*)\)。两式合用，在权重总和非零时，用总和归一化所得到的有理逼近，其最简分母乘以对 \(U\) 的绝对误差趋于无穷。固定素数处的逼近精度无法抵消这一整段大素数的贡献。
