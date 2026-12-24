# 在取值点消去对数的阶乘代价

在[五维系统](gamma_ein_hp_uniform_zh.md)中，令 \(U=P-cQ,\ V=\theta U+Q\)。取 \(\log1=0\) 的分支，有
\[
 D(U+Q\log z)=1,\qquad \theta(U+Q\log z)=V+(\theta Q)\log z.
\]
所以换成 \(1,U+Q\log z,V+(\theta Q)\log z\) 后，三维系统在 1 处给出需要的三个值。若用五维系统中的整系数辅助行在 1 处高阶模拟这样的行，就要使两个形如 \(A+B\log z\) 的差高阶消失。下面计算单个差的最小代价。

## 最小系数高度

令 \(r\ge1\)，在所有有限次数的非零组合
\[
 H(z)=\sum_{i\ge0}i!\,z^i(a_i+b_i\log z),\qquad a_i,b_i\in\mathbb Z,\qquad
 \operatorname{ord}_1 H\ge 2r
\]
中，记 \(\max_i(|a_i|,|b_i|)\) 的最小值为 \(h_r\)。则
\[
 r!\exp(-O(r))\le h_r\le r!\exp(O(r)).
\]
与次数上限无关，下界适用于所有有限支撑。

由 \(z=e^t\) 换元，条件等价于对次数小于 \(2r\) 的多项式 \(f\)，
\[
 \sum_i i!(a_i f(i)+b_i f'(i))=0.
\]
取最小活动下标 \(j\)，置
\(f(x)=\binom{x-j-1}{r-1}^2\)。
它在 \(j+1,\ldots,j+r-1\) 上有二重零点，在 \(j\) 处为 1，导数为 \(-2H_{r-1}\)。用 \(f\) 和 \((x-j)f\) 作两次测试。两者在整数点取整数值，导数乘 \(L_r=\operatorname{lcm}(1,\ldots,r)\) 后也都取整数值，因为
\[
 \frac{d}{dx}\binom{x}{k}=\sum_{s=1}^k \frac{(-1)^{s-1}}s\binom{x}{k-s}.
\]
故 \((j+r)!/j!\) 整除 \(L_r b_j\) 和 \(L_r(a_j-2H_{r-1}b_j)\)。先看 \(b_j\)，若为零再看 \(a_j\)。即得 \(h_r\ge r!/L_r\)。
反方向，取
\[
 b_i=L_r\frac{r!}{i!}\binom ri^2,\quad a_i=-2(H_i-H_{r-i})b_i,\quad 0\le i\le r .
\]
系数均为整数。将 \(f(x)/\prod_{i=0}^r(x-i)^2\) 作部分分式分解，在无穷远的 \(1/x\) 系数为零，所有简单极点项的系数之和因此为零。逐项乘以 \(L_r(r!)^3\) 即得上面的测试等式。由 \(L_r=e^{O(r)}\) 得上界。

所以若需要在 1 处匹配线性于 \(n\) 的消失阶，就无法同时要求所有归一化系数只有 \(e^{O(n)}\) 的高度。这个结论允许匹配 \(o(n)\) 阶，也允许通过别的方式选取三维行。
