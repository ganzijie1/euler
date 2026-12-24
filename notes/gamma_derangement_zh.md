# 欧拉常数生成函数的左导数与错排数

取[积分坐标](gamma_ein_integral_high_zh.md)的 \(p_j,q_j\)。令
\[
 U(z)=\sum_{j\ge0}(p_j-\gamma q_j)z^j/j!,
 \qquad D_k=k!\sum_{l=0}^k(-1)^l/l! .
\]
\(D_k\) 为错排数。对全部 \(k\ge0\)，有
\[
 U^{(k)}(1^-)=\sum_{j=k}^\infty\frac{p_j-\gamma q_j}{(j-k)!}
 =2D_k k!-eD_k^2.
\]
特别地 \(U(1^-)=2-e,\ U'(1^-)=0,\ U''(1^-)=4-e\)。若将 \(\gamma\) 换成任意其他实数，生成函数在 \(1^-\) 发散。

## 两块积分

由[紧区间修正](gamma_gompertz_gamma_spectrum_zh.md)及 [Gompertz 矩的积分](gamma_gompertz_hankel_zh.md)，对 \(0\le z\le1\) 有
\[
 eU(z)=\left(\int_{[0,\infty)^2}-\int_{[-1,0]^2}\right)
 \exp(-x-y-(1-z)xy)\,dx\,dy .
\]
正象限上先对 \(y\) 积分展开，给出
\(\int_0^\infty e^{-x}x^j/(1+x)^{j+1}\,dx=R_j/j!\)。负方块换元为 \((-x,-y)\) 即给出 \(eT_j/j!\)。

对 \(z\) 求 \(k\) 次导数后，允许用 \((xy)^k e^{-x-y}\) 支配。两块上都可先分别作非负级数求和。取 \(z=1\)，得到
\[
 eU^{(k)}(1^-)=(k!)^2-\left(\int_0^1 x^k e^x dx\right)^2.
\]
由分部积分，括号内为 \((-1)^k(eD_k-k!)\)，代入即得结论。另一方面
\(\sum q_j z^j/j!=\exp(z/(1-z))/(1-z)\)，故修正常数唯一。

[数值检查](verify_gamma_derangement.py)用递推给出的前 1025 项计算 \(k=0,\ldots,9\) 的部分和。前两阶与端点公式的差分别约为 \(9.49\cdot10^{-28},1.00\cdot10^{-24}\)。
