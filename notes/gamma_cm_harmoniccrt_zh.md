# 同时指定剩余类时的最优实数代价

对有限个不同素数 q，给定整数 \(u_q,v_q\ge1\)。记
\[
 D=\prod_q q^{\min(u_q,v_q)},\qquad s=\max_q(v_q q^{u_q})\le a^{1/3},
 \qquad a=2^{\lfloor\log_2(N/16)\rfloor}.
\]
在每个模 \(q^{u_q}\) 的剩余类上，任意指定权重总和模 \(q^{v_q}\) 的值，要求其和为 \(B\bmod q^{v_q}\)。给定整数 B,T。则对充分大的 N，可用整数 \(P=\sum_{j=1}^N w_jx^j\) 满足上述条件、质量 B、对数和为零、调和数和 T，且
\[
 \|P\|\ll |T-B\gamma|+\frac{1+|B|\log N}{N^2}+\frac{D}{N^4}.
\]
这里常数与指定的剩余类数据及阶数无关。

## 转成 Taylor 剩余类

按[局部测度](gamma_cm_harmonicmeasures_zh.md)中的中国剩余方法取一个整数多项式 A，质量为 B，在各处实现目标。对每个 q 允许给 A 加入理想 \(I_q=(q^{v_q},x^{q^{u_q}}-1)\) 中的任意多项式。按正阶 Taylor 系数依次处理。当第 l 阶之前的系数都已经匹配时，可以给该处的目标多项式加入 \(q^{v_q}(x-1)^l\) 与 \((x^{q^{u_q}}-1)(x-1)^{l-1}\) 的整数线性组合。前面的系数不受影响，新的第 l 个系数可改动任意 \(q^{\min(u_q,v_q)}\) 的倍数。中国剩余定理给出的允许值恰为一个模 D 的类。到第 s 阶为止就够了，因为
\((1-x)^{s+1}\in(q^{v_q},x^{q^{u_q}}-1)\)。
A 的大小不再进入实数估计。

## 同时构造实解与整数初始数据

令 \(a=2^r\)，写 \(P=Bx^a+(1-F_2)Q+E,\ Q(1)=Br\)，E 初始为零。以[正多项式构造](gamma_cm_harmonicpositive_zh.md)的改进版为起点，取 \(\epsilon=0\)，仅做实系数降次并乘 B。此时 \(\|P\|\ll |B|\log N/N^2\)。

按 \(l=1,\ldots,s\) 处理，假定 Q 在 1 到 \(l-1\) 阶的 Taylor 系数都是整数。记 P 当前第 l 阶系数为 z，取满足指定同余的最近整数 t，有 \(|t-z|\le D\)。令 \(d_l=2^l-1\)。对 Q 的第 l 阶系数 y，\(z+d_l y\) 是整数，因为其余项仅涉及已固定的低阶整数数据。

在 E 中加入
\[
 \sum_{g=3}^{l+1}c_g(1-F_g)[x^{b_l}(x-1)^l],\qquad b_l=\lfloor a/(l+2)\rfloor .
\]
可以选 \(0\le c_g<d_l\)，使 \(z+d_l y+\sum c_g(1-g^l)\equiv t\bmod d_l\)。这是因为 \(1-g^l,\ 2\le g\le l+1\) 的最大公因数为一。随后给 Q 加上 \(\lambda Y_l\)，其中
\[
 m_l=\lfloor a/(l+2)\rfloor,\quad
 Y_l=x^a(x-1)^l\left(\frac{1-T_{m_l}(2x-1)}{2m_l^2(1-x)}\right)^{l+2},
 \quad
 \lambda=\frac{z+\sum c_g(1-g^l)-t}{d_l}.
\]
于是 P 的第 l 个 Taylor 系数为 t，Q 的对应系数 \(y+\lambda\) 为整数。后续所有修正都保持这两个条件。

## 代价

有 \(|\lambda|\le D+(l+1)^{l+1}\)。由正弦公式，
\[
 \int_0^1 |Y_l|\,dx/x\le
 \int_0^1 t^l\min(1,(m_l^2 t)^{-l-2})dt\le2m_l^{-2l-2}.
\]
于是各次代价总和为 \(O((D+1)/a^4)\)。例如用 \(m_l^{-1}\le2(l+2)/a\)，所得两组上界的相邻项之比均为 \(O((l+3)^3/a^2)=o(1)\)。E 部分从二阶开始，全部支撑在 \(2a\) 以内，因为 \((l+1)l\le a\)。各层贡献至多
\(2l\,2^l l!\, b_l^{-l-1}\)，用 \(b_l^{-1}\le2(l+2)/a\) 求和为 \(O(a^{-3})\)。

把 Q 在 1 的前 s 阶整数展开除以 \(x^a\)，截断到同一阶并再乘 \(x^a\)，即得到整数初始解。随后由[步长证明](gamma_cm_harmonicflat_zh.md)调节到 T。实解用 \(x^a(1-x)^{s+1}\) 调节 T，代价与所需改变量之比有统一上界，见[实解估计](gamma_cm_harmonicuniform_zh.md)。最后由[统一取整](gamma_cm_harmonicround_zh.md)完成。

## 最大代价的下界

可以通过给余数 0、1 分配权重，在保持总质量的同时任意指定 \(P'(1)\bmod D\)。当 \(D\ge2\) 时可令 \(|P'(1)|\ge\lfloor D/2\rfloor\)。Markov 不等式给出 \(|P'(1)|\ll N^4\|P\|\)，故最坏情形有 \(D/N^4\) 量级的必要代价。对 \(B\ne0\) 结合[范数下界](gamma_cm_harmonicnorm_zh.md)，上式在最坏数据下精确到常数倍。

取 \(L=\lfloor(2-\epsilon)\log N\rfloor\)，对所有 \(q\le L\) 的素数令 \(u_q=v_q=\lfloor\log_q L\rfloor\)。则 \(D=N^{2-\epsilon+o(1)}\)，前文任意局部测度的同时指定可在 \(O(|T-B\gamma|+(1+|B|\log N)/N^2)\) 下完成。若把 \(2-\epsilon\) 改成 \(2+\epsilon\)，当 B 固定非零且假设 \(T=B\gamma\) 时，最坏情形已不能保持这个量级。

