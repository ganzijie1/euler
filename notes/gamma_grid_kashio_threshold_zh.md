# 只要求指数为整数时的精确模素数阈值

取 \(p\ge5,\ h\ge1,\ q=p^h,\ P=q/p,\ Q=qT,\ p\nmid T\)。令 \(f(j)=F_p(1+j/Q)\)，采用[局部对数](gamma_polynomial_local_zh.md)。在非负整数上取前向差分。则
\[
 \Delta^q f(j)\equiv T^{-1}\mathbf1_{P\mid j}\pmod p .
\]
这个同余包括左边在 \(p\) 处整的断言。单独的 \(f(j)\) 可能不整。

## 差分计算

记
\[
 B_h(j)=\begin{cases}
 j(\log_p j-1)& q\nmid j,\\
 0&q\mid j .
 \end{cases}
\]
由局部展开，在模 \(p^{h+1}\) 意义下有 \(Q f(j)\equiv B_h(j)-j\log_p T\)。线性项被差分消去。要证
\(\Delta^q B_h(j)\equiv q\mathbf1_{P\mid j}\bmod p^{h+1}\)。

当 \(h=1\) 时，\(B_1(j)\equiv-j\bmod p\)，且 \(B_1(j+p)-B_1(j)\equiv0\bmod p^2\)，由对数的一阶展开得到。差分中间各项的二项式系数被 \(p\) 整除，可以用 \(-j\) 替代函数。由于线性函数的差分为零，中间项的贡献为 \(p\bmod p^2\)。

当 \(h\ge2\) 时，单位下标上的部分补零到全体整数，其 \(q\) 阶差分至少有 \(P\ge h+1\) 阶。这是[单位球差分估计](gamma_fredholm_local_zh.md)用于 \(j(\log_p j-1)\) 的情形。对剩余项，若 \(p\nmid j\)，遇到非零贡献的 \(j+i\) 都满足 \(p\mid j+i\)，从而 \(p\nmid i\)，\(\binom qi\) 被 \(q\) 整除，且 \(p\mid B_h(j+i)\)。

若 \(j=pb\)，利用 \(B_h(pk)=pB_{h-1}(k)\) 及
\[
 \binom q{pi}\equiv\binom Pi\bmod p^h
\]
得到递推。该二项式同余由提取 \(\prod_{1\le k<pi}(1-q/k)\) 中 \(p\mid k\) 的因子即得。故 \(\Delta^q B_h(pb)\equiv p\Delta^P B_{h-1}(b)\bmod p^{h+1}\)，归纳完成。

## 对最小公分母的后果

令 \(Q=L_d,\ 5\le p\le d\)，故 \(q\le d<pq\)。取任意整数指数，要求对次数至多 \(d\) 的多项式精确求负导数，节点均为非负的 \(j/Q\)。现在不要求每个指数乘节点为整数。其局部值记作 \(X_p\)。则
\[
 \begin{cases}
 X_p\equiv0\bmod p & d\ge q+P-1,\\
 X_p\bmod p\text{ 可任取} & q\le d<q+P-1 .
 \end{cases}
\]
因为模 \(p\) 的函数 \(\mathbf1_{P\mid j}\) 具有周期 \(P\)，且 \(\Delta^{P-1}\mathbf1_{P\mid j}=1\bmod p\)，\(\Delta^P\mathbf1_{P\mid j}=0\bmod p\)。故可见的最后一阶为 \(q+P-1\)。所有整数指数方案与[前向求导公式](gamma_grid_minimal_residue_zh.md)之差都是次数大于 \(d\) 的差分在零点的整系数组合，由 Newton 公式即可。前向方案在模 \(p\) 下为零。若最后一阶大于 \(d\)，加入该阶差分的整数倍即可达到所需剩余类。这个差分在实端的绝对值为 \(\exp(-d^2+o(d^2))\) 或更小，由 Taylor 展开估计。

这给出局部模型中不依赖单项整性的一段强制消失区间。实极限为有理数时仍未得到它与局部剩余类相同的结论。
