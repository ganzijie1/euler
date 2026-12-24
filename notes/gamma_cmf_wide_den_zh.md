# 三阶逼近中大幅约分的必要条件

令 \(n\to\infty,\ m\ge n,\ T=n\log n\)。沿用[三阶系统](gamma_cmf_three_flag_zh.md)记号，记
\[
 R_m=P(1)/Q(1),\quad q_m=\operatorname{den} R_m,\quad c_m=2H_n+H_m .
\]
下面推导
\[
 \log q_m\ge |T-m|-o(T+m).
\]
特别地，若 \(\log q_m=o(T)\)，必有 \(m\sim T\)。

## 去掉常数项后的高度

当 \(m=O(T)\)，有 \(\log\operatorname{den}(R_m-c_m)=(1+o(1))T\)。说明[既约高度证明](gamma_cmf_three_full_zh.md)中所需的修改。

以 \(V-c_mU\) 代替 \(V\)。换基不改变微分方程、稳定子空间分类及子丛次数，原有证明中无穷远的特征值仍全为负。两列的第 \(j\) 个幂级数系数除以 \(j!\) 后，分母整除 \(\operatorname{lcm}(1,\dots,n)\)。由[整数列公式](gamma_cmf_primitive_zh.md)，只需用到
\[
 \frac{f'_j(m)}{j!}=\sum_{i=1}^j\frac{(-1)^{i-1}}i\binom m{j-i}
\]
以及 \(n\) 处的同一公式。此式由对 \((1+x)^m\) 关于指数求导得到。由于 \(\binom mj\le(em/n)^n\) 对 \(0\le j\le n\) 成立，各系数除去阶乘后绝对值至多 \(\exp(O(n\log\log n))\)。

在[短阶乘估计](gamma_cmf_three_gcd_zh.md)和既约高度证明中，清分母的最小公倍数上限均可取固定倍的 \(n\)。固定辅助次数，方程整化后对数大小为 \(O(n\log\log n)\)，抽屉原理的代价为 \(O(n\sqrt{\log n}\log\log n)=o(T)\)。递推每步仍只引入 \(n^{O(1)}\) 因子。故高度结论保持。因 \(R_m-c_m=O(\log m)\)，分母也有相同主项。

## 加回调和数

当 \(m/n\to\infty\)，有 \(\log\operatorname{den}c_m\sim m\)。固定 \(0<\epsilon<1\)，对 \(\epsilon m<p\le m\) 的素数，最终有 \(p>n,\ p^2>m\)，且
\[
 pc_m\equiv H_{\lfloor m/p\rfloor}\not\equiv0\pmod p .
\]
右边只取有限个非零有理数。下界由素数定理再令 \(\epsilon\downarrow0\)，上界用最小公倍数。总有 \(\log\operatorname{den}c_m\le m+o(m)\)。

两有理数之和的分母对数至少是二者分母对数之差的绝对值。故 \(m=O(T)\) 时结论成立，包含 \(m=o(T)\)。若 \(m/T\to\infty\)，由整性及
\(Q(1)\le4^n m^n\)
得到 \(\log\operatorname{den}(R_m-c_m)\le n\log m+O(n)=o(m)\)。对比值 \(m/T\) 取收敛子列（允许无穷大）即覆盖全部情形。
