# 指数矩阵截断在密度一上的分母渐近

对[截断和](gamma_ein_horizontal_taylor_zh.md)，若 \(1\le k=o(n)\)，则在密度一的 n 上有
\[
 \log\operatorname{den}(S_{n,k})=(2k-1)n+o(nk).
\]

## 大于 n 的素数

设 \(n<p<2n,\ r=p-n\)。模 p 看 \(P=p(M-cI)\)。因微分项消失，P 等同于在节点 \(n+i\) 上乘 \(\mathbf1_{i\ge r}\)，故 \(P^2=P\bmod p\)。第零行原来 p 整，因而当 \(j\ge2\) 时
\[
 p^{j-1}((M-cI)^j)_{00}\equiv ((M-cI)P)_{00}
 =-\sum_{i=r}^{n-1}\frac{p}{i^2\binom{n+i}i}\pmod p .
\]
利用 \(p/\binom{n+i}i\equiv(-1)^{r-1}r\binom ir\bmod p\)，去掉负号的和同余于
\[
 T_r=H_r+\sum_{j=1}^{r-1}\frac1j\binom{r+j}j .
\]
确实，对 \(1\le i\le n-1\) 展开
\((-1)^{r-1}\binom{i-1}{r-1}=\sum_{j=0}^{r-1}(-1)^j\binom ij\)，除以 i 求和，再用 \(H_{n-1}\equiv H_r,\ (-1)^j\binom{n-1}j\equiv\binom{r+j}j\)。因此 \(k\ge2\) 时，若 \(T_r\not\equiv0\bmod p\)，末项单独达到分母指数 \(k-1\)。

## 异常计数

由 Pascal 公式和求和公式，
\[
 T_{r+1}-T_r=\binom{2r}r\frac{3r^2+3r+1}{r(r+1)^2}.
\]
对固定距离 d，把 \(T_{r+d}-T_r\) 除以 \(\binom{2r}r\)，得到次数 \(O(d)\) 的有理函数，逐项使用相邻中心二项式之比，公分母可取 \(\prod_{i=0}^d(r+i)^3\)。此函数对正整数为正，故非零。固定 d 时，充分大的 p 上在 \(1\le r<r+d<p/2\) 最多 \(O(d)\) 个 r 使两处同时为零。故对固定 D，零点中相邻距离至多 D 的至多 \(O(D^2)\) 对，其余至多 \(p/D\) 对。令 D 增大知零点数为 \(o(p)\)。

按 \(p\le2X\) 加总，\(n\le X\) 上异常素数的对数和总计 \(o(X^2)\)。分二进区间使用 Markov 不等式并令阈值缓慢趋零，得到密度一集合上异常素数对数和为 \(o(n)\)。

## 合并

由[其余素数带](gamma_ein_horizontal_taylorbands_zh.md)，\(p\le n\) 的贡献至少为 \((1-o(1))nk\)。上界来自节点取值的整数可逆换基，\(M-cI\) 的公分母整除 \(\operatorname{den}(c)\operatorname{lcm}(1,\ldots,2n)\)，而阶乘额外贡献至多 \(\log(k!)=o(nk)\)。对 \(p>n\) 使用首行 p 整再减去一层，素数定理给出结论。

[精确计算](check_gamma_ein_horizontal_taylordensity.py)对 \(8\le n\le55,\ 2\le k\le7,\ n<p<2n\) 共 2070 组，观察到 48 次分母赋值小于 \(k-1\)，全部与递推判据相符。
