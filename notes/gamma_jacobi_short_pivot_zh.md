# 光滑节点的短向量与指定素数的分母

固定 \(17/30<\theta<1,\ e^{-1/2}<\alpha<\theta\)，这里还要求 \(\theta>e^{-1/2}\) 以保证参数存在。令
\[
 J=\lfloor N^\theta\rfloor,\quad Y=N^\alpha,\quad
 \rho=1+\log\alpha,\qquad 1/2<\sigma<\rho.
\]
对每个 \(2J<p\le N\) 的素数，都能在 \(Y\) 光滑节点上找到整数 \(c_s\)，令
\(S=\sum c_s,\ A=\sum c_sH_{s-1},\ L=\sum c_s\log s\)，有
\[
 S=0,\qquad \operatorname{den}A=p,\qquad
 0<|L-A|\le \exp\{(-(2\sigma-1)(1-\theta)+o(1))J\log N\}.
\]
各项的对数系数绝对值为 \(\exp(O(J\log N))\)。此处误差严格非零将由分母本身保证。

## 取整及模素数投影

写 \(t=p\lfloor N/p\rfloor,\ k=\lfloor\sigma J\rfloor,\ a=t-k+1\)。在 \([a,a+J]\) 上取全部 \(Y\) 光滑节点 \(\mathcal T\)，由 [Younis 定理 1.1](https://arxiv.org/pdf/2409.05761#page=2)，其数 \(m=(\rho+o(1))J\) 一致成立。用整数 \(z_s\) 施加
\[
 \sum z_s\binom{s-a}i=0,\qquad 0\le i<k .
\]
令 \(B=\lceil\exp(J\sqrt{\log N})\rceil\)。将 \([0,B]^m\) 的整数点按左侧各值分组，组数至多 \((1+mB2^J)^k\)。取最大组的点差，坐标绝对值至多 \(B\)，其有理张成空间 \(V\) 的维数至少
\(m-k-O(J/\sqrt{\log N})\)，由投影至主坐标的单射性得到。

取饱和格 \(V\cap\mathbb Z^m\)。模 \(p\) 的像维数等于 \(\dim V\)。从首批 \(\lceil J/(\log N)^{1/4}\rceil\) 个整数位置取所有光滑节点，数目大于上述维数损失，仍由同一短区间定理。若饱和格中所有向量在这批位置都为零模 \(p\)，则余下节点的矩矩阵模 \(p\) 有秩 \(k\)，因为 \(p>2J\)，Vandermonde 行列式非零。这与维数下界矛盾。

故可取饱和格向量有首个非零模 \(p\) 位置 \(s_*=a+o(J)\)。从 \(V\) 的生成元选一组独立短向量，将该格向量在此组基下的每个坐标减去最接近的 \(p\) 倍整数。所得整数向量 \(z\) 保持全部模 \(p\) 值，且 \(\|z\|_\infty\le mp B\)。

## 令微分阶数随首坐标改变

设 \(h=t-s_*=(\sigma+o(1))J<k\)，并取
\[
 c_s^{(0)}=\binom{s+h-1}h z_s .
\]
系数和为零，因为乘数是次数 \(h<k\) 的多项式。对于 \(p\) 处的调和投影，乘以 \(p\) 后模 \(p\) 得
\[
 -(t/p)^{-1}\sum_{s\le t} c_s^{(0)}.
\]
只有第 \(s_*\) 项是单位。较早项因 \(z_s\) 消失，较晚至 \(t\) 的项因升阶乘含 \(t\) 消失。

对 \(q>2J,\ q\ne p\)，若唯一的倍数 \(v\in[a,a+J-1]\) 位于 \(v<a+h\)，则 \(s\le v\) 的升阶乘都含 \(v\)。其余可能分母来自区间 \([a+h,a+J-1]\setminus\{t\}\)。令 \(l=t-a-h=o(J),\ r=a+J-t= (1-\sigma+o(1))J\)。乘以
\[
 \binom{t-1}l\binom{t+r}r
\]
即可清去这些素数，且不影响 \(p\) 处的非整性。再乘全部 \(q\le2J\) 在 \(\operatorname{lcm}(1,\ldots,N+J)\) 中的完整素数幂之积，最终得到 \(c_s\)。总乘数的对数至多 \(((1-\sigma)(1-\theta)+o(1))J\log N\)。

## 误差

将 \(z_s\) 在缺失位置补零。多项式 \(\sum z_s X^{s-a}\) 被 \((1-X)^h\) 整除，商的系数由负二项展开至多为 \((J+1)2^{2J}\|z\|_\infty\)。所以 \(c^{(0)}\) 是[连续节点差商](gamma_positive_density_zh.md)的整数线性组合，系数对数 \(o(J\log N)\)。每个连续列在下标 \(\asymp N\) 处的误差至多为
\[
 1/\binom{a+h-1}h\le e^{(-\sigma(1-\theta)+o(1))J\log N}.
\]
再计入清分母成本即得结论。若 \(L=A\)，由于 \(L\) 是正有理数的对数，Hermite–Lindemann 定理强制 \(A=0\)，与分母为 \(p\) 矛盾。

