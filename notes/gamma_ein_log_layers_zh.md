# 从指数积分的小值分离出对数曲线上的多阶导数

沿用[接触阶笔记](gamma_ein_log_contact_zh.md)。设 \(P(w,V)\) 是非零整数多项式，次数分别至多 \(m,s\)，其中 \(s=x^{\beta+o(1)},\,0<\beta<1\)，且
\(\log\|P\|_1+m\log(2x)=o(x)\)。设对固定 \(\lambda>0\) 有
\[
 \sup_{|w/x-1|\le1/2}|P(w,T(w))|\le e^{-\lambda x+o(x)}.
\]
则若 \(\gamma\) 有理，必有
\[
 \liminf_{x\to\infty}\frac{(m+1)(s+1)\log s}{x}
 \ \ge\ \sum_{j\ge0}(\lambda-j/2)_+ .
\]
下文 \(x\) 只沿满足假设的序列取值。此为研究推导，尚待复核。

## 解析分离

写 \(w=xe^z\)，记 \(R=T(w)-\gamma-z\)，
\(Q_j(z)=[v^j]P(xe^z,\gamma+z+v)\)。每个固定圆盘上所有 \(Q_j\) 的模长至多 \(e^{o(x)}\)。在 \(|e^z-1|<1/2\) 包含零的连通分支中，分部积分给出
\[
 R=(k+1)e^{-xe^z}(xe^z)^{-1}(1+O(1/x)).
\]
因此 \(x^{-1}\log|R|=-\Re e^z+o(1)\)，在闭子圆盘上一致。

在任一子列上再取子列，使 \(0\le j\le 2\lambda+2\) 的各个 \(x^{-1}\log\sup_{|z|\le1}|Q_j|\) 有极限 \(-b_j\)，允许负无穷。换成任何固定有内点的闭圆盘，极限相同。确实，在同心的更大固定圆盘上用三圆定理，外半径趋于无穷使内圆的权趋于 1，再用包含关系换中心。此论证也适用于负无穷。

若在某个 \(1/2<a<3/2\) 有 \(\min_j(b_j+ja)<\lambda\)，稍微改变 \(a\) 即可使极小指标唯一。在 \(\log a\) 附近取足够小的固定圆盘，令该指标的 \(Q_j\) 在盘内取最大模。此处该项 \(Q_jR^j\) 指数级大于所有其余项，也大于假定的总和上界。未列出的大下标由 \(|R|\le e^{-x/2+o(x)}\) 控制，故不可能抵消。这给出 \(b_j+j/2\ge\lambda\)。因此对每个固定 \(j<2\lambda\)，全部固定闭圆盘上
\[
 |Q_j|\le \exp(-(\lambda-j/2)x+o(x)).
\]

## 多个消失阶的合计

若 \(\gamma\) 有理，前篇分母论证用于每个整系数多项式 \([v^j]P(w,V+v)\)，给出
\[
 \operatorname{ord}_0 Q_j\ge(\lambda-j/2-o(1))x/\log s.
\]
写 \(P=\sum_{i\in I}w^i p_i(V)\)，每个 \(p_i\ne0\)，\(h=|I|\)。令 \(f_i=x^ie^{iz}p_i(\gamma+z)\)，指数中的 \(i\) 为整数下标。函数
\(S_l=\sum_{i\in I}i^l f_i\)
等于 \((d/dz-\partial_V)^l\) 作用于 \(P(xe^z,V)\) 后沿 \(V=\gamma+z\) 取值，其中 \(d/dz\) 表示沿曲线总导数。等价地，
\[
 S_l=\sum_{j=0}^l(-1)^j\binom lj j! Q_j^{(l-j)}.
\]
故对固定 \(l<2\lambda\) 有相同下界 \((\lambda-l/2-o(1))x/\log s\)。

由不同指数线性独立，\(f_i\) 的 Wronskian 非零，提出指数后是次数至多 \(hs\) 的多项式。列换为 \(S_0,\ldots,S_{h-1}\) 只乘非零 Vandermonde 行列式。特别地 \(\operatorname{ord}S_0\le hs+h-1\)，故 \(h\to\infty\)。若左端待证比值沿子列有界，则 \(h\le m+1=O(x/(s\log s))=o(x/\log s)\)。每列在 Wronskian 中最多损失 \(h-1\) 阶。把全部固定 \(l<2\lambda\) 列的贡献加起来即得所述结论。

