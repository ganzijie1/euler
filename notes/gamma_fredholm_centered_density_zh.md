# 全精度网格的局部余数分布

沿用[对齐条件](gamma_fredholm_centered_alignment_zh.md)的指数规模与实端误差，要求乘积 \(P_n^*\) 对所有充分大的 \(n\) 给出。固定 \(p\ge5\)。则模型对数 \(X_p(P_n^*)\) 除自然密度为零的例外外，恒取整数环中的值，且
\[
 X_p(P_n^*)\equiv
 {\bf1}_{[0,\lambda_p)}\left(\left\{\frac{\log(2n)}{\log p}\right\}\right)\pmod p,
 \qquad \lambda_p=\frac{\log(1+1/p)}{\log p}.
\]
事实上充分大时，连例外下标的模型值也是 \(p\) 进整数。对任何有理修正乘数 \(A_n>0\)，若只将其 Iwasawa 对数加入模型，所有这些剩余类均保持不变。

## 例外与密度

由[唯一方向公式](gamma_fredholm_centered_isolated_zh.md)，足够大时可改变剩余类的下标必须满足
\[
 n\ge (p^e+p^{e-1})/2,\qquad
 n-(p^e+p^{e-1})/2=o(n)
\]
其中 \(p^e\le2n<p^{e+1}\)。故每层内改变的项数为 \(o(p^e)\)，由几何级数求和得到自然密度零。原始剩余类由[区间公式](gamma_fredholm_centered_window_zh.md)直接给出。引理中高阶方向都给出 \(p\) 进整数。若取固定的非零非一剩余类，则其出现的自然密度为零。

按 \(1/n\) 加权并除以 \(\log X\)，余数 1 的对数密度为 \(\lambda_p\)。对有限 \(S\) 及指定的 \(\epsilon_p\in\{0,1\}\)，在各 \(1/\log p\) 有理线性无关时，联合对数密度为
\[
 \prod_{p\in S}\lambda_p^{\epsilon_p}(1-\lambda_p)^{1-\epsilon_p}.
\]
这是因为对数加权和与对 \(t=\log(2x)\) 的积分只相差 \(O_S(1)\)，每个素数的区间端点倒数可求和。积分对应环面上直线流的等分布，亦可直接对非零整频率积分得到有界量再作三角多项式逼近。对至多两个素数结论无条件成立，更多素数可用[前述 Schanuel 推论](gamma_fredholm_centered_kronecker_zh.md)。

## 在全部素数上计数

对未扰动的原始乘积，只计 \(5\le p\le 2n\) 内非零剩余类，记个数为 \(N(n)\)。则无条件有
\[
 \lim_{X\to\infty}\frac1{\log X}\sum_{n\le X}\frac{N(n)}n
 =\sum_{p\ge5}\lambda_p<\infty.
\]
因为第一层 \(e=1\) 无偶数满足 \(p\le2n<p+1\)。每个 \(e\ge2\) 的窗口权重和至多为 \(2/p\)，层数至多 \(\log(2X)/\log p\)，可用收敛的 \(\sum_p1/(p\log p)\) 控制尾项。由同一尾估计及有限维分布，在上述 Schanuel 假设下 \(N(n)\) 的对数分布的概率生成函数为
\[
 \prod_{p\ge5}(1-\lambda_p+\lambda_p z),\quad 0\le z\le1 .
\]
此处只对未扰动网格作全素数尾估计。固定 \(p\) 的零密度例外不能自动对变化的素数求和。
