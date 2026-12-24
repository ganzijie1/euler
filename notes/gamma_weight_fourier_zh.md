# 原始 Gamma 函数的 Fourier 系数与权重导子

采用[有理点权重](gamma_weight_tangent_zh.md)的条件。可将其中的 \(\partial_A\) 延拓为复数域上的指数导子，从而
\[
 \partial_A\log\Gamma(x)=c_A(x)\quad(x\in\mathbb Q_{>0}).
\]
这里使用[相对 Schanuel 预印本第 7 节和定理 9.2](https://hexagonmath.org/pdf/2612.01535v1#page=14)中的指数代数独立性。具体而言，取所有有理点 Gamma 值和奇数阶 ζ 值在 \(E\) 上的一个超越基子集。其每个有限子集的微分模指数微分关系后仍独立。故可在此商向量空间上指定这些基元的导数，再补基并作线性延拓。对应的导子满足指数链式法则，在代数扩张上由可分性确定。

## 两种 Fourier 系数

置 \(\omega=2\pi k,\ k\ge1\)。有
\[
 I_k=\omega\int_0^1\log\Gamma(x)\sin(\omega x)\,dx
 =\gamma+\log\omega.
\]
由 Euler 极限，取 \(\log N!+x\log N-\sum_{j=0}^N\log(x+j)\) 代替被积函数中的 \(\log\Gamma(x)\)。消去 \(-\log x\) 后一致收敛。乘以正弦并积分得到
\[
 -\log N-\omega\int_0^{N+1}\log t\sin(\omega t)\,dt
 =\log((N+1)/N)+\gamma+\log\omega-\operatorname{Ci}(\omega(N+1)).
\]
最后一步由分部积分及余弦积分在零点的展开。令 \(N\to\infty\) 即得公式。

相应有理网格和为
\[
 S_{k,q}=\frac{2\pi k}{q}\sum_{j=1}^{q-1}\log\Gamma(j/q)\sin(2\pi kj/q)
 \longrightarrow I_k.
\]
当 \(q\) 与 \(A\) 互素时，\(c_A(j/q)=(\{Aj/q\}-j/q)/(A-1)\)。故
\[
 \lim_{(q,A)=1,\ q\to\infty}\partial_A S_{k,q}
 =\frac{1-A\mathbf1_{A\mid k}}{A-1}.
\]
只需分别对 \(x,\{Ax\}\) 积分。后者把单位区间切成 \(A\) 段后用单位根求和。

因此
\[
 S_{1,q}-S_{A,q}\longrightarrow-\log A,\qquad
 \partial_A(S_{1,q}-S_{A,q})\longrightarrow\frac{A}{A-1}.
\]
而 \(-\log A\) 被所有指数导子消去。这个例子完全使用原始 Gamma 函数和互素网格。它排除了对所有固定 Fourier 频率同时交换极限的规则。对单个频率仍需单独分析。

## 有限网格精确公式

令 \(q>k,\ (q,A)=1\)，\(r\) 为 \(A^{-1}k\bmod q\) 的最小正代表。对等比级数求导给出
\[
 \partial_A S_{k,q}=\frac{\pi k}{q(A-1)}
 \left(\cot\frac{\pi k}{q}-\cot\frac{\pi r}{q}\right).
\]
若 \(A\mid k\) 则 \(r=k/A\)，极限为 \(-1\)。若 \(A\nmid k\)，则 \(r=(k+lq)/A,\ 1\le l<A\)，第二项乘以 \(1/q\) 后趋于零。

## 解析形式与别名项

对 \(|x|<1\) 定义偶解析函数
\[
 R(x)=\pi x\cot(\pi x)(\gamma+\log(2\pi))
 +2\sum_{j\ge1}\left(H_{2j-1}\zeta(2j)+\zeta'(2j)\right)x^{2j}.
\]
在 \(0<k<q\) 时有精确公式
\[
 S_{k,q}=R(k/q)+\log(k/q)+(\pi k/q)\cot(\pi k/q)\log q .
\]
证明时取 \(\log\Gamma(x)\) 的正弦部分，系数由上节积分给出。该级数在每个内部点按普通部分和收敛，可用系数的最终单调性、Dirichlet 检验及 Fourier 级数的局部收敛定理。与网格正弦相乘并求和后，只剩正整数频率 \(lq+k\) 与 \(lq-k\)，两族符号相反。令 \(x=k/q\)，得到
\[
 \gamma+\log(2\pi k)+
 x\sum_{l\ge1}\left(\frac{\gamma+\log(2\pi q)+\log(l+x)}{l+x}
 -\frac{\gamma+\log(2\pi q)+\log(l-x)}{l-x}\right).
\]
两族按同一 \(l\) 配对，截断边界项趋于零。常数部分用余切的部分分式，剩余部分按 \(x/l\) 展开并绝对求和，即得所述等式。若 \(2k=q\)，两族重合，网格和为零，公式仍成立。

由此 \(R(x)-R(Ax)\) 在零点解析且有至少二阶零点。沿 \(x=1/q,\ (q,A)=1\) 其导子却趋于 \(A/(A-1)\)，因为新增对数和三角因子在 \(E\) 中。这里没有额外修改 Gamma 函数，也没有引入随样本指定的近似有理数。
