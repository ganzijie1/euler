# 同时伸缩时的斜率恢复

令
\[
 f(u)=\sum_i a_i\log\Gamma(1+x_i u)+\sum_j b_j\log(1+y_ju),
 \qquad 0\le x_i,y_j\le h,\quad M=\sum_i|a_i|+\sum_j|b_j|.
\]
记 \(A=\sum a_i x_i,\ B=\sum b_j y_j\)。给定不同实点 \(0<u_1<\cdots<u_r\le U\)，置
\(c_i=\prod_{j\ne i}u_j/(u_j-u_i)\)。则无须预先消去任何高阶矩，就有
\[
 \left|B-\gamma A-\sum_i c_i f(u_i)/u_i\right|
 \le \frac{2M h^{r+1}}{r+1}\prod_i u_i .
\]

证明使用 Weierstrass 乘积。函数 \(\log(1+yu)/u\) 是
\(\int_0^y(1+tu)^{-1}dt\)，而
\[
 \frac{\log\Gamma(1+xu)}u=-\gamma x+
 \sum_{n=1}^\infty\int_0^{x/n}\left(1-\frac1{1+tu}\right)dt .
\]
有精确插值恒等式
\[
 1-\sum_i\frac{c_i}{1+tu_i}=\prod_i\frac{tu_i}{1+tu_i}.
\]
通分后两侧的分子都是 \(t^r\prod_i u_i\)，由次数小于 \(r\) 的多项式在零点的插值公式得到。逐项积分，使用 \(\zeta(r+1)<2\) 即得估计。

若 \(M\le m^B,\ hU\le m^{-\delta}\)，且存在任意多个取样点可供选取，选取固定 \(r>B/\delta\) 且 \(u_{i+1}\ge2u_i\ge2\) 的点，则 \(\sum|c_i|/u_i\) 有界。因此当 \(A=0\) 且 \(B\) 是固定非零数时，\(f\) 在这些点不能同时趋零。这也排除了用纯同时伸缩且一次矩为零的 Gamma 商来一致模拟非零斜率。

若 \(u_i=i\)，则 \(c_i=(-1)^{i-1}\binom ri\)。此时误差还可以保留精确的正核
\[
 K_r(t)=\prod_{i=1}^r\frac{it}{1+it},\quad
 \sum_i c_i f(i)/i-(B-\gamma A)
 =\sum_j(-b_j)\int_0^{y_j}K_r(t)\,dt+
 \sum_i a_i\sum_{n\ge1}\int_0^{x_i/n}K_r(t)\,dt.
\]
当系数符号合适时，余项方向由上式直接确定。
