# 用两个素数乘积选分母

设 \(M=\prod_{X\le q\le2X,\ q\ {\rm prime}}q\)。在[按素数平移的构造](gamma_cm_harmonicshiftlocal_zh.md)里，对固定 \(\lambda>2,\epsilon>0\)，分母上界可改成
\[
 \log\operatorname{den}(Y)\le(\lambda+1/2+\epsilon)X,\qquad
 |Y-\gamma|\le e^{-\lambda X}.
\]
只改变选择目标有理数的办法。这里的算术逼近也适用于任何固定正实数 \(\beta\)，包括有理数。

文献上 [Roger Baker 关于光滑分母的论文](https://arxiv.org/pdf/2007.05823) 处理固定无理频率。这里要对变化的频率 \(\beta/M\) 工作，以下给出所用的双线性估计。

## 光滑整数集合

设 \(0<\epsilon<1/10,\ \delta=1/2-\epsilon/3,\ d=\lambda+1/2+2\epsilon/3\)。取大常数 C。令 \(\mathcal A\) 为 \([X^C,2X^C]\) 内恰好 \(\lfloor dX/(2C\log X)\rfloor\) 个不同素数的全部乘积。用 \([3X^C,4X^C]\) 同样定义 \(\mathcal B\)。由素数定理和二项式系数下界，
\[
 \log a,\log b=(d/2+o(1))X,\qquad
 \log|\mathcal A|,\log|\mathcal B|\ge(d/2-d/(2C)+o(1))X.
\]
各 \(ab\) 均为平方自由数且与 M 互素。

## 合并频率

令 \(\alpha=\beta/M,\ e(t)=\exp(2\pi it)\)。对 \(1\le H\le e^{2X}\) 有
\[
 \frac1{|\mathcal A||\mathcal B|}
 \sum_{h\le H}\left|\sum_{a,b}e(\alpha abh)\right|
 \le H\exp((-1/2+d/(2C)+o(1))X).
\]
为此给每个 h 乘一个模为一的系数将内和转成其绝对值，再令 \(v=bh\)，合并权重为 \(c_v\)。每个权重的绝对值至多为 v 的约数个数，为 \(e^{o(X)}\)。例如固定任意 \(\eta>0\)，大素数幂的约数个数至多为该幂的 \(\eta\) 次方，小素数只有有限个且各自贡献至多 \(O(X)\)。从而 \(\sum |c_v|^2\le H|\mathcal B|e^{o(X)}\)。

写 \(U=\max\mathcal A,\ V=H\max\mathcal B\)。对 a 作 Cauchy 不等式，补全至 \(1\le a\le U\) 并展开平方，利用 \(2|c_v c_w|\le |c_v|^2+|c_w|^2\)，平方上界为
\[
 |\mathcal A|\sum_v|c_v|^2
 \left(U+2\sum_{1\le l\le V}\min(U,1/\|\alpha l\|_{\mathbb R/\mathbb Z})\right).
\]
将 l 分成长度 \(\lfloor1/(2\alpha)\rfloor\) 的段，每段内模一间距至少 \(\alpha\)，所以括号为 \(O((1+V/M)(U+M\log M))=O(UV/M)\)。这里 \(d/2>1\)。代入即得。

## 找到所需分母

取 \(\Delta=e^{-\delta X}\)，用周期三角函数 \(F(t)=\max(1-\|t\|_{\mathbb R/\mathbb Z}/\Delta,0)\)。其常数项为 \(\Delta\)，第 h 个系数绝对值至多 \(\min(\Delta,1/(\Delta h^2))\)。对 \(h\le e^{2X}\) 作二进分段，由上式，所有非常数项对平均值的总贡献至多
\(\exp((-1/2+d/(2C)+o(1))X)\)。尾部为 \(O(e^{-2X}/\Delta)\)。取 C 使 \(d/(2C)<\epsilon/3\)，则平均值为 \(\Delta+o(\Delta)>0\)。

因此存在 \(D=ab\) 和整数 u 满足 \(|\beta D/M-u|\le\Delta\)，从而
\[
 |\beta-Mu/D|\le M\Delta/D=\exp((1-d-\delta+o(1))X)<e^{-\lambda X}.
\]
取 \(\beta=\gamma\) 即可应用。
