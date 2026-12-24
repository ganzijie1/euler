# 同一非负整值权重的反向构造

给定 \(x=2^\ell,\ N=4x\)，任意整数 \(a,b\)，\(b>0,\ \log\max(1,|a|,b)=O(x)\)。存在次数至多 \(N+4\) 的整值多项式 \(P\)，满足
\[
 1\le P(n)\le e^{O(x)}\quad(0\le n\le N),\qquad
 P\notin\operatorname{im}\mathcal D,\qquad
 \frac{S(-P',3P)}{S(P,0)}=\frac ab .
\]
结合[分级下界](gamma_cubic_bessel_graded_zh.md)，主项 \(4x\) 在这些条件下是最优的。注意 \(a/b\) 是输入，本构造对任意目标均有效。

## 保留非零余项

记 \(\mathcal L(P)=bS(-P',3P)-aS(P,0)\)。对二次以下整数多项式 \(T\)，此为二进整数。取 \(H=2^{N\ell}\)，在 \(0,\ldots,H\) 的三维盒内按 \(\mathcal L(T)\bmod 2^{3N\ell}\) 分类。两个同类点之差给出非零 \(T\)，有
\[
 v_2(\mathcal L(T))\ge 3N\ell .
\]
令 \(D\) 为 \((N-2)!\) 的奇数部分。按[奇素数商格](gamma_cubic_bessel_sharp_zh.md)的单列版本，存在整值多项式 \(P_1=T/D+\mathcal D W\)，次数至多 \(N\)。将 \(W\) 的二项式坐标取整并减去对应的核，余下 \(W\) 的二项式坐标至多 \(1/2\) 的绝对值。因 \(H/D\le e^{O(x)}\)，\(P_1,P_1'\) 在节点上均至多指数大。导数可由有限算子 \(\log(1+\Delta)\) 或直接对二项式求导估计。

置 \(z=\mathcal L(P_1)/(x^3w_N)\)。实绝对值至多 \(e^{O(x)}\)。其奇分母整除 \(\operatorname{lcm}(1,\ldots,N)\)，因为整值多项式 \(P_1\) 的导数在整数点的分母也整除该最小公倍数，且 \(w_n/w_N\) 无奇分母。用
\[
 \frac{\mathcal L(\mathcal D W)}{x^3w_N}
 = b W'(N+1)+(a-3bH_N)W(N+1)
\]
及 \(N!W\in\mathbb Z[t]\)，可知 \(z\) 的二进分母至多 \(2^{O(x)}\)。因此在 \(P_1\) 上加 \(\mathcal D[-z(t-N-1)/b]\) 后清分母，得到 \(\mathcal L(P_2)=0\)，余项仍非零，节点值至多指数大。

## 用严格正的核向量调整符号

在 \(t=1,\ldots,N+1\) 指定 \(V(t)=-65^{t-1}\)。取插值多项式
\[
 V_0(t)=-\sum_{j=0}^N64^j\binom{t-1}{j}.
\]
令 \(V=V_0+c\binom{t-1}{N+1}\)。附加项在上述节点为零，而基多项式在 \(N+1\) 处的导数为 \(1/(N+1)\)。故可选唯一有理数 \(c\) 使
\[
 bV'(N+1)+(a-3bH_N)V(N+1)=0 .
\]
其分母整除 \(b\operatorname{lcm}(1,\ldots,N)\)。于是 \(P_3=\mathcal D V\) 在节点上严格为正。事实上 \(P_3(0)=x^3\)，对于 \(1\le n\le N\)，有
\[
 P_3(n)=65^{n-1}(65x^3-n^3)>0.
\]
乘以上述正公共分母得到整值多项式。取其适当的正整数倍加到 \(P_2\) 上即可，倍数至多为指数大。此操作不改变余项和 \(\mathcal L=0\)，完成构造。
