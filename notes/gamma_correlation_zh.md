# 两个调和数小数部分的相关极限与有理分母

记 \(P(t)=\{t\}^2-\{t\}+1/6\)，取正整数 \(k\)，考察全有理数的统计量
\[
 A_k(N)=\frac1N\sum_{N<n\le2N}P(2nH_n)P(nH_{kn^2}).
\]
令 \(\alpha_k=\gamma-\log k\)。则
\[
 \lim_{N\to\infty} A_k(N)=
 \begin{cases}
  1/(180b^4),&\alpha_k=a/b\text{ 既约},\\
  0,&\alpha_k\text{ 无理}.
 \end{cases}
\]
特别地，原问题等价于 \(\liminf A_1(N)\le0\)。

## 误差分离

令 \(e(t)=\exp(2\pi it)\)。周期函数 \(P\) 的 Lipschitz 常数为 1，分部积分两次得 \(P(t)=\sum_{h\ne0} e(ht)/(2\pi^2 h^2)\)。由调和数展开
\[
 2nH_n=2n\log n+2n\gamma+1+O(N^{-1}),\quad
 nH_{kn^2}=2n\log n+n(\gamma+\log k)+O(N^{-1}).
\]
将主项代入。对傅里叶下标 \(h,l\) 满足 \(h+l\ne0\) 的项，相位二阶导数为 \(2(h+l)/x\)。由 [van der Corput 二阶导数估计](https://spectrum.library.concordia.ca/id/eprint/978881/4/ChicheLapierre_MSc_F2014.pdf#page=40)，归一化的和为 \(O(\sqrt{|h+l|/N})\)。因
\(\sum_{hl\ne0}\sqrt{|h|+|l|}/(h^2l^2)<\infty\)，总计得到
\[
 A_k(N)=\frac1{4\pi^4}\sum_{h\ne0}\frac1{h^4}\frac1N
 \sum_{N<n\le2N}e(hn\alpha_k)+O(N^{-1/2}). \tag{1}
\]
误差对 \(k\) 一致。固定 \(h\) 的内平均趋于 \(\mathbf1_{h\alpha_k\in\mathbb Z}\)，绝对收敛给出所述极限。两个单项平均也各为 \(O(N^{-1/2})\)，所以改成样本协方差不改变主项。

【无条件子列】若 \(\alpha_k\) 无理，取其收敛分母 \(N\)，将 \(\alpha_k\) 替换成收敛分数，(1) 的变化为 \(O(1/N)\)。有理相位在长度 \(N\) 的区间恰好走完一圈，主项为 \(1/(180N^4)\)。所以沿无穷子列 \(A_k(N)=O(N^{-1/2})\)。

## 以 OpenAI 的周期估计为前提

若 \(\gamma\) 有理，则每个固定 \(k\ge2\) 都有 \(A_k(N)=O_k(N^{-1/2})\) 对全体层成立。因为 \(\alpha_k\) 此时是无理的实曲线周期域元素，用 [OpenAI 的整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 给出的无理性指数 2，有 \(\|h\alpha_k\|\gg_k h^{-3/2}\)，(1) 的对角和为 \(O_k(N^{-1})\)。若能对某个固定 \(k\ge2\) 证明 \(\sqrt N|A_k(N)|\) 无界，也可推出 \(\gamma\) 无理。

未解决的是 \(k=1\) 的对角和是否趋零。二阶导数估计对这一项为零的二阶导数不起作用。

## 同一尺度上至多一个例外

仍以非零有理数对数的无理性指数 2 为前提。固定有限集合 \(F\subset\mathbb N_{>0}\)。存在绝对常数 \(C\)，对每个充分大的 \(N\)，在 \(F\) 中至多有一个 \(k\) 满足
\[
 |A_k(N)|> C N^{-1/2}.
\]
这一结论不需要假设 \(\gamma\) 属于任何周期域。更强地，对任意固定 \(1<\rho<2\)，从 \(N\) 到 \(N^\rho\) 的所有尺度中出现的例外下标 \(k\in F\) 合计至多一种。

先对任一尺度 \(X\) 提取例外对应的有理逼近。令 \(H=\lfloor X^{1/6}\rfloor\)。(1) 中 \(h>H\) 的正频率总贡献为 \(O(X^{-1/2})\)。若 \(1\le h\le H\) 且 \(\|h\alpha_k\|\ge1/(3H)\)，利用几何和得这部分合计 \(O(H/X)\)。其余 \(h\) 的最近整数为 \(a_h\)，各分数 \(a_h/h\) 相同，因为交叉乘积之差绝对值小于 \(2/3\)。约成 \(a/q\) 后有 \(h=tq\)，\(\|h\alpha_k\|=t\|q\alpha_k\|\)。所以剩余贡献至多为常数乘以
\[
 q^{-4}\min(1,1/(X\|q\alpha_k\|)).
\]
精确为零的距离按最小值等于 1 处理。因此例外必满足
\[
 q\ll X^{1/8},\qquad \|q\alpha_k\|\ll X^{-1/2}q^{-4}.
\]

若不同 \(k,l\) 分别在 \(N\le X\le Y\le N^\rho\) 例外，取相应分母 \(q,r\)，则
\[
 qr\|qr\log(l/k)\|
 \ll X^{-1/2}r^2q^{-3}+Y^{-1/2}q^2r^{-3}
 \ll N^{-1/2+\rho/4}+N^{-1/4}.
\]
右侧有固定幂次节省，而 \(qr\ll N^{(1+\rho)/8}\)。这与 \(\log(l/k)\) 无理且无理性指数为 2 矛盾。有限集合使起点可统一。

因此，若 \(k=1\) 满足例外条件的尺度最终覆盖全部大整数，则所有其他固定下标都只例外有限次。反过来，只要某一固定 \(k\ne1\) 无穷次例外，便可排除 \(\gamma\) 有理。当前估计也允许所有下标最终都不例外。
