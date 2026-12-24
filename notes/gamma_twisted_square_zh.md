# Gamma 平移及其平方的偶阶导数判据

这份研究稿采用 [Fradin–Bendahi 所引用的 OpenAI 结果](https://arxiv.org/html/2612.20550v1#S1)，即
\(\zeta(2),\zeta(3),\zeta(5),\ldots\) 在 \(K=\overline{\mathbb Q}\) 上代数独立。以下推导以此为前提。

令 \(q\in K\)，\(F(z)=e^{qz}\Gamma(1+z)\)。考察两组数
\[
 (F^{(2j)}(0))_{j\ge1},\qquad ((F^2)^{(2j)}(0))_{j\ge1}.
\]
则两组各自在 K 上代数相关，当且仅当 \(q=\gamma\)。因此，欧拉常数无理性等价于每个有理 q 下至少有一组代数独立。这里“各自”只涉及组内关系。

## 反射公式

记 \(T=\zeta(2),\ \delta=q-\gamma\)。令
\[
 A(z)=\left(\frac{F(z)+F(-z)}2\right)^2,\qquad
 R(z)=F(z)F(-z)=\frac{\pi z}{\sin(\pi z)},\qquad
 B(z)=\frac{F(z)^2+F(-z)^2}2=2A(z)-R(z).
\]
记 \(A_j,B_j\) 是相应的 \(z^{2j}\) 系数。第一组的前 N 项和 \(A_1,\ldots,A_N\) 之间有可逆三角多项式变换，因为平方前常数为 1。第二组只需除以阶乘。设
\[
 R(z)=1+\sum_{j\ge1}c_j T^j z^{2j}.
\]
所有 \(c_j\in\mathbb Q_{>0}\)，由 \(\log R=\sum_{j\ge1}\zeta(2j)z^{2j}/j\) 得到。

## 两组关系的交集

当 \(\delta\ne0\)，写
\[
 J(z)=\delta z-\sum_{j\ge2}\frac{\zeta(2j-1)}{2j-1}z^{2j-1},
 \qquad A=R\cosh^2 J .
\]
于是 \(A_1=T+\delta^2\)。对 \(j\ge2\)，\(A_j\) 中的最高奇指标是 \(\zeta(2j-1)\)，其系数为 \(-2\delta/(2j-1)\)。依次恢复各个奇数 ζ 值可知
\[
 \operatorname{trdeg}_K K(T,A_1,\ldots,A_N)\ge N,
\]
因为添入 \(\delta\) 为代数扩张，且所得域包含 N 个已假设代数独立的数。

若两组各有关系，取 N 足够大。在 \(K[t,X_1,\ldots,X_N]\) 中，代入 \(t=T,X_j=A_j\) 的核为高度至多 1 的素理想。选取两组各自的非零不可约关系 P 和 Q。由于
\[
 P(X),\qquad Q(2X_j-c_jt^j:1\le j\le N)
\]
均为不可约多项式且属于此核，它们相差非零常数倍。于是右边关于 t 的偏导为零。先对 t 求导再换元 \(Y_j=2X_j-c_jt^j\)，得
\[
 \sum_{j=1}^N j c_j t^{j-1}\,\partial_j Q(Y)=0.
\]
逐项比较 t 的幂可知所有偏导都为零，矛盾。

若 \(\delta=0\)，则 \(J=O(z^3)\)，于是 \(A\) 和 B 在四阶以内均与 R 相同。故两组分别存在关系 \(A_2=c_2 A_1^2,\ B_2=c_2 B_1^2\)，这里 \(c_2=7/10\)。
