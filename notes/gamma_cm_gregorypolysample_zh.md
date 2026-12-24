# 多项式规模的二维余数判据

记 \(B(p)=b_0/p\)。对每个充分大的 X，在 \(X<p\le2X\) 中只保留 \(B(p)\) 无平方因子的素数。再按 \(B(p)\) 从小到大取前一半（同值按 p 排序，数量向下取整），得 \(\mathcal P_X\)。置
\[
 V=\max_{p\in\mathcal P_X} B(p),\qquad K=\lceil X^5 V^2\rceil .
\]
则 \(\#\mathcal P_X\gg X/\log X,\ V=X^{O(1)}\)。用[最小初段](gamma_cm_gregoryminimalearly_zh.md)及[最近整数修正](gamma_cm_gregoryjoint_zh.md)，记
\[
 (x_{p,k},y_{p,k})=\left(kB(p)/p,c'(k)/M\right)\pmod1 .
\]
以下两条等价。

1. \(\gamma\) 无理。
2. 当 \(X\to\infty\)，对 \(p\in\mathcal P_X,\ 1\le k\le K\) 等权取样，点集趋于二维均匀分布。

这里的点可完全用有理运算得到。样本数与 X 呈多项式关系。还可将第二条改成对每个固定非零频率，先对 k 求 Fourier 平均再取绝对值，最后对 p 平均，要求所得结果趋于零。

## 正比例的无平方因子乘数

用[首行最大位置](gamma_cm_gregoryfirstsize_zh.md)。若 \(q^2\mid B(p)\)，则有某个 \(j\ge q+1\)，使 p 距前一个 \(q^j\) 倍数至多 \(1+j(q-1)\)。限制 \(p\equiv-1\bmod16\)。对于固定奇素数 q，由[等差数列素数定理](https://math.purdue.edu/~sahay5/mth598.pdf#page=9)，在该级数上的相对比例上界为
\[
 \sum_{j\ge q+1}\frac{1+j(q-1)}{\varphi(q^j)}.
\]
可先固定有限项再取极限，因为[首行平均估计](gamma_cm_gregoryfirstsize_zh.md)中 \(j\ge q+1\) 的概率尾和一致趋于零，限制级数仅带来固定倍数。对 \(q=3\) 上界为 \(5/18\)。对 \(q\ge5\) 每个上界不超过 \(2(q+2)q^{-q}\)，即使求和遍历全部整数 \(q\ge5\) 也小于 \(1/50\)。

对于 \(q=2\)，若 \(j=3\)，p 模 8 为 7，不可能距离至多 4。若 \(j\ge4\)，p 模 \(2^j\) 的正代表至少为 15，故 \(j\ge14\)。其条件相对比例不超过 \(\sum_{j\ge14}16(j+1)2^{-j}<1/20\)。故限制级数中仍至少有一半的比例使 B 无平方因子。再用[首行对数均值](gamma_cm_gregoryfirstsize_zh.md)即得 V 的多项式界。

另一个需要的事实是，当 \(q=q(X)\to\infty\) 为素数时，\(q\mid B(p)\) 的比例趋于零。由同一平均估计的分项证明，唯一最大位置赋值为 1 时比例 \(O(1/q)\)，更高赋值以及并列合计 \(O(1/q)+o(1)\)。筛到正比例的 \(\mathcal P_X\) 后仍成立。

## 固定频率

设 \((h,j)\ne(0,0)\) 固定。以
\[
 \theta_p=B(p)(j\gamma+(h+j)/p),\qquad
 \delta=X^{-3}V^{-2}
\]
为相位与阈值。舍入导致的 Fourier 平均误差 \(O_j(X^{-2})\)，而 \(\|\theta_p\|\ge\delta\) 时几何和平均至多 \(1/(2K\delta)=O(X^{-2})\)。若 \(j=0\)，由 \(p\nmid B(p)\) 即可。

若 \(j\ne0\)，每个例外都给出离 \(\gamma\) 不到 \(\delta\) 的有理数
\[
 \frac{p a-(h+j)B(p)}{pj B(p)},\qquad a\in\mathbb Z .
\]
分母至多 \(2X|j|V\)，两不同值的距离至少 \(1/(4X^2j^2V^2)>2\delta\)。故所有例外对应同一既约分数。若 \(h+j\ne0\)，与[坐标差以外的方向](gamma_cm_gregoryoff_zh.md)一样，最大分母素因子恰为 p，因而至多一个例外。

若 \(h+j=0\) 且 \(\gamma\) 无理，公共既约分母 b 沿有例外的区间必趋于无穷。因 \(b\mid |j| B(p)\)，故 \(b/\gcd(b,|j|)\) 是趋于无穷的无平方因子数，其最大素因子趋于无穷。它整除所有例外对应的 \(B(p)\)，由上段结论，例外比例趋于零。Weyl 判据给出正向结论。反之若 \(\gamma=a/b\)，频率 \((-b,b)\) 平均趋于 1。

这个判据没有证明最后一个方向的无条件消失。
