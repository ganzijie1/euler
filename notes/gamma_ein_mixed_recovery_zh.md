# 用混合矩精确恢复值与平移的代价

沿用[Gamma 平均](gamma_ein_gamma_mean_zh.md)中的 \(x=n\) 及随机变量 \(Z\)。固定 \(0<\beta<1\)，取 \(s\asymp x^\beta\) 为奇数，\(D=(m+1)(s+1)\)，假定 \(D\log s\sim\lambda x\)，其中 \(\lambda>0\) 固定。置
\[
 \Phi(y)=\mathbb E(Z/x)^y=x^{-y}\Gamma(x+y)/\Gamma(x),\qquad
 f(z)=P(xe^z,c+z),\quad \partial=d/dz .
\]
对任意固定实数 \(h\)，有唯一次数小于 \(D\) 的实多项式 \(R_h\) 满足
\[
 \mathbb E[(R_h(\partial) f)(\log(Z/x))]=P(x,c+h)
\]
对所有次数至多 \((m,s)\) 的实多项式 \(P\) 成立。记 \(\|R\|_x=\sum |[y^l]R|x^l\)。则
\[
 \log\|R_0\|_x=o(x),\qquad
 \log\|R_h\|_x=(1+o(1))D\log s\quad(h\ne0).
\]
当 \(h=h_x\) 有界非零且 \(\log|h|=o(x)\) 时第二式也成立。

## 插值与上界

对 \(e^{iz}z^j\) 作矩计算，得到等价条件
\[
 \Phi(y)R_h(y)\equiv e^{h(y-i)}\pmod{(y-i)^{s+1}},\qquad 0\le i\le m .
\]
这里 \(i\) 为整数，模表示泰勒系数匹配。Hermite 插值给出存在唯一性。在 \(|y|\le 4D\) 上有 \(|\log\Phi(y)|=O((D+D^2)/x)=o(x)\)，由 Gamma 函数的 Stirling 展开可得，也可由 \(\psi(x)=\log x+O(1/x)\) 及 \(\psi'(x+y)=\sum_{l\ge0}(x+y+l)^{-2}=O(1/x)\) 积分得到。

设 \(L(y)=\prod_{i=0}^m(y-i)^{s+1}\)。当 \(h=0\) 时所有节点共享同一解析函数 \(1/\Phi\)。在 \(|y|\le D\) 上，由插值余项
\[
 1/\Phi(y)-R_0(y)=\frac{1}{2\pi\mathrm i}
 \int_{|\zeta|=4D}\frac{L(y)}{L(\zeta)}
 \frac{d\zeta}{(\zeta-y)\Phi(\zeta)}
\]
得 \(\sup|R_0|\le e^{o(x)}\)。再用柯西估计，\(\log\|R_0\|_x\le o(x)+D\log(x/D)+\log D=o(x)\)。常数项为 1。

一般情形把 \(R_h/L\) 分解为各节点主部之和。节点 \(i\) 处的主部系数来自
\[
 \frac{e^{h(y-i)}}{\Phi(y)\prod_{j\ne i}(y-j)^{s+1}}.
\]
在 \(|y-i|=1/2\) 上，分母中的乘积绝对值至少 \((2^{-m}i!(m-i)!)^{s+1}\)。乘回 \(L(y)/(y-i)^a\) 并在 \(|y|\le m\) 估计，可得每项至多 \(e^{O(D)+o(x)}\)，因为 \(m^m/(i!(m-i)!)\le(2e)^m\)，且 \(s\log m=o(x)\)。于是
\[
 \log\|R_h\|_x\le D\log(x/m)+o(x)=D\log s+o(x).
\]
## 平移下界

取 \(1/L(y)=\sum A_{ij}(y-i)^{-j}\) 的部分分式。由[垂直平移系数](gamma_ein_log_contact_zh.md)的符号证明，
\[
 \left|\frac{1}{2\pi\mathrm i}\int_{|y|=D}
           \frac{R_h(y)\Phi(y)}{L(y)}\,dy\right|
 =\left|\sum_{i,j}A_{ij}\frac{h^{j-1}}{(j-1)!}\right|
 \ge |h|\,A_{0,2}\ge |h|\,(m!)^{-(s+1)} .
\]
最后一步使用节点 0 处 \(\prod_{l=1}^m(1-y/l)^{-s-1}\) 的第 \(s-1\) 项系数至少为 1。另一方面该积分至多 \(D\|R_h\|_x e^{o(x)}(D-m)^{-D}\)。由此
\[
 \log\|R_h\|_x\ge D\log(D-m)-(s+1)\log(m!)+\log|h|-o(x)
 =D\log s+\log|h|-o(x).
\]
这个下界也适用于次数更高的任何精确算子。若 \(h=H_{x-1}-\log x-\gamma\)，则 \(h\sim-1/(2x)\)，仍付出整个首项代价。

## 首个算术系数

插值在 0 处直接要求
\[
 R_h'(0)=h+\log x-\psi(x)=h+\log x+\gamma-H_{x-1}.
\]
对上节的 \(h\) 它恰好为零。若 \(s\ge2\)，还要求 \(R_h''(0)=R_h'(0)^2-\psi'(x)\)。取该 \(h\) 时二阶导数为 \(\sum_{a=1}^{x-1}a^{-2}-\pi^2/6\)。即使平均偏差被精确吸收入一阶，二阶仍含超越常数。上述算子在实数上存在，并没有给出有理系数的恢复。

