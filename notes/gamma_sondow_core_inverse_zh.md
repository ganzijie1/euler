# 二项式中段矩阵的逆矩阵估计

沿用[中段记号](gamma_sondow_bulk_ratio_zh.md)。设 \(X,Y\) 都有 \(r=O(n/\log n)\) 个严格递增整数，各 \(x_i\) 在 \([2n+3,2n+3+4r]\) 内。各 \(y_j-x_i\) 在 \([\delta n,D-\delta n]\) 内，\(D=2n-L\)。记 \(T_{ij}=\binom{D}{y_j-x_i}\)。则一致地
\[
 |(T^{-1})_{ji}|\le \binom D{y_j-x_1}^{-1}\exp(o(n)).
\]
以下为待复核的推导。

## 从单列替换到插值

令 \(d=x_r-x_1\)，\(b=y-x_1\)，记
\[
 F(y)=\sum_i (T^{-1})_{ji}\binom D{y-x_i}.
\]
此值是用 \(y\) 替换第 \(j\) 列后的带符号行列式比值。在 \(D/3\le b\le 2D/3\) 的所有整数上，[中段单列比较](gamma_sondow_bulk_ratio_zh.md)给出
\[
 |F(y)|\le e^{o(n)}\binom D b/\binom D{y_j-x_1}.
\]
确实，升序匹配的总移动距离为 \(O(n)\)，每步提取范德蒙德比值后误差对数为 \(O_\delta(r/n)\)。范德蒙德总比值至多 \((4n)^{r-1}2^{r-1}/(r-1)!\)，重复列时左边为零。连续位置公式的二项式上标由 \(D+r-1\) 换成 \(D\) 只改变 \(e^{O_\delta(r)}\) 因子。

## 恢复系数

令 \(v_s=(T^{-1})_{ji}\binom D{y_j-x_1}\) 当 \(s=x_i-x_1\)，其余 \(0\le s\le d\) 置零。记下降阶乘为 \(x^{\underline s}\)，则
\[
 P(b)=\sum_{s=0}^d v_s
 \frac{b^{\underline s}(D+d-b)^{\underline{d-s}}}{D^d}
 =\frac{F(y)\binom D{y_j-x_1}}{\binom{D+d}b}
 \frac{(D+d)!}{D!D^d}.
\]
在上述整数区间内 \(|P|\le e^{o(n)}\)。取 \(d+1\) 个等间距整数节点，步长至少 \(D/(4d)\)，由拉格朗日插值在 \(0\le b\le d\) 仍有相同上界。事实上权重绝对值和至多 \((4d)^d 2^d/d!=e^{O(d)}\)。\(d=0\) 时无需插值。

因此 \(0\le b\le d\) 的整数上
\[
 \left|\sum_s v_s\binom D{b-s}\right|
 \le e^{o(n)}\binom{D+d}b\le e^{o(n)}.
\]
最后乘 \((1+t)^{-D}\) 取前 \(d+1\) 个系数恢复 \(v_s\)，所用系数绝对值至多 \(\binom{D+d}d=e^{o(n)}\)，得证。

