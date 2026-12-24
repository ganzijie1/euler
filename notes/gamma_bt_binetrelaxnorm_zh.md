# 有理修正多项式的实范数下界

取[允许有理系数的修正多项式](gamma_bt_binetrelax_zh.md) \(Q\ne0\)。在 \(B\asymp d\log d\) 时，设 \(\phi=(1+\sqrt5)/2\)，则
\[
 \int_0^1 |Q(x)|\,dx/x\ \ge\ \exp(-(2\log\phi+o(1))B).
\]
这给出绝对积分估计中单独依靠
\(d!(2\pi)^{-d-1}\int_0^1|Q(x)|dx/x=o(1)\)
所需的次数 \(B\ge(1/(2\log\phi)-o(1))d\log d\)。它不排除对原振荡积分使用更精细的估计。

## 大多数坐标的分母

令 \(Y=(\log B)^3\)。对 \(p>Y\) 和任意被 \(p\) 整除的 \(i\le B\)，令 \(k=\lfloor B/p\rfloor\)。用次数 \(k-1\le d\) 的矩测试多项式
\[
 \prod_{1\le j\le k,\ jp\ne i}(X-jp).
\]
其他倍数处取零，非倍数处的 \(c_l\) 都在 \(p\) 处整，因此 \(v_p(c_i)\ge-(k-1)-v_p((k-1)!)\ge-2B/p\)。所有 \(p>Y\) 合计的分母对数至多 \(2B\log B/Y\)。

记 \(s(i)=\prod_{p\le Y}p^{v_p(i)}\)。小素数贡献至多 \(d\log s(i)\)。对任意固定 \(\epsilon>0\)，满足 \(s(i)>B^\epsilon\) 的例外至多
\[
 B^{1-\epsilon/4}\prod_{p\le Y}(1-p^{-3/4})^{-1}
 \le B^{1-\epsilon/4}\exp(O(Y^{1/4}))=o(d).
\]
所以在 \(B\asymp d\log d\) 时，除 \(o(d)\) 个坐标外均有 \(\log\operatorname{den}(c_i)\le o(B)\)，这里可用对角选取消去固定 \(\epsilon\)。在 \(d+2\le B=o(d\log d)\) 时同样得到 \(o(d\log d)\) 的对数分母界。也可将次数上界放宽到 \(\lfloor\delta d\log d\rfloor\)，取任意小的固定 \(\delta>0\) 来排除更低次数达到所需积分估计的可能。

## 首个非例外系数

设 \(S\) 为非零系数下标集合，至少有 \(d+2\) 个元素，否则前 \(d+1\) 行矩给出满列秩。令 \(r\) 为最小的非例外支撑点。单项式的 Gram 矩阵为 \((1/(i+j+1))_{i,j\in S}\)，由 Cauchy 行列式的主子式比得
\[
 |c_r|\le\|Q\|_2\sqrt{2r+1}
 \prod_{j\in S\setminus\{r\}}\frac{r+j+1}{|r-j|}.
\]
左边至少为 \(e^{-o(B)}\)。右边 \(j<r\) 的因子个数 \(k=o(d)\)，乘积至多 \((2B+1)^k/k!=e^{o(B)}\)。较大下标的全部因子至多
\(\binom{B+r+1}{B-r}\)。按 \(B-r\) 写成 \(\binom{2B+1-l}l\)，对所有 \(l\) 求和等于 Fibonacci 数 \(F_{2B+2}\)。因此 \(\|Q\|_2\ge\phi^{-2B-o(B)}\)。由 Markov 不等式在最大点一侧取长度 \(\gg B^{-2}\) 的小区间，即得积分下界。
