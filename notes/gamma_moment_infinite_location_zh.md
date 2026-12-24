# 变号位置的第一项修正

沿用[唯一变号](gamma_moment_infinite_unique_zh.md)的记号。设 \(n_r\) 为从负转到非负的第一个下标，取向为 \((-1)^r(\gamma-Z_n)\)。则
\[
 \log\frac{\log(4n_r)}{2^{r+2}\sqrt r}
 =-\frac1{12r}+o(1/r).
\]

## 中央值

在 \(h=0\) 的反演式中，按前文分离符号函数部分中对应 Laurent 常数 \(C\) 的一项。其他项的极限为
\(\lim_{h\to0}(F(e^{2h})-C/h)=-C\)。
因为符号函数部分的其他模式频率与零有固定距离，积分误差一致趋零。含双曲余切余项的部分用主值积分，误差同样一致趋零。计算该极限时，用
\(\Theta(X)=(1-X^{-1})R(X)\prod_{k\ge1}(1-4^{-k}/X)\)，
后两项的乘积在 \(X\mapsto1/X\) 下不变。因此 \(F(e^{2h})=2C/(e^{2h}-1)+O(h)\)。

剩下一项为
\[
 -C\sqrt r\int_0^\infty \Im D_r(\sqrt r v)\,dv.
\]
对 \(0\le v\le\log r\)，由前文 Gamma 比作 Stirling 展开，
\[
 D_r(\sqrt r v)=e^{-v^2/8}
 \left(1+\frac{i}{\sqrt r}\left(\frac{v^3}{48}-\frac v2\right)
 +O((1+v^6)/r)\right).
\]
尾部由指数估计可略。于是该项趋于 \(4C/3\)，故 \(A_r(0)\to C/3\)。再用中央区间的导数和系数转移，得
\[
 B_n=C(1/3+4u)+o(1),\qquad h_n=u/r,\quad |u|=O(1).
\]
在区间内步长为 \(o(1/r)\)，结论随即成立。

[数值积分](verify_gamma_moment_profile.py)在 \(r=8,\ldots,1024\) 的二次幂上比较两个积分步长。\(r=1024\) 时 \(A_r(0)/C\) 约为 0.332698，\(A'_r(0)/(Cr)\) 约为 3.999826。属于浮点检查。
