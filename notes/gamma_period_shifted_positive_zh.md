# 调和移位整数基中的正积分与分母

设 \(a,b\) 互素，\(b>0,\ \delta=a-b\gamma>0\)。以下推导待独立复核。存在整数 \(u_j,v_j\) 满足 \(\sum u_j=b,\ \sum v_j=a\)，且
\[
 \sum_{j=0}^N (u_j(\log t-H_j)+v_j)t^j/j!>0\quad(t>0),\qquad
 N\ll1+\log(1+b)+\log^+(1/\delta)+(b\delta)^{-1/2}.
\]
这是[一致范数界](gamma_period_shifted_uniform_zh.md)和[普通基正性](gamma_period_log_positive_zh.md)的结合。

## 取整前的余量

沿用普通基正性中的素数 \(p\)，下标区间改记为 \([l,h]\)，\(l=\lfloor p/10\rfloor,h=l+p-1\)，\(S=p^{-1}\sum_{j=l}^h z^j,\ W=p^{-1}\sum_{j=l}^h e_j\)。取 \(K\) 为不超过 \(10^{-5}p\) 的最大偶数。对 \(2\le k<K\)，取 \(m_k=\lfloor p/(10k)\rfloor,\ J=\lfloor p/2\rfloor,\ L=\lfloor p/10\rfloor\)，
\[
 T_k=\frac{z^J(1+z+\cdots+z^{L-1})}{L}
 \left(\frac{1-z^{m_k}}{m_k}\right)^k .
\]
均从 \(y^k=(1-z)^k\) 开始，首项系数一。对应的阶乘基函数绝对值逐点不超过 \(pL^{-1}(2/m_k)^k W\)，因为每个幂基系数的绝对值不超过 \((2/m_k)^k/L\)。

构造模 \(y^K\) 具有整数系数的两个多项式
\[
 B_0=bS+\sum b_k T_k,\qquad
 C_0\equiv aS+\sum (q b_k+\eta_k)T_k-B_0\log z,\qquad q=a/b.
\]
开始两项由 \(S\) 的整性自动满足。在第 \(k\) 项先取 \(b_k\) 的小数部分使 \(B_0\) 的该项为整数。然后允许改变 \(b_k\) 的整数部分，因 \(q\) 既约，可在 \(|b_k|\le b/2\) 内使 \(C_0\) 的该项在加 \(\eta_k\) 前距离整数至多 \(1/(2b)\)。这一步利用 \(\log z\) 的常数项为零。于是可取 \(|\eta_k|\le1/(2b)\)。

令
\[
 S_*=\delta S+\sum(\eta_k+(q-\gamma)b_k)T_k .
\]
对应的函数 \(W_*\) 满足 \(W_*\ge(\delta-O((1/b+\delta)p^{-2}))W\)，因为 \(\sum_{2\le k<K}(2/m_k)^k\ll p^{-2}\)。当 \(p\) 大于足够大的常数乘 \((b\delta)^{-1/2}+1\) 时，\(W_*\ge\delta W/2\)。

## 移位基的逐点正性

取 \(U=z^J[z^{-J}B_0]_{<K}\)，按 \(y\) 截断，故是整数多项式。由 \(B_0\) 的系数绝对值和至多 \(2b\)，有
\[
 \sum |u_j|\le 2b K2^K\binom{2p}K.
\]
当 \(b\le e^{0.0001p}\) 时至多为 \(e^{0.0004p}\)，且 \(U\) 的支撑在 \([0.49p,0.51p]\)。沿用[普通基逐点投影](gamma_period_log_positive_zh.md)的 \(R_j\)，取辅助实多项式
\[
 V_0=W_*-\sum u_j e_j(R_j-H_j).
\]
其系数多项式模 \(y^K\) 为 \(S_*-(\log z-\gamma)U\equiv C_0\)。因此仍可用支撑 \([l,h]\) 的整数多项式代表前 \(K\) 项，余项按 \(z^j y^K\) 向上取整。取整前后总计的负贡献不超过
\((e^{-0.001p}+p\,0.05^K)W\)。只要 \(\delta\ge e^{-10^{-5}p}\) 并满足上一节大小条件，便得到严格正性。由 \(U(1)=b,\ C_0(1)=a\)，目标整数精确保留。按 Bertrand 定理选择素数即得结论。

## 用目标差值本身细分，去掉反平方根项

还可直接得到
\[
 N\ll 1+\log(1+b)+\log^+(1/\delta).
\]
这一版本不要求 \(a,b\) 互素，允许 \(b\) 为负整数（右边用 \(|b|\)）。若 \(b=0\) 取正整数常数即可。保持 \(B_0\) 和 \(S\) 的形式，改用
\[
 C_0\equiv aS+\sum_{k\ge2}(\gamma b_k+\eta_k)T_k-B_0\log z,\qquad
 S_*=\delta S+\sum_{k\ge2}\eta_k T_k .
\]
第 \(k\) 步先定 \(b_k\) 的小数部分，取代表在 \([-1/2,1/2]\)。此时加 \(b\) 的整数倍 \(mb\) 保持 \(B_0\) 第 \(k\) 项为整数，而 \(C_0\) 相应系数模一改变 \(-m\delta\)。先将未修正的系数减去最近整数，再除以 \(\delta\) 取最近整数作为 \(m\)，故可使
\[
 |\eta_k|\le\delta/2,\qquad |b_k|\le1/2+|b|(1/(2\delta)+1/2).
\]
于是 \(W_*\ge \delta(1-O(p^{-2}))W\)。令 \(p\) 大于足够大的常数乘所述对数界，仍有投影和取整所需的高度余量，其余证明相同。

若 \(0<\delta<1\)，由[积分系数下界](gamma_period_integer_log_gap_zh.md)作用于普通基系数 \(v_j-u_j H_j\) 和 \(u_j\)，得移位基最小次数也满足
\[
 1+N_*(a,b)\asymp1+\log(|b|/\delta).
\]
正性假设对这里的步长 \(\delta\) 很关键。若 \(\delta=0\)，加 \(mb\) 完全不能改变剩余。
