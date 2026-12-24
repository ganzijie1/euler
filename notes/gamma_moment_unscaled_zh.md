# 原始尺度的分母下界仅余对数级例外

固定素数 \(p\ge11\)。记 \(D_n=\operatorname{den}Y_n\) 为[原始正交逼近](gamma_moment_block_error_zh.md)的最简分母。则在 \([N,2N]\) 内除 \(O_p(\log N(\log\log N)^2)\) 个下标外，
\[
 v_p(D_n)=\frac{2p-1}{p(p-1)}n+O_p(\log N\log\log N).
\]
这给出与[密度一的阶乘界](gamma_moment_block_density_zh.md)不同的估计，分母主项改为指数级，同时把可能不满足该下界的下标缩减到对数级。

## 取矩

写 \(n=pa+s,\ 0\le s<p\)。使用[整块插值](gamma_moment_interpolate_zh.md)的 \(C_j\)，令
\[
 T_a=\ell_0(P_{2n})/a!,\qquad Q_l(X)=C_{-l}(X)/X^{\underline l}.
\]
当 \(a\) 很大时，取 \(L=\lceil\log_p(2N)\rceil,\ J=\lceil\log_p L\rceil,\ M=\lceil1000pLJ\rceil\)。有
\[
 T_a=\sum_{l=0}^{M-1}\frac{Q_l(a)}{a-l}
   +\sum_{j\ge1} C_j(a)(a+1)^{\overline{j-1}}
   +O_v(2cM-L),\qquad c=1/(3(p-1)).
\]

先只用矩 \(m_k\) 中的 \((k-1)!\) 部分，\(k=a+j>0\)。正下标项如式，负下标因除尽 \(X^{\underline l}\) 而得到简单极点。尾部 \(M\le l<a\) 赋值至少为 \(2cl-L\)。常数项贡献的赋值为 \(v_p(2d_n/a!)\)，其中 \(d_n=((2n-1)!!)^2\)，也是线性增长。对 \(k\ge1\) 的另外两个阶乘项，用 Legendre 公式得
\[
 v_p(C_{k-a}(a)(2k-1)!/a!)
 \ge 2c(a-k)+(2k-a)/(p-1)-O_p(L).
\]
当 \(k\) 小时这一粗界不够，改用 \(C_{k-a}(a)=a^{\underline{a-k}}Q_{a-k}(a)\)，则下界为 \(2c(a-k)+k/(p-1)-O_p(L)\)。当 \(k\ge a\) 第一界已经足够。由此所有修正的赋值均至少为 \(2ca-O_p(L)\)。

## 差商估计

在模 \(p\) 类 \(X=b+pZ\) 上，正下标级数关于 \(Z\) 收敛，因为
\[
 v(C_j(X)(X+1)^{\overline{j-1}})\ge-2cj+\lfloor(j-1)/p\rfloor .
\]
这利用了连续 \(j-1\) 个因子中至少有相应数量的因子在该盘上被 \(p\) 整除。因此在同类整数节点上，关于 \(X\) 的 \(r\) 阶差商赋值至少 \(-r-2\)。

各负下标项拆为简单极点和 Gauss 范数不超过 1 的正则项，极点系数为
\[
 Q_l(l)=P_{2pl+2s}(0)/l!,\qquad
 W_l=v_p(Q_l(l))=v_p(d_{pl+s})-v_p(l!).
\]
若 \(l=l_0+up^b,\ 0\le l_0<p^b,\ u>0\)，则 \(W_l>W_{l_0}\)。因为新增的奇数中有 \(up^b\) 个 \(p\) 的倍数，平方使赋值至少增加 \(2up^b\)。而 \(v_p(l!/l_0!)\le up^b/(p-1)\)，由数位和公式得到。

现在沿用[差商下包络](gamma_moment_poles_zh.md)，取 \(h=\lceil\log_p M\rceil\)。若同一模 \(p^h\) 类内有 \(4h+5\) 个不同的 \(a_i\) 使 \(v_p(T_{a_i})\ge 2cM-L\)，则截断函数在前 \(r+1\) 个节点上的差商赋值至少为 \(2cM-L-rL>0\)，这里 \(2h\le r\le4h+4\)，且 \(h\sim J\)。

每个极点差商的赋值为 \(W_l-\sum_{i=0}^r v_p(a_i-l)\)。当 \(b=v_p(a_0-l)<h\)，能达到最小值的下标只有 \(l=a_0\bmod p^b\)，否则换为该下标使 \(W_l\) 严格下降且各距离赋值不减。故普通斜率中每个至多一条候选直线。特殊项 \(b\ge h\) 至多一个，每步下降至少 \(h\)。于是可取 \(r\) 使最小赋值唯一。用 \(l=a_0\bmod p^2\) 比较，该最小值至多为 \(O_p(1)-2(r+1)<-r-2\)，正则项无法抵消。矛盾。

按类求和得 \(O_p(Mh)\) 个例外。其余下标 \(-L-2\le v_p(T_a)<2cM-L\)。原分母的赋值为 \(v_p(d_n)=2n/(p-1)+O_p(L)\)，分子的赋值为 \(v_p(a!)+v_p(T_a)\)，相减得结论。
