# 特定截断阶数下每个节点的分母

固定三角形权重参数 \(h\)。存在趋于无穷的整数序列 \(m\)，使对所有 \(2m\le n\le4m\)，都有
\[
 \log\operatorname{den}(T_{h,m}(n))\ge(2-o(1))m\log\log m.
\]
同一下界适用于[消掉对数的构造](gamma_bernoulli_trianglelog_zh.md)在主节点改为 \(n\)、远处节点截到 \(l=m-\lfloor\sqrt m\rfloor\) 后得到的单个有理数，远处节点选取时需将下界从 \(4m\) 提到 \(8m\)。

## 参数与末项

取正整数 \(y\to\infty\)，设
\[
 m=\operatorname{lcm}(1,\ldots,y)^{\lceil 8\log y\rceil}.
\]
则 \(\log m\sim 8y\log y\)。对每个 \(p\le y,\ p\nmid h\)，有 \((p-1)\mid m\) 且 \(p^{v_p(m)}\ge2^{8\log y}>y^5\)。由[逆系数估计](gamma_bernoulli_inverseval_zh.md)和 \(W_h(0)=h^2\)，得 \(v_p(a_{h,m})=-2m/(p-1)\)。

对所有 \(m<n\le C_hm\)，\(v_p(U_k(n))=O_h(\log m/\log p)\)。故距末项 \(j>y^3\) 的项不可能达到末项的赋值，因为系数部分赋值至少增加 \(2j/(p-1)\)。若 \(1\le j\le y^3\)，则
\[
 \frac{U_{m-j}(n)}{U_m(n)}
 =\frac{\prod_{i=m-j+1}^{m}(n^2-i^2)}
 {\prod_{i=1}^{2j}(2m-i)}.
\]
分母的赋值恰为 \(v_p((2j)!)<2j/(p-1)\)，分子是整数。故末项在每个节点都唯一最低，给出
\[
 v_p(T_{h,m}(n))=-2m/(p-1)+O_h(\log m/\log p).
\]
对数消元时，其余节点截断的赋值至少高出 \(2\lfloor\sqrt m\rfloor/(p-1)-O_h(\log m/\log p)>0\)，而主节点系数 \(1/h^2\) 是单位。主误差仍严格不为零，由 \(n/m\in[2,4]\) 和其他节点至少为 \(8m\) 得到指数间隔。

## 素数求和

加总 \(p\le y,\ p\nmid h\) 后，分母对数至少为
\[
 2m\log y-O_h(m+y\log m).
\]
因 \(\log y\sim\log\log m\)，结论成立。该序列的增长很快，本估计没有覆盖全部阶数。
