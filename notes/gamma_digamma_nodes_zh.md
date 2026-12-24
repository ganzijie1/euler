# 任意整数行节点的调和数行列式

取不同非负整数 \(x_0<\cdots<x_n\)。记
\[
 D(z)=\det(H_{x_i+j}-z)_{0\le i,j\le n},\qquad
 V=\prod_{0\le i<k\le n}(x_k-x_i).
\]
则
\[
 D(z)=(-1)^n\frac{V\prod_{j=0}^{n-1}j!}
 {\prod_{i=0}^n\prod_{j=1}^n(x_i+j)}
 (T-z),\quad
 T=\sum_{i=0}^n\frac{\prod_{j=1}^n(x_i+j)}{\prod_{k\ne i}(x_i-x_k)}H_{x_i}.
\]
更有
\[
 2H_n\le T\le H_n+H_{x_n}.
\]
故对 \(n\ge1\) 取 \(z=\gamma\) 时行列式非零，但去掉有理系数后留下的误差随 \(n\) 增大。

## 证明

列从右向左取相邻差，除第一列外变为 \(1/(x_i+j)\)。将首列替换成全 1 列，Cauchy 行列式取一个参数趋于无穷即得前因子。对 \(T\) 公式中的权重 \(w_i\)，有
\[
 \sum_i\frac{w_i}{t+x_i}=\frac{\prod_{j=1}^n(t-j)}{\prod_i(t+x_i)} .
\]
在无穷远读出 \(\sum w_i=1\)，在 \(1,\ldots,n\) 代入说明消去了全部差分列。于是首列的线性泛函为 \(T-z\)。

由调和数级数表示，
\[
 T=H_n+\sum_{t>n}\left(\frac1t-\frac{\prod_{j=1}^n(t-j)}{\prod_i(t+x_i)}\right)
\]
对每个节点分别递增。在 \(x_i=r+i\) 时，
\[
 T=\Delta^n\!\left(\binom{x+n}{n}H_x\right)_{x=r}
   =H_n+H_{n+r}.
\]
第二等式可用 Leibniz 差分求出。具体地将 \(H_x\) 换成 \(H_{x+n}\) 不影响差分，因为乘积之差为次数小于 \(n\) 的多项式。对
\(\Delta^n(\Gamma(x+n+1+u)/\Gamma(x+1))=
 \prod_{j=1}^n(u+j)\Gamma(x+n+1+u)/\Gamma(x+n+1)\)
在 \(u=0\) 求导，除以 \(n!\)，消去两边的 \(-\gamma\) 即得。最后分别用 \(i\) 和 \(x_n-n+i\) 夹住所有节点。
