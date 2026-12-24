# 消去对数的正核能达到平方根尺度

令 \(n=2^\ell,\ \log n\le s=o(n),\ m=\lfloor\sqrt{ns}/20\rfloor\)。存在支撑在 \(1,\ldots,2n\) 的有理权重，总和为 1，对数和为零，前 \(m\) 个平方倒数矩为零，满足
\[
 \sum|c_i|\le e^{O(s)},\quad K(t)=\sum c_i/(i^2+t^2)>0\quad(t>0),
 \qquad \gamma-\sum c_i h_i=e^{-\Theta(\sqrt{ns})}.
\]
这里用到[绝对值积分下界](gamma_elliptic_abs_zh.md)。这个构造只优化实端。

## 取点

令 \(a=\lceil 100s^2/n\rceil\)，取
\[
 y_j=s^2+j^2+2aj,\quad k_j=\lfloor ns/\sqrt{y_j}\rfloor,\quad
 x_j=n^2/k_j^2,\qquad 0\le j\le m.
\]
对充分大 \(n\)，\(a=o(s)\)。写 \(s^2x_j=y_j+\epsilon_j\)，则
\[
 0\le\epsilon_j\le 3y_j^{3/2}/(ns)
 \le 12(s^3+j^3)/(ns)\le (a+j)/2.
\]
故节点严格递增。对固定 \(j\)，每个差的相对扰动至多 \(1/(2|i-j|)\)。因此差积的倒数放大至多 \(e^{O(\log n)}\)，分子乘积的相对放大也至多 \(e^{O(\log n)}\)，因 \(\sum\epsilon_i/y_i=O(\log n)\)。

设 \(l_j\) 为 \(x_j\) 上的 Lagrange 基。未扰动时差积至少为
\(\prod_{i\ne j}|i^2-j^2|\ge(m!)^2/2\)，这里用 \(y\) 坐标。分子在零处至多为
\[
 s^2(m!)^2 \prod_{i=1}^m(1+s^2/i^2)
 \exp\left(\sum_{i=1}^m 2ai/(s^2+i^2)\right)
 \le (m!)^2 e^{O(s)} .
\]
第一组乘积取对数后用积分比较，第二组用 \(a(1+\log(m/s))=O(s)\)。于是 \(|l_j(0)|\le e^{O(s)}\)，在 \([0,1]\) 上函数绝对值也满足此界，导数至多多出因子 \(m\)。

## 误差

按[倍增配对](gamma_cm_pair_zh.md)取
\[
 L(f)=\ell f(0)+\sum_{r\ge0}(f(0)-f(4^{-r})),\qquad
 c=e_n+\sum_j L(l_j)(e_{k_j}-e_{2k_j}).
\]
上述估计给出权重上界。由于 \(x_0=1,\ x_j\ge1\)，前文正性证明逐字适用。令 \(u=t^2/n^2\)，该证明还给出
\[
 0<K(t)\ll n^{-2}(\ell+1+\log(2+m+u))
 u^m\prod_{j=0}^m x_j .
\]
这里 \(x_j\le 4m^2/s^2\) 对充分大 \(n\) 成立。代入 Binet 积分，用 \(\log(2+m+u)\le \log(2+m)+u\) 和偶次矩公式，所得上界为
\(\exp(O(\log n))(2m^2/(ns))^{2m}\)，故为 \(e^{-\Omega(m)}\)。另一方向由绝对值积分下界得到。

## 权重分母

设 \(D\) 是各 \(L(l_j)\) 的最小公分母。由矩条件，凡不整除任何 \(k_j\) 的奇素数，在 \(D\) 中的赋值至少是其在 \(Q=\operatorname{lcm}_{r\le m}(4^r-1)\) 中的赋值。被排除的素数只有 \(o(m)\) 个。事实上至多 \(m\sqrt{\log m}\) 的素数有 \(o(m)\) 个，而 \(k_j\le ns/j=O(m^2/j)\)，能含更大素因子的下标有 \(O(m/\sqrt{\log m})\) 个，每个至多含两个这样的大素因子。每个素数在 \(Q\) 中的对数贡献为 \(O(m)\)。由[倍增分母公式](gamma_cm_pair_den_zh.md)，
\[
 \log D\ge(3\log4/\pi^2-o(1))m^2.
\]
合并相同坐标后，沿倍增链依次恢复各权重，公分母不变。此结论没有给出调和值最终约分后的下界。
