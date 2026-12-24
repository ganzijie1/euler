# 有理加权后只保留一个有理数的对数

取[移位矩阵](gamma_ein_shift_blocks_zh.md)的整数起点 \(a\ge64m\)，无需素数条件。令有理权重由
\[
 \sum_{j=0}^{m-1}w_j(a+j)^{\underline k}=\operatorname{Tr}P^k,
 \qquad 0\le k<m
\]
定义。以 \(R=m^{-1}\sum w_jH_{a+j}\) 记有理部分，则
\[
 \left|R-\frac1m\log(a)_m-\gamma\right|\ll m^2(7\sqrt{m/a})^m .
\]
由首 m 个幂作插值得 \(w^\top(\log P)\mathbf1=\operatorname{Tr}\log P=\log(a)_m\)，最后一步用特征值实根为正且其余成共轭对。

## 控制权重

令 \(\rho=\sqrt{m/a}\)。在未加权二项式基中，P 的对角为 a，上方第 s 条对角线为 \((-1)^s a\)，下方仅第一条非零，元素为 \(1,\ldots,m-1\)。用对角元为 \(\rho^j\) 的矩阵作相似变换，上三角乘 \(\rho^s\)，下三角除以 \(\rho\)。所以每个特征值满足
\[
 |\lambda-a|\le a\rho/(1-\rho)+m/\rho\le(15/7)a\rho .
\]
设 \(W(X)=\sum w_j X^j\)。矩条件等价于
\[
 W(1+t)=(1+t)^{-a}\operatorname{Tr}(e^{tP})+O(t^m).
\]
在 \(|t|=r=2\rho/5\) 上，右侧主项绝对值至多
\(m\exp((15/7)a\rho r+ar^2/(2(1-r)))\le m e^{0.95m}\)。
设 \(b_k=[t^k]W(1+t)\)，则 \(|b_k|\le m e^{0.95m}r^{-k}\)。换回普通幂时，由
\(\binom kj/\binom m{j+1}\le1\) 对 \(j\le k<m\) 成立，故总误差至多
\[
 \frac{\mathrm B(a,m)}m\sum_{k<m}(k+1)|b_k|
 \le m^2 (m/a)^m(e^{0.95}/r)^m.
\]
这里 \(\mathrm B(a,m)=(m-1)!/(a)_m\)。即得结论。

## 算术限制

由于 \(\operatorname{Tr}P^k\) 均为整数，\(k!b_k\) 是整数。用 \(H_{a+j}\) 的 Newton 展开得到
\[
 R=H_a+\frac1m\sum_{k=1}^{m-1}
 \frac{(-1)^{k-1}(k-1)! b_k}{(a+1)_k}.
\]
因此当 \(m<p\le a\) 是素数且 \(p\nmid(a+1)_{m-1}\)，后一段在 p 处整。尤其 \(a/2<p\le a\) 且 \(2p>a+m-1\) 时，\(v_p(R)=-1\)。素数定理给出
\(\log\operatorname{den}(R)\ge (a-m)/2-o(a)\)。这只是有理部分的分母估计，余下对数仍须处理。

[直接数值检查](check_gamma_ein_shift_trace.py)用有理线性方程计算权重。\(a=m=60\) 时误差约为 2.39，说明不能直接把原来小误差的估计用于任意加权。
