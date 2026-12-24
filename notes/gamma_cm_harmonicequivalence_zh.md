# 平移后的小分母条件与无理性的等价性

沿用[平移增量](gamma_cm_harmonicshiftlocal_zh.md)及[光滑分母](gamma_cm_harmonicsmoothapprox_zh.md)的记号。以下两点等价。

1. \(\gamma\) 无理。
2. 对无穷多个整数 X，存在该平移构造允许的整数多项式，次数为 X 的固定次幂以内，\(\log(1+\|P\|)=O(X/(\log X)^2)\)，各附加列的范数之和不超过 \(e^{-X^8}\)。所有行有共同值 \(Y\)，满足
\[
 M\mid\operatorname{num}(Y),\qquad
 \log\operatorname{den}(Y)\le 9.1X,\qquad |Y-\gamma|\le e^{-9.2X}.
\]

第二点推出第一点只用有理数间距。若 \(\gamma=a/b\)，由分子整除性，最终 \(Y\ne a/b\)，则 \(|Y-\gamma|\ge b^{-1}e^{-9.1X}\)。

## 逆向

若 \(\gamma\) 无理，取互素的连续分数收敛分数 \(p/r\)，使 \(|\gamma-p/r|\le r^{-2}\)，\(r\to\infty\)。取 \(X=\lfloor(\log r)/3\rfloor\)，于是 \(r=e^{(3+o(1))X}\)。对 \(1\le l\le r/2\) 和任意整数 v，
\[
 |\gamma l/M-v|\ge (1/r-l/r^2)/M\ge 1/(2rM),
\]
因为 \(pl-vrM\ne0\)。

在[双线性估计](gamma_cm_harmonicsmoothapprox_zh.md)里取 \(d=9,C=100\)。现在把 l 分成长度 \(\lfloor r/2\rfloor\) 的区间。每段内的模一间距至少 \(1/(2rM)\)，故括号上界改为
\[
 O((1+V/r)(U+rM\log(rM)))=O(UV/r),
\]
因为 \(U=e^{(4.5+o(1))X}\)。因此对 \(H\le e^{4X}\)，按 h 求绝对值再求和的上界为
\[
 H\exp((-3/2+9/200+o(1))X).
\]
取 \(\Delta=e^{-1.3X}\)，用同样的周期三角函数，截断在 \(e^{4X}\)。尾部 \(O(e^{-4X}/\Delta)=o(\Delta)\)，故存在平方自由 D 和整数 u 满足
\[
 \log D=(9+o(1))X,\qquad
 |\gamma D/M-u|\le\Delta .
\]
于是 \(Y=Mu/D\) 满足第二点的大小条件。D 的所有素因子均在 \([X^{100},4X^{100}]\)，与 M 互素。将这个 Y 代入平移构造，得到第二点所需的等式。

逆向所用的无穷多个收敛分数来自无理性假设。这一等价性指出，仅把小分母问题表述成带平移的调和数等式，尚未降低无理性证明所需的算术难度。
