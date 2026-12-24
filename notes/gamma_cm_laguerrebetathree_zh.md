# 同一短分组的三进极限

取[短分组](gamma_cm_laguerrebetashort_zh.md)的 \(b=3^k,\ d=2b/3\)。更一般地，允许任何有限组有理权重 \(w_a\)，a 为正整数且与 3 互素。要求
\[
 \sum_{a\equiv r\bmod b} w_a=1/d\quad(3\nmid r),\qquad
 \sum_a w_a\log a=0,\qquad v_3(w_a)\ge1-k .
\]
原分组满足这些条件。令 \(T=\sum_a w_a R(a)\)。
记 \(\log_3\) 为三进对数，取 \(\log_3(-1)=0\)。则
\[
 T\equiv D_k:=-\frac1d\sum_{\substack{1\le r<b\\3\nmid r}}\log_3 r
 \pmod{3^{k+1}}.
\]

确实，写 \(a=r+mb\)，有
\[
 R(a)\equiv(m+1)b/r\equiv b/r+\log_3 a-\log_3 r\pmod{3^{2k}}.
\]
这来自对数展开，因 \(jk-v_3(j)\ge2k\) 对 \(j\ge2\) 成立。实对数关系清分母后为有理数的乘积关系，故同样消去三进对数。又 \(\sum_r1/r\equiv0\bmod b\)，由 r 和 \(b-r\) 配对可知，得到同余。

将下一层的代表写成 \(r+ib,\ i=0,1,2\)。展开 \(\log_3(1+ib/r)\) 后，线性项的和在 \(3^{2k+1}\mathbb Z_3\) 中，其余项在 \(3^{2k}\mathbb Z_3\) 中。除以下一层的 \(3d\)，得到
\[
 D_{k+1}-D_k\in3^k\mathbb Z_3.
\]
故 \(D_\infty=\lim D_k\) 存在，每一组都满足 \(T-D_\infty\in3^k\mathbb Z_3\)。特别地，原短分组在实端趋于 \(\gamma+\tfrac12\log3\)，在三进端趋于同一个由单位对数定义的 \(D_\infty\)。

## 可变的有理步长

若只改变一个代表 x 为 \(x+b\)，则
\[
 (R(2x+2b)-R(x+b))-(R(2x)-R(x))
 =\frac{b^2}{(2x+b)(2x+2b)} .
\]
两因子互素且均为三进单位。故若允许对若干这样的差分取 \(1/(2d)\) 的整数倍，所得改变量恰为
\[
 \frac{b^2}{2d\operatorname{lcm}_x((2x+b)(2x+2b))}\mathbb Z .
\]
这由 Bézout 等式得到。所有这些变动都保持分圆对数和实对数的约束。步长的三进赋值恰为 \(k+1\)，因此在这组有理权重中，上面的模数已经最优。

## 同一组矩的完整误差

写 \(m_j=\sum_a w_a a^{-j}\)。取 Bernoulli 数 \(B_1=-1/2\)，有三进收敛等式
\[
 T-D_\infty=\frac b2 m_1-\sum_{j\ge1}\frac{B_{2j}}{2j}b^{2j}m_{2j}.
\]
实端的 \(T-\gamma-\tfrac12\log 3\) 则有相同的渐近展开。在实端第一项和前 J 个偶次项之后，余项绝对值至多
\[
 \frac{|B_{2J+2}|}{2J+2}\sum_a |w_a|(b/a)^{2J+2}.
\]
这是对各 \(H_{a/b}-\log(a/b)-\gamma\) 的 Binet 公式作有限几何展开后相加。

为直接验证三进等式，在 3 进单位 u 处取
\[
 F(u)=\lim_{h\to\infty}3^{-h}\sum_{j=0}^{3^h-1}\log_3(u+bj).
\]
展开对数并利用幂和的平均极限为 Bernoulli 数，得
\[
 F(u)=\log_3 u-b/(2u)-\sum_{j\ge1}\frac{B_{2j}}{2j}(b/u)^{2j}.
\]
交换极限的依据是对所有正整数 l，\(\sum_{j<3^h}j^l\) 都被 \(3^{h-1}\) 整除，按三组分块由归纳即得。幂和平均极限由幂和多项式在 0 的一次项得到。平移一个步长后望远镜相消，\(F(u+b)-F(u)=b/u\)。因此 \(R(a)=F(a+b)-F(r)\)，且由分组定义 \(\sum_r F(r)/d=-D_\infty\)。代入权重得到所述等式。

所以消去 \(m_1,m_2,m_4,\ldots,m_{2J}\) 可同时消去两处的相应项。取轨道合并后的实误差估计时，还要控制权重的实绝对值和。
