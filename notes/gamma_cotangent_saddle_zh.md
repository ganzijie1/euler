# 尺度数按截断阶同比增长时的偏差变号

沿用[非负积分核](gamma_cotangent_extra_zh.md)的 \(N,J\)，取 \(L/J\to\lambda>1\)，连续尺度 \(1,\ldots,L\)。取
\[
 R(t)=c\,t^J\Big/\prod_{i=1}^L(t+i^2)
     =\sum_{i=1}^L\frac{w_i i}{t+i^2}
\]
其中 \(c\) 选到 \(\sum w_i=1\)。未归一化时 \(c=1\) 给出有理权重，且权重和为 \(t^{-1/2}R(t)/\pi\) 的正积分，故所需 \(c\) 为正有理数。这时
\[
 \sum w_i T(N,i)-\gamma\longrightarrow \log(\pi y_\lambda)-2\gamma,\qquad
 y_\lambda\arctan(\lambda/y_\lambda)=1.
\]

## 集中位置

令 \(t=J^2 y^2\)。归一化前 \(y\) 的密度正比于
\[
 \exp(J f_J(y)),\qquad
 f_J(y)=2\log y-\frac1J\sum_{i=1}^L\log(y^2+(i/J)^2).
\]
在正实轴紧区间上一致趋于 \(f(y)=2\log y-\int_0^\lambda\log(y^2+s^2)\,ds\)。其导数为 \(2(1/y-\arctan(\lambda/y))\)。函数 \(y\arctan(\lambda/y)\) 严格递增，端点为 0 和 \(\lambda\)，故有唯一最大点 \(y_\lambda\)。

对小 \(y\)，有 \(f_J(y)\le2\log y+O_\lambda(1)\)，由 \(\sum_{i\le L}\log(i/J)=O_\lambda(J)\) 得到。大 \(y\) 时 \(f_J(y)\le-2(L/J-1)\log y\)。因此两端即使乘以 \(1+|\log y|\) 也可压到比最大点邻域指数小。得到 \(\mathbb E\log y\to\log y_\lambda\)。代入 \(\sum w_i\log i=\log J+\mathbb E\log y\) 及 \(H_N=\log(2J)+\gamma+o(1)\) 即得结论。

## 变号

当 \(\lambda\) 从 1 增加到无穷，\(y_\lambda\) 从无穷严格降至 \(2/\pi\)。极限偏差严格从正变负，分界为
\[
 y_*=\frac{e^{2\gamma}}\pi,\qquad \lambda_*=y_*\tan(1/y_*).
\]
这个比例本身含有待研究常数。即使在分界实现收敛，输出仍为有理数、\(\log(2\pi)\) 与有理数对数的有理线性组合。

[精确权重与实数球检验](../check_gamma_cotangent_saddle.py)给出分界 \(\lambda_*\approx1.53968982493\)。16 组参数逐个核对消项恒等式。取 \(J=96\)，当 \(L/J=1.25,1.5,2\) 时，带符号误差约为 \(0.29208,0.03916,-0.15247\)。
