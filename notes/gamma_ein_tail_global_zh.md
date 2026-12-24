# 末端联合格的公共分母

固定 \(d\ge2\)，记 \(K<L\)，以[末端列](gamma_ein_tail_joint_zh.md) \(B_{L-K},\ldots,B_L\) 的整数张成为 \(\Lambda_{K,L}\)。令 \(B\) 是使 \(B^{-1}\mathbb Z^d\subseteq\Lambda_{K,L}\) 的最大正整数。对充分大 \(K\)，一致于所有 \(L>K\) 有
\[
 \log B=\log K!+O_d(K).
\]
当 \(d=1\) 时下界仍成立，单独一个坐标的分母还可能受 \(L\) 的大素因子影响。

## 共同的下界

[多阶圆盘证明](gamma_ein_tail_vector_width_zh.md)中的常数可以作如下统一。对任意原始 \(p\) 进向量 \(u\)，有
\[
 \max_{0\le i\le K}|u\cdot B_{L-i}|_p\ge p^{K/p}(K+p)^{-C_d}.
\]
事实上低阶插值及换元仅用固定整数的分母。\(r=p^{-1/p}\ge1/2\)，故局部逆元估计中的 \(r^{-1}\) 一致有界。估计尾部时只须用 \(\sup_{i\ge0} i^a p^{-i/p}\le C_a p^a\)。这些就是证明中所有需要追踪的常数。

末 \(d\) 列对 \(p>d\) 已生成包含 \(\mathbb Z_p^d\) 的模。对有限个 \(p\le d\) 由上述不等式在 \(K\) 大时也有同一结论。因此 \(B\) 有定义，且
\[
 \log B\ge\sum_{p\le K}(K\log p/p-C_d\log(K+p)-\log p)
 =K\log K-O_d(K).
\]
最后一步可用 \(v_p(K!)=\sum_{a\ge1}\lfloor K/p^a\rfloor\) 和素数定理。
## 与总阶数无关的上界

对每个素数 \(p\) 取区间 \([L-K,L]\) 内赋值最大的整数 \(m\)。用本原线性泛函 \((x_1,\ldots,x_d)\mapsto x_1-mx_2\) 测试。第 \(j\) 列在此泛函下变为
\[
 \sum_{i=j}^L (-1)^{i-1}\frac{i-m}{i^2}
 [t^{i-j}]\left(\frac{e^t-1}t\right)^j .
\]
\(i=m\) 的项消失。其余项有 \(v_p(i)\le\lfloor\log_p K\rfloor\)，因为 \(p^{v_p(i)}\mid i-m\)。系数提取中各项的分母为若干 \((r+1)!\) 之积，其中 \(r\) 的总和为 \(i-j\le K\)。由 \(v_p((r+1)!)\le r/(p-1)\)，且 \(r+1\le K+1\)，得到
\[
 v_p(B)\le\left\lfloor\frac K{p-1}\right\rfloor+2\lfloor\log_p K\rfloor,\quad
 p>K+1\ \Rightarrow\ v_p(B)=0.
\]
这里用到了 \(B^{-1}(1,0,\ldots,0)\) 可行。求和即得上界。此论证也单独控制了固定第二坐标为零时，第一坐标可能拥有的最大分母。


