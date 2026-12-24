# 多个指数积分的混合同余判据

固定互异正整数 \(b_i\) 及非零有理数 \(c_i,\ i=1,\ldots,r\)。令
\[
 C=\sum_i c_i\ne0,\qquad \sum_i c_i\log b_i=0,
 \qquad G_c=\sum_i c_i E_1(b_i).
\]
例如 \(b=(2,4),c=(2,-1)\)。设 \(D=N!\)，A 为 D 去掉所有整除 \(\prod b_i\) 的素数幂后的部分，故 \(\log A=\log D+O(N)\)。取
\[
 T_i=\sum_{j=0}^{N-1}j!(-b_i)^{-j}\pmod A .
\]
若 \(\gamma\) 有理，对任意固定 \(\sigma\ge r/(r+1)\)，每个非零整数向量 \((u,v_i,w)\) 满足
\[
 v_i\equiv uT_i\bmod A,\qquad \|(u,v_i,w)\|_\infty\le D^\sigma
\]
时，都有
\[
 |w+\sum_i c_i e^{-b_i}v_i/b_i-G_c u|\ge D^{r-(r+1)\sigma-o(1)}.
\]
对于 \(\sigma>r/(r+1)\)，体积估计给出匹配上界。若将 \(G_c\) 换成 \(\sum_i c_i\operatorname{Ein}(b_i)-C a\)，固定 \(a\in\mathbb Q\)，结论无条件成立。

## 多列插值

固定 \(\tau>\sigma,\ J=\lceil\tau N\rceil,\ B=J-N\)，\(K=2J+rB-\lceil N/\sqrt{\log N}\rceil\)。取次数不超过 J 的多项式 \(q,p_i,t\)。用[两端构造](gamma_cm_dickmanpairmixedtwo_zh.md)和[三列构造](gamma_cm_dickmanpairmixednecessary_zh.md)中的记号，要求
\[
 p_i-q\widehat F_i=O(x^B),\qquad
 L_x=x t+\sum_i c_i e^{-b_i x}p_i/b_i
      -xq\sum_i c_i(\operatorname{Ein}(b_i x)-a)=O(x^K).
\]
在 \(B<0\) 时每个 \(p_i\) 被唯一确定，另有 \(-B-1\) 个负次方程。在 \(B\ge0\) 时有 \(B+1\) 个额外自由系数。阶乘基中清分母后的整数系数高度至多 \(e^{O(N)}\)。抽屉原理得到高度 \(\exp(o(N\log N))\) 的非零解。q 必非零。否则 \(B<0\) 时只剩 t，\(B\ge0\) 时 \(p_i\) 次数至多 B，在次数 \(J+2,\ldots,K-1\) 上求导值得到 \(\sum_i(-b_i)^l Q_i(l)=0\)，其中 \(Q_i\) 次数至多 B。连续零点超过 \(r(B+1)\) 个，故由线性递推所有 \(Q_i\) 恒零，推出全部 \(p_i,t\) 为零。

## 行列式及整除

提升算子为
\[
 \mathcal D(q,p_i,t)=(\theta q+q,\theta p_i-b_i x(p_i-q),\theta t+t-C q).
\]
满足 \(L_x(\mathcal D R)=\theta L_x(R)\)。前 \(r+2\) 行行列式非零，因为它对应下列解析函数的 Wronski 行列式
\[
 xq,\quad e^{-b_i x}p_i-b_i x q E_1(b_i x),\quad x(t-Cq\log x).
\]
第一项与最后一项因 \(C\ne0\) 而独立，中间项按指数衰减率分离，形式余项因阶乘发散均有首项。零点替换 t 列后得消失阶至少 \(K-1\)，无穷远作形式减列给出次数至多 \(2J+rB+O_r(1)\)。故可在 \(o(N)\) 阶内取得 \(r+2\) 条在 1 处独立的行。

乘 \(J!(\prod b_i)^J\) 后多项式系数整。\(B<0\) 时形式余项在好素数处有 \(J!(-B)!\) 因子，再乘 \(\binom NJ\) 即得 A 因子。\(B\ge0\) 时每个自由项都带 \(J!/j!\) 因子，\(j\le B\)，故本来就含 A。迭代与在 1 处取值保留这些因子。由此得到满足全部同余的独立整数行，高度 \(D^{\tau+o(1)}\)，实线性形式绝对值至多 \(D^{r-(r+1)\tau+o(1)}\)。

加入待测行取非零行列式，所有 \(v_i\) 列均能通过减列提出 A 因子，故绝对值至少 \(A^r\)。实端沿替换后的末列展开，来自待测行以外的贡献至多 \(D^{r+\sigma-\tau+o(1)}\)。于是待测行的线性形式至少为 \(D^{r-(r+1)\tau-o(1)}\)，令 \(\tau\downarrow\sigma\) 即证。

