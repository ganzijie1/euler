# 有理假设下指数小积分强制的整除性

采用[互素判据](gamma_period_shifted_primitive_zh.md)的移位整数基，但允许任意整数 \(a=C(1), b=B(1)\)。若 \(\gamma=u/v\) 既约、范数 \(\eta\le e^{-\lambda N}\)，其中 \(\lambda>0\) 固定，则存在仅依赖 \(\lambda\) 的 \(c>0\)，在 \(N\) 充分大时
\[
 \prod_{p\le cN,\ p\ \mathrm{prime}}p\mid b.
\]
这里的 \(b\) 不必非零。若 \(b\ne0\)，其绝对值至少指数增长。

令 \(x=z-1,\ F=C(z)+(\log z-u/v)B(z)\)。按前文的矩估计和柯西公式，第 \(j\) 项绝对值至多
\(e^{O(j)}(N/j)^j\eta\)，分母整除 \(v\operatorname{lcm}(1,\ldots,j)\)。故取足够小的 \(c>0\) 即知 \(F\equiv0\bmod x^{\lfloor cN\rfloor+1}\)。对 \(p\le cN\) 且 \(p\nmid v\)，看第 \(p\) 项即得 \(p\mid b\)。若 \(p\mid v\)，由 \(F\) 的常数条件 \(a=bu/v\) 也可得出。

## 固定素数的高次整除

固定任意素数 \(p\)，写 \(K=\lfloor cN\rfloor\)，\(f(x)=vB(1+x)\)。则 \(\log(1+x)f(x)\) 前 \(K+1\) 项均为 \(p\) 进整数。若 \(b\ne0\)，令 \(k=v_p(vb)\)。下述初等估计给出 \(p^k\gg_p K/(1+\log K)\)。

取 \(M=p^{k+1}\)，给幂级数项 \(a_jx^j\) 赋权 \(v_p(a_j)+j/(2M)\)。积的最小权等于两因子的最小权之和，且达到最小值的最小下标也相加，因为该处只有一对最小权能贡献。两因子在此权下均趋于无穷。\(f\) 的最小权不超过 \(k\)，相应最小下标至多 \(2kM\)。对数级数只需比较 \(p^l\) 次项，权为 \(-l+p^l/(2M)\)。在 \(l=k+1\) 处为 \(-k-1/2\)，且最小值的最小下标至多 \(2M\)（\(p=2\) 时取 \(2M\)，\(p=3\) 时可取 \(M\)）。故积在某一不超过 \(2(k+1)M\) 的下标有负权，矛盾除非
\[
 K<2(k+1)p^{k+1}.
\]
这给出所述估计。

## 固定奇偶性的等价判据

取
\[
 \Xi_N=\min\{\|P\|:\deg C,\deg B\le N,\ C,B\in\mathbb Z[z],\ B(1)\text{ 为奇数}\}.
\]
这里 \(P\) 仍在移位基中。则
\[
 \gamma\notin\mathbb Q
 \quad\Longleftrightarrow\quad
 \liminf N^2\Xi_N=0
 \quad\Longleftrightarrow\quad
 \limsup N^{-1}\log(1/\Xi_N)>0.
\]
若 \(\gamma=u/v\)，积分非零时下界为 \(1/v\)。若积分为零，则 \(v\) 必为奇数。看 \(C+(\log z-\gamma)B\) 在 \(z=1\) 的二次系数，它是分母整除 \(v\) 的数减去 \(B(1)/2\)，绝对值至少 \(1/(2v)\)。由二阶矩界 \(\Xi_N\gg_v N^{-2}\)。若 \(v\) 奇，取互素对 \((u,v)\)，[一致上界](gamma_period_shifted_uniform_zh.md)也给出 \(\Xi_N\ll_v N^{-2}\)。若 \(v\) 偶，取奇数解 \(bu\equiv-1\bmod v\)，用固定系数对 \((a,b)\) 的范数逼近得 \(\Xi_N\to1/v\)。

若 \(\gamma\) 无理，无穷多个连分数收敛分母为奇数，否则相邻分母不互素。按[互素判据](gamma_period_shifted_primitive_zh.md)可得无穷多次指数衰减。这把非零性的要求化为单个线性模 2 条件。
