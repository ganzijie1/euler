# 素数幂层上的平均递推

设 \(p\) 为奇素数，\(G_h=(\mathbb Z/p^h)^\times\)。取
\[
 T_h(v)=T_{p^h}(2v),\qquad W_h(v)=W_{p^h}(v)
\]
如[倒数尺度](gamma_toeplitz_reciprocal_zh.md)和[权重](gamma_toeplitz_weight_zh.md)所定义，置 \(T_0=W_0=0\)。记 \(E_h\) 为模 \(p^{h-1}\) 固定单位类的全部提升的平均。\(h\ge2\) 时
\[
 E_h W_h=(p+1)W_{h-1}-pW_{h-2},\qquad
 E_h T_h=(p+1)T_{h-1}-pT_{h-2}-(W_{h-1}-pW_{h-2})\log p .
\]

## 证明

取 \(m=p^{h-1}\)。在半区间和式中，\(p\mid a\) 的项给出 \(pW_{h-1}\) 与 \(pT_{h-1}\)。对其余项，提升 \(v\) 时的真分数遍历 \((x+j)/p\)，\(x=\{2va/m\}\)，\(0\le j<p\)。Gauss 倍乘公式给出
\[
 \sum_j g((x+j)/p)=g(x)+(1-2x)\log p,\qquad
 \sum_j\psi((x+j)/p)=\psi(x).
\]
在 \(a\) 的取值范围内，完整的模 \(m\) 周期由奇性消去，留下前半段。再去掉 \(p\mid a\) 的项，得到相应的一阶差 \(W_{h-1}-pW_{h-2}\) 和 \(T_{h-1}-pT_{h-2}\)，以及所列对数项。

## 两个相容平均

置
\[
 w_h=W_h-pW_{h-1},\qquad M_h=T_h-pT_{h-1}+h w_h\log p .
\]
于是 \(E_hw_h=w_{h-1},\ E_hM_h=M_{h-1}\)。由 \(W_h(v)\equiv-v\bmod p^h\)，有
\(w_h(v)\equiv(p-1)v\bmod p^h\)，故即使取固定提升 \(v\in\mathbb Z_p^\times\)，其 \(p\) 进极限也不是零。

在实端单位类 1 上，\(w_h(1)=p-1\)，但
\[
 M_h(1)=\beta_{p^h}-p\beta_{p^{h-1}}
       -p^h\log p+h(p-1)\log p.
\]
扣掉两个显式对数项，有限部分趋向 \((1-p)\gamma\)。特别地，平均相容本身尚未消去增长项。

## 在单位类 1 归一化

对 \(v\in G_h\) 定义 \(A_j(v)={\bf1}_{v\equiv1\bmod p^j}\)，并令
\[
 K_h(v)=1+\sum_{j=2}^h\frac{pA_j(v)-A_{j-1}(v)}{p-1}.
\]
则 \(E_h K_h=K_{h-1}\)，且 \(K_h(1)=h\)。同样 \(p^h A_h\) 相容。于是
\[
 B_h=M_h+\big(p^h A_h-(p-1)K_h\big)\log p
\]
满足 \(E_h B_h=B_{h-1}\)，且 \(B_h(1)\to(1-p)\gamma\)。这是对选定实嵌入的归一化。所得是相容的函数平均，尚未得到带有算术比较的有限维表示。

## 局部端的全部分量

固定 \(p\ge5\)，对 \(v\in\mathbb Z_p^\times\) 在第 \(h\) 层取模 \(q=p^h\)，令
\[
 T_{h,p}(v)=4q\sum_{a=1}^{(q-1)/2} G_p([2va]_q/q),
 \qquad T_{0,p}=0 .
\]
这里方括号为最小非负代表。由 \(G_p(x)+G_p(1-x)=0\) 和
\(\sum_{j=0}^{p-1}G_p((x+j)/p)=G_p(x)\)，有
\[
 E_h T_{h,p}=(p+1)T_{h-1,p}-pT_{h-2,p}.
\]
倍乘式直接来自[Volkenborn 表示](gamma_toeplitz_local_zh.md)和 \(\log_p p=0\)。

对 \(1\le j<q\) 有 \(4qG_p(j/q)\equiv4j(\log_p j-1)\bmod q\)，由普通 Bernoulli 展开可见。右侧作为 \(j\) 的函数模 \(q\) 只依赖于 \(j\bmod q\)。故
\[
 T_{h,p}(v)\equiv vT_{h,p}(1)+(q^2-1)v\log_p v\bmod q .
\]
又由二倍公式和反射关系，\(\beta_{q,p}=T_{h,p}(1)+q(C_p-\log_p2)\)。于是有一致极限
\[
 T_{h,p}(v)-pT_{h-1,p}(v)\longrightarrow
 (1-p)v(B_p^*-\log_p v)
\]
且模 \(p^h\) 已相等。

## 由此得到的表示

记 \(f(v)=v,\ g(v)=v(B_p^*-\log_p v)\)。在 \(v\mapsto uv\) 下，
\[
 f(uv)=u f(v),\qquad g(uv)=u g(v)-u\log_p(u) f(v).
\]
二者线性无关，所得二维表示沿分圆特征拉回后，Sen 算子是具有非零幂零部分的单个 Jordan 块，故由 [Sen 的半单性判据](https://math.stanford.edu/~conrad/252Page/handouts/galoisrep.pdf#page=143) 不满足 Hodge–Tate 条件。整个作用在分圆核上平凡。更换 \(B_p^*\) 只改变了基底，所得抽象表示也没有保留这个常数的数值。

## 实端平均的大小

取 \(2v\equiv1\bmod p^h\) 的相容单位类。由 \(W_h(v)=-(p^h-1)^2/2\)，有 \(w_h(v)\sim -(1-1/p)p^{2h}/2\)。又由[倒数尺度](gamma_toeplitz_reciprocal_zh.md)和[零点展开](gamma_toeplitz_dual_zh.md)，\(T_h(v)=O(p^{2h})\)。此处 \(A_h(v)=0,\ K_h(v)=1\)，故 \(|B_h(v)|\sim(1-1/p)h p^{2h}\log p/2\)。归一化计数测度下 \(\|B_h\|_1\gg_p h p^h\)，不能把这些平均直接当作有限总变差测度的逐层条件期望。
