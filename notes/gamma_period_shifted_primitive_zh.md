# 互素条件下最短移位对数积分与无理性指数

取[移位整数基](gamma_laplace_integer_order_zh.md)，令
\[
 \Lambda_N=\min_{\gcd(a,b)=1}D_N(a,b)
\]
允许任意整数对，包括 \(b=0\)。这里取绝对值积分，允许被积函数变号。有限维空间中范数等价，故最小值可达且为正。下述推导待复核。
\[
 \begin{aligned}
 \gamma\notin\mathbb Q
 &\iff \limsup_N N^{-1}\log(1/\Lambda_N)>0,\\
 \gamma\text{ 无理且无理性指数有限}
 &\iff \liminf_N N^{-1}\log(1/\Lambda_N)>0 .
 \end{aligned}
\]

## 两个正方向

若无理，用无限多互素收敛分数 \(a/b\) 使 \(\delta=|a-b\gamma|<1/b\)。在[一致范数上界](gamma_period_shifted_uniform_zh.md)中取 \(N=\lceil C\log b\rceil\)，常数 \(C\) 足够大，则 \(\Lambda_N\ll b^{-1}\)。

若另有有限无理性指数，则有 \(L>0\) 使充分大 \(b\) 满足 \(|a-b\gamma|\ge b^{-L}\)。对每个 \(N\) 用 Dirichlet 逼近，约分后有 \(b\le e^{cN/3},\ \delta\ll e^{-cN/3}\)，其中 \(c>0\) 取一致范数界中的常数。故 \(b\gg e^{cN/(3L)}\)，一致上界给出指数衰减。

## 排除有理数

若 \(\gamma=a/b\) 既约，则差值绝对值小于 \(1/b\) 的互素整数对仅有正负该对。由[第一处不整阶](gamma_laplace_integer_order_zh.md)，其范数下界为固定反幂。

## 排除 Liouville 数

若 \(\gamma\) 为 Liouville 数，可取互素对使 \(T=-\log|a-b\gamma|\) 满足 \(T/\log b\to\infty\)，置 \(N=\lfloor\sqrt{T\log b}\rfloor\)。于是 \(\log b=o(N),\ N=o(T)\)。记候选函数 \(P\) 的范数为 \(\eta\le1\)，两系数多项式为 \(C,B\)。由[逐极点取值](gamma_period_integer_log_gap_zh.md)有 \(\|B\|_{\ell^1}\le e^{O(N)}\)。若其积分绝对值小于 \(1/(2b)\)，则
\[
 |b C(1)-a B(1)|\le b\eta+e^{-T}|B(1)|.
\]
上式在 \(\eta<1/(2b)\) 时强制两对成比例，互素性迫使相等至多差一个符号。

取最小不整除 \(b\) 的素数 \(p\)，由素数乘积的指数增长有 \(p=O(1+\log b)=o(N)\)。在 \(z=1+x\) 处看 \(C+(\log z-a/b)B\) 的 \(x^p\) 项。只有 \(B(1)/p\) 带素数 \(p\) 的分母，故此项非零，绝对值至少 \(1/(bD_p)=e^{-o(N)}\)，这里 \(D_p=\operatorname{lcm}(1,\ldots,p)\)。换回 \(\gamma\) 的代价至多 \(e^{-T+O(N)}\)。

在 \(|x|=p/N\) 上，用[范数尾界](gamma_laplace_integer_order_zh.md) \(t>C N\) 时 \(e^{-t}|P(t)|\le e^{-t/2}\eta\)，得
\[
 |C(z)+(\log z-\gamma)B(z)|
 =\left|z^{-1}\int P(t)e^{-t/z}dt\right|
 \le e^{O(p)}\eta .
\]
柯西系数界再乘 \((N/p)^p=e^{o(N)}\)，故 \(\eta\ge e^{-o(N)}\)。对 \(\eta\ge1/(2b)\) 的情形同样成立。这证明所需子列下界。

## 数值例子

[短向量程序](../search_gamma_period_log_short.py)在 run(40,True) 中以移位基搜索并筛互素对，再以区间运算核验。得到
\[
 (a,b)=(193755551046679445289517748,\ 335672717890863508689890369).
\]
其绝对值积分小于 \(7.92\cdot10^{-16}\)，带符号积分的绝对值小于 \(5.75\cdot10^{-18}\)。范数上界用柯西不等式，平方上界是 \((N+1)\int P(t)^2e^{-(2-1/(N+1))t}dt\)。这个例子不证明无限次的指数衰减。
