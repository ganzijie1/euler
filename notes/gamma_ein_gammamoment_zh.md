# Gamma 分布下对数截断的最简分母与误差

在[矩替换](gamma_ein_mellinbalance_zh.md)取 \(M_n(s)=n^{-s}(n)_s^2,\ b=m=n\)，直接在正实轴研究所得有限和
\[
 A_n=H_{n-1}+H_n+\sum_{k=1}^n\binom nk\frac{(-1)^k(n)_k}{k n^k}.
\]
这里为上升阶乘。若 \(D_n\) 是 \(A_n\) 的最简分母，则对全部充分大的 n 有
\[
 \log D_n=n\log n+O(n\log n/\log\log n).
\]

## 分母

上界来自 \(D_n\mid n^n\operatorname{lcm}(1,\ldots,n)\)。设 \(p^h\Vert n,\ p^h\log(p^h)>4\log(2n)\)。对于 \(1\le i<n\)，倒数第 \(i+1\) 项与末项之比为
\[
 (-1)^i\binom ni\frac{n}{n-i}\frac{n^i}{\prod_{j=1}^i(2n-j)} .
\]
前两因子的乘积在 p 处未必为整数。若 \(i<p^h\)，有 \(v_p(n-i)=v_p(i)<h\)，分母连乘的赋值为 \(v_p(i!)<hi\)，故比值的赋值严格为正。
若 \(i\ge p^h\)，连乘的赋值至多 \(i/(p-1)+\log_p(2n)\)，且 \(v_p(n-i)\le\log_p n\)。因 \(h(p-1)\ge2\) 且 \(hi>4\log_p(2n)\)，同样成立。
末项的赋值为 \(v_p((n)_n)-(n+1)h\)，由同一估计严格低于调和数的赋值下界 \(-\log_p n\)。于是
\[
 v_p(D_n)=(n+1)h-v_p((n)_n).
\]
未计入的素数幂都不超过 \(O(\log n/\log\log n)\)，其对数和由 Chebyshev 估计为 \(O(\log n/\log\log n)\)。且 \(\sum_{p\mid n}v_p((n)_n)\log p=O(n\log\log n)\)，见前文。加总即得。

## 误差

取 \(Y\sim\Gamma(n,\mathrm{rate}=n)\)，即密度为 \(n^n y^{n-1}e^{-ny}/\Gamma(n)\)。由 \(\mathbb E\log Y=H_{n-1}-\gamma-\log n\) 及对数的积分余项，
\[
 A_n-\gamma-\log n=\mathbb E\int_1^Y(1-t)^n\,dt/t.
\]
写 \(r=(3+\sqrt5)/2,\ f(y)=1-y+\log(y|1-y|)\)。则
\[
 A_n-\gamma-\log n\sim
 \frac{(-1)^n (r-1)}{nr^2\sqrt{-f''(r)}} e^{nf(r)} .
\]
确实，在 \(y>1\) 的紧区间上，内积分等于
\((-1)^n(y-1)^{n+1}(1+O(1/n))/(ny)\)，由 \(t=1+(y-1)u\) 得出。两侧全局绝对值均至多 \(|1-y|^{n+1}/((n+1)\min(y,1))\)。乘密度后由 Stirling 公式得到指数相位 f，端点用两次幂保留可积权。两区间各自的唯一极大点为 \(1/r,r\)，相位值分别约为 \(-0.8256,-0.1744\)。于 r 使用高斯积分得到公式。

对 \(n=2^h\)，令 \(C_h=(h+1)A_n-hA_{2n}\)，则 \(C_h-\gamma\sim (h+1)(A_n-\gamma)>0\)。因 \(v_2((n)_n)=n-1\)，\(A_{2n}\) 的二进分母指数比 \(A_n\) 大于 n，故充分大 h 时 \(C_h\) 的最简分母的二进指数为
\((2n+1)(h+1)-(2n-1)-v_2(h)\)。清分母后误差趋于正无穷。

[核算脚本](check_gamma_ein_gammamoment.py)对 \(2\le n\le320\) 及 511、512、1024、2048 做了 307 次符合条件的素数赋值检查，全部相符。误差除以预测主项在 511、512、2048 分别约为 0.998727、0.998729、0.999682。
