# 短区间上的阶乘尾项与显式常数

设 \(F=n!,\ X=e,\ Y=e\operatorname{Ein}(1),\ G=Y-\gamma X\)，写 \(\|\cdot\|\) 表示到最近整数的距离。若 \(\gamma\) 有理，则对每个固定 \(A>0\)，在 \(1\le q\le e^{An}\) 内一致有
\[
 q\|q F G\|\ge q^{-1}\exp(-(3+o(1))n).
\]
此前[固定高度范围的分离](gamma_ein_factorial_tail_zh.md)给出依赖于 \(A\) 的常数。这次同时追踪公分母和辅助行的高度。

## 把区间移到 n 之后

沿用前篇的 \(R,T\)，置 \(S=T-H_nR\)。有
\[
 (\theta+n)R=z(R+1),\qquad(\theta+n)S=zS+R,\qquad\theta=z\,d/dz.
\]
取 \(M\asymp n/\log n\)。前 \(3M\) 个除幂系数中，分母仅来自 \(\binom{n+j}j\) 和 \(H_{n+j}-H_n\)，都整除 \(D_*=\operatorname{lcm}(n+1,\ldots,n+3M)\)。前者因为每个素数幂在阶乘商中贡献 0 或 1，若贡献 1 则在所取区间出现。且
\[
 D_*\mid\binom{n+3M}{3M}\operatorname{lcm}(1,\ldots,3M),
 \qquad\log D_*=O(M\log(2+n/M)).
\]
确实，小于等于 \(3M\) 的幂由第二因子覆盖，其余出现的幂各对二项式贡献 1。

## 近似线性形式

对任意固定 \(B>0\)，取 \(M=\lceil Bn/\log n\rceil\)，并令 \(\delta=(\log\log n/\log n)^{1/2}\)。取非零多项式行 \(p\) 使 \(p(1,R,S)^t\) 至少消失 \(\lfloor(3-\delta)M\rfloor\) 阶，行次数小于 \(M\)，除幂系数为整数。乘 \(D_*^2\) 后方程矩阵元对数为 \(O(M\log(2+n/M))\)，由抽屉原理可取行高对数 \(O(M\log(2+n/M)/\delta)=o(n)\)。

[原来的秩证明](gamma_ein_factorial_tail_zh.md)在 \(T\mapsto S\) 后仍成立，因是常数可逆换基，换基后的矩阵没有 \(H_n\) 分母。行列式剩余次数至多 \(\delta M+O(1)\)，递推至此阶在 1 取值就有三个独立行。每步在除幂基中的代价 \(O(\log n)\) 加到对数高度上，累计 \(o(n)\)。统一乘 \((M+\lceil\delta M\rceil+5)!\)，得到三个整行 \(L_i\)，满足
\[
 \log\|L_i\|_\infty\le Bn+o(n),\qquad
 \log|L_i(1,R(1),S(1))^t|\le-2Bn+o(n).
\]
后式用卷积后第 \(l\) 个除幂系数至多 \(4^l e^{o(n)}\)，递推 \(J\) 步再乘 \((C(n+l+1))^J\)，从 \(l=\lfloor(3-\delta)M\rfloor\) 起除 \(l!\) 后求和。各估计对紧区间中的 \(B>0\) 一致。

## 恢复投影

若 \(\gamma=a/b\)，置 \(D=\operatorname{lcm}(1,\ldots,n)\)。令 \(p\) 为最近于 \(qFG\) 的整数。将 \(bD(qFG-p)\) 写成 \(L(1,R(1),S(1))^t\)，其中 \(L\) 是整数行，因为截断前缀 \(F\sum_{i=0}^n H_i/i!\) 的分母整除 \(D\)，而 \(T=S+H_nR\)。两个非恒定系数为 \(qD(bH_n-a),qDb\)。常数项由值的大小和另外两项控制，故
\[
 \log\|L\|_\infty\le n+\log q+o(n)
\]
用到素数定理 \(\log D=n+o(n)\)。选两行 \(L_i\) 补成非零整数行列式，第一列换成与值列的配对，得到
\[
 1\le e^{2Bn+o(n)}bD\|qFG\|
       +\exp(n+\log q-Bn+o(n)).
\]
取 \(B=1+\log q/n+\eta\)，先固定 \(\eta>0\)，再令其趋零，即得开头的界。特别地，若 \(\limsup(-\log\|n!G\|)/n>3\)，则 \(\gamma\) 无理。
## 因子与齐次次数

记 \(h=\operatorname{den}(H_n)\)。若 \(\gamma=a/b\)，令 \(d=\operatorname{den}(H_n-a/b),\ g=\gcd(q,d)\)。则 \(d\mid bh,\ h\mid bd\)，故 \(\log d=\log h+O_b(1)\)，把 \(g\) 换成 \(\gcd(q,h)\) 也只改变有界对数。事实上 \(\log h=n+o(n)\)，见[调和数分母](gamma_ein_hp_random_zh.md)。

令 \(u=H_n-a/b\)，则
\[
 FG=S(1)+uR(1)+L,\quad L\in d^{-1}\mathbb Z .
\]
原因是 \(F(H_i-H_n)/i!\) 为整数，每个被减去的分母 \(i<l\le n\) 都整除 \(F/i!\)。所以在上面的三行行列式中可以把 \(bD\) 换成 \(d/g\)，得到
\[
 -\log(q\|qFG\|)\le 3\log(d/g)+\log q+o(n).
\]
这里选择 \(Bn=\log q+\log(d/g)+\eta n\)。

对每个固定正整数 \(r\)，还能得到
\[
 -\log(q\|qFG\|)\le
 (2r+1)\log d+\frac{\log q}{r}
 -(2+1/r)\log g+o_r(n).
\]
\(r=1\) 对应前式。对 \(r\ge2\)，沿用[齐次投影证明](gamma_tail_projection_zh.md)，把 \(T\) 换为 \(S\)，方向取 \((1,u)\)。此时递推中 \(H_n\) 被 0 替代，短区间清分母同上。取 \(M=\lceil Bn/\log n\rceil,\ \eta=(\log\log n/\log n)^{1/2}\)，原点消失阶为 \(\lfloor(2r+1-\eta)M/(r+1)\rfloor\)，在 1 取到 \(\eta M+O_r(1)\) 阶即有满秩。乘统一阶乘后得到线性无关的两对数 \((A_i,B_i)\)，满足
\[
 d^r A_i,d^{r-1} B_i\in\mathbb Z,\quad
 |B_i|\le e^{Bn+o(n)},\quad
 |A_i+B_i(S(1)+uR(1))|\le e^{-r Bn/(r+1)+o(n)} .
\]
这里高度只计实数绝对值，\(u=O(\log n)\)。取最近整数 \(p\)，至少一行有
\[
 0\ne d^r(q A_i+(p-qL)B_i)\in g\mathbb Z .
\]
因为 \(q\) 与 \(dp-qdL\) 都是 \(g\) 的倍数。取
\[
 Bn=(1+1/r)(\log q+r\log d-\log g)+\epsilon n .
\]
使余项贡献小于 \(g/2\) 后，得到
\(\|qFG\|\ge g d^{-r}e^{-Bn-o(n)}/2\)。令 \(\epsilon\to0\) 即得公式。若 \(q=h\)，第一式给 \(\|h n!G\|\ge e^{-(2+o(1))n}\)。
## 增长的 q

设 \(L=\log n,\ t=1+(\log q)/n,\ U=\log(2+L/t)\)，固定 \(A>0\)，取 \(1\le q\le (n!)^A\)。沿用有理性假设，有一致估计
\[
 -\log(q\|qFG\|)\ \ll_A\
 n\left(\sqrt t+t(U/L)^{1/3}\right).
\]
特别地，若 \(\log q\asymp nL^\beta,\ 0<\beta<2/3\)，右侧为 \(O(nL^{\beta/2})\)。

当 \(t\) 有界，使用前面的显式估计。对 \(t\) 充分大，取
\[
 r=\lfloor\min(\sqrt t,(L/U)^{1/3})\rfloor,\quad
 \eta=1/(2r),\quad M\asymp nt/L.
\]
[变阶投影](gamma_scaled_cf_zh.md)的秩检验只需 \(M/r^4\to\infty\)，这里满足。由短区间估计，初始行高的对数为 \(O(r^2 M U)\)。在 1 取到 \(\eta M+O(r^2)\) 阶的递推及阶乘差的总对数误差为 \(O(ML/r+r^2L)\)。方向的分母给 \(O(rn)\)。合计
\[
 E=O_A(n(r+r^2tU/L+t/r))=O_A(nt/r).
\]
取满足 \(M\log M\ge\log q+C_Ant/r\) 的最小整数 \(M\)。先限定 \(M\) 在 \(nt/(3L)\) 至 \(4nt/L\)，从该区间的误差上界选定 \(C_A\)，再令 \(t,n\) 足够大，保证所得最小整数落在区间内。用同一个二维行列式比较即得估计。

[有限检查](verify_gamma_scaled_short.py)验证了 400 个前缀恒等式、1600 个公分母算例，以及 \(q=1,h\) 的 800 个区间值。\(20\le n\le400\) 内均有 \(-\log\|qn!G\|/n<1\)。这些样本没有给出违反必要条件的无穷序列。
