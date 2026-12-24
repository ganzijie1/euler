# 整数张量的模素数平移

记 \(n=pN+r,\ 0\le r<p\)，\(p\) 为素数。使用[三次与四次张量](gamma_ein_hp_tensor_zh.md)的未缩放整数列。下式对 \(a=3,4\) 均成立，
\[
 X_{a,n}\equiv X_{a,r},\qquad
 Y_{a,n}\equiv Y_{a,r}-
 [aN^{a-1}+(a-1)N^a]X_{a,r}\pmod p.
\]
特别地，
\[
 S_n\equiv S_r,\qquad T_n\equiv T_r+g(N)S_r,\qquad
 g(N)=9N^4+4N^3-12N^2 .
\]

## 逐项证明

用 \(w_j,d_j\) 的整数展开。若 \(p\mid\binom nj\)，则 \(w_jd_j\) 含有至少一份未用于清分母的二项式系数，故模 \(p\) 为零。对其余下标，下降阶乘的赋值等于 \(v_p(j!)\)。其中任何一个因子的赋值都不超过 \(\lfloor\log_p j\rfloor\)，因为连续 \(j\) 个整数含有的各级素数幂倍数至少达到阶乘公式中相应下取整，出现更高幂会使总赋值严格增加。因此 \(j\ge 2p\) 时 \(w_jd_j\) 被 \(p\) 整除，由 \(v_p(j!)>\lfloor\log_p j\rfloor\) 可见。后者在 \(2p\le j<p^2\) 直接成立，若 \(p^b\le j<p^{b+1}\) 且 \(b\ge2\)，则 \(v_p(j!)\ge 1+p+\cdots+p^{b-1}>b\)。

\(j<p\) 的贡献即下标 \(r\) 的列。余下 \(j=p+t,\ 0\le t<p\)。由 \((1+z)^n\equiv(1+z^p)^N(1+z)^r\) 得 \(\binom nj\equiv N\binom rt\)。仅需考虑 \(t\le r,\ p\nmid N\)。此时 \(n-j+1,\ldots,n\) 中仅 \(pN\) 为 \(p\) 的倍数。故
\[
 p d_j\equiv a/N+(a-1),\qquad
 w_j/p\equiv-N^a\binom rt^a t!\pmod p
\]
用到了 \((p-1)!\equiv-1\)。又 \(n-j\equiv r-t\)，故各分量恰好贡献所述额外项。当 \(p\mid N\) 时该项本身已为零。

## 直接约束

每个固定方向 \(bS_n+dT_n\) 在 \(n=p\) 时模 \(p\) 变成
\((b+d)S_0+dT_0\)，因为 \(g(1)=1\)。因此若 \(d\ne0\)，固定方向在所有 \(p\nmid d\) 处都发生非平凡的系数平移。但在下标 \(p\) 取余，所得向量并不自动与下标 0 的最短向量一致。
## 素数幂与连续的系数平移

固定 \(p\ge7\) 与 \(0\le r<p\)。把 \(n=r+pN\) 中的 \(N\) 当成变量。各列都是 \(\mathbb Z_p\) 上系数趋零的整系数幂级数，并且上面两个模 \(p\) 公式是逐系数同余。这里有必要验证逐系数性质，因为一般的整数点取值同余不足以直接求导。

置 \(b=\lfloor j/p\rfloor\)。多项式 \(C_j(N)=\binom{r+pN}j\) 的下降阶乘分子有至少 \(b\) 个因子被 \(p\) 整除，故各系数赋值至少 \(-v_p(b!)\)。于是 \(w_j=j! C_j^a\) 的系数赋值至少
\(b-(a-1)v_p(b!)\)。消去表面极点后
\[
 w_j d_j=p^{-1}\partial_N w_j+(a-1)H_jw_j .
\]
因此在 \(b\ge2\) 时系数赋值至少
\[
 b-3v_p(b!)-1-\lfloor\log_p b\rfloor .
\]
这个数至少为 1 且趋于无穷。对 \(2\le b<p\) 直接可见，对 \(b\ge p\) 用 \(v_p(b!)\le(b-1)/(p-1)\) 即可。乘以 \(l^h\) 或其导数不降低赋值。对非负整数 \(N\)，越界项因 \(C_j^a\) 的重零点而保持为零，故级数确实插值原列。

当 \(j<p\) 时 \(w_jd_j\) 也是 \(n\) 的 \(p\) 整多项式。代 \(n=r+pN\) 后模 \(p\) 只余常数。当 \(j=p+t<2p\) 时 \(C_j\) 为整系数且模 \(p\) 次数至多 1，代入 \(N=0,1\) 给 \(C_j\equiv N\binom rt\)。这也可直接从下降阶乘中提出一个 \(p\) 得到。用上面的求导公式恢复前述平移，得到逐系数同余。

于是对 \(k\ge2\)，\(u\) 为整数，有
\[
 S_{n+p^ku}\equiv S_n,\qquad
 T_{n+p^ku}\equiv T_n+p^{k-1}u\,g'(N)S_n\pmod {p^k}.
\]
特别地 \(g'(1)=24\)，在 \(N\equiv1\bmod p\) 的整片上是单位。若取线性泛函 \(\ell\) 使 \(\ell(S_r)\not\equiv0\bmod p\)，则
\[
 N\mapsto \frac{\ell(T_{r+pN})}{\ell(S_{r+pN})}
\]
把 \(1+p\mathbb Z_p\) 等距双射到其在 1 的值加 \(p\mathbb Z_p\)。两点差商模 \(p\) 恒为 24，故保距。每一步提升时新的一位可唯一指定，故为满射。

