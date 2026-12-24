# 相邻二次幂逼近的移动系数与分母下界

令 \(j=\lfloor\log_2(N/3)\rfloor,\ b=2^j\)，
\[
 R_N=(j+1)A_N(b)-jA_N(2b).
\]
质量为一且对数消去。下文给出推导
\[
 \log\operatorname{den} R_N\ge(3/4-o(1))N\log N .
\]
这里的系数 j 随 N 变化。

## 素数条件

固定有理数 \(B>1\)，非零有理数 \(c_N\) 的分子分母绝对值为 \(N^{o(1)}\)。对固定 \(\epsilon>0\)，在 \(N^\epsilon\le P\le N^{1-\epsilon}\) 上一致有
\[
 \#\{P<p\le2P:B^{\lfloor N/p\rfloor}\equiv c_N\bmod p\}=o(P/\log P).
\]
延用[固定系数筛选](gamma_gregory_binomial_zh.md)，固定充分大的奇素数 \(\ell\)。若 \(p\equiv1\bmod\ell\)，记 \(i=\lfloor N/p\rfloor\bmod\ell\)。必要条件为 \(B^i/c_N\) 是模 p 的 \(\ell\) 次幂。若 B 自身不是 \(\ell\) 次幂，每个 p 至多有一个 i 满足这个必要条件。B 本身是 \(\ell\) 次幂且 \(p\equiv1\bmod\ell\) 的比例趋于 \(1/(\ell(\ell-1))\)，只涉及固定域。

设 \(S_i\) 为 \(p\equiv1\bmod\ell\) 且 \(B^i/c_N\) 是 \(\ell\) 次幂的素数集合。若能证明
\[
 \#\{p\in S_i\cap(P,2P]:\lfloor N/p\rfloor\equiv i\bmod\ell\}
 =\frac1\ell\#(S_i\cap(P,2P])+o(P/\log P),
\]
则对 i 求和，所需素数中 \(p\equiv1\bmod\ell\) 的比例上限至多 \(2/(\ell(\ell-1))\)。再对有限个大 \(\ell\) 做前文的筛选即得。这里无需对变化的 \(S_i\) 单独给出密度。

## 带有限阶特征的相位

在固定域 \(K=\mathbb Q(\zeta_\ell)\) 上，将 \(B^i/c_N\) 乘以一个有理数的 \(\ell\) 次幂，使之成为绝对值 \(N^{o(1)}\) 的非零整数 a。对次数一素理想，幂剩余条件的指示函数为 \(\ell^{-1}\sum_{j=0}^{\ell-1}\chi_a^j\)，其中 \(\chi_a\) 为 \(\ell\) 次幂剩余符号。由 [Kummer 扩张的导子与判别式](https://mathoverflow.net/questions/476006/conductor-of-the-hecke-character-power-residue-symbol/476027)，它是有限阶射线类特征，模可取为范数 \(N^{o(1)}\) 的理想。事实上非平凡时域的相对判别式整除 \(X^\ell-a\) 的判别式，平凡时仅须剔除坏素数。

对每个固定非零整数 s，沿用[完全分裂素数上的相位估计](gamma_gregory_splitphase_zh.md)，将理想权重乘以 \(\chi_a^j\)，相位取 \(sN/(\ell\,\mathrm N\mathfrak a)\)。说明一致性如下。

- 理想卷积分解中，该特征完全乘法，双线性型的系数绝对值界不变。
- 无权理想和所用的固定理想类代表 \(\mathfrak b\) 无需与模 \(\mathfrak f\) 互素。若 \(\mathfrak a\mathfrak b=(\alpha)\)，按 \(\alpha\bmod\mathfrak f\mathfrak b\) 分组，非互素项取零。互素时同组的 \(\alpha'/\alpha\) 在模的各处同余于一，故特征相同。K 全虚，无实符号条件。
- 在格坐标上按 \(q=\mathrm N\mathfrak f\) 逐坐标分组即可，因为 \(q\mathfrak b\subset\mathfrak f\mathfrak b\)。每条整数方向直线上的和变为至多 q 个等差数列和。用 \(Z/q\) 代替原长度参数 Z，j 阶导数参数相应乘 \(q^j\)。因 \(q=P^{o(1)}\)，原来固定的幂次节省仍保留，边界盒计数不变。

所以所有非零固定频率的和均为 \(o(P/\log P)\)，移除素幂和高剩余次数、用分部求和去掉对数权重与固定域情形相同。对长度 \(1/\ell\) 的区间用上下三角多项式逼近，误差以全部素数计，得到所需公式。

## 代回

这里 \(M_k=b^k(j+1-j2^k)\)。取 \(B=2,\ c_N=(j+1)/j\) 排除最高层消失，再套用[不进位两段](gamma_gregory_threequarters_zh.md)。末段 \(p>N^{1-\epsilon}\) 可以先略去，最后令 \(\epsilon\) 趋零。

## 所有中段两项组合

固定 \(0<\delta<1/2\)。若正整数 \(\delta N\le m<n\le(1-\delta)N\) 上存在质量一且对数消去的有理权重，则
\[
 m=b^j,\quad n=b^{j+h},\quad
 R=\frac{j+h}h A_N(m)-\frac jh A_N(n)
\]
其中 \(b\ge2,\ h\ge1\) 为整数。事实上两整数的素因子指数向量成比例，取公共本原向量即得。由 \(b^h\le(1-\delta)/\delta\)，只有有限种 \(b,h\)，且 \(j\asymp\log N\)。上文取 \(B=b^h,\ c_N=(j+h)/j\) 给出一致的 \(3/4\) 分母下界。

设 \(D=b^h,\ s=N-(1+D)m\)。两个余项同号，因为 m,n 同奇偶性。其绝对值之比满足
\[
 \frac{|e_n|}{|e_m|}=D^{-2-s}(1+O_{D,s}(N^{-1/2}))\quad(s\text{ 固定}).
\]
确实，[余项公式](gamma_gregory_frequency_zh.md)中的 \(o(1)\) 在固定内部区间上可以换成 \(O(N^{-1/2})\)。将提出主核后的因子用其极限近似，在内部紧集上代价为 \(O(1/N)\)，再用 Beta 分布的标准差与前因子的有界导数控制。端点指数小。利用 \(H(x)=H(1-x)\)，\(1-n/N=m/N+s/N\)，熵差乘 N 为 \(s\log D+O(1/N)\)。前因子之比趋于 \(1/D^2\)，误差 \(O(1/N)\)。

若 \(|s|\to\infty\)，熵差乘 N 的绝对值至少是 \(c_\delta|s|\)，符号与 s 相同。因为
\[
 \frac{H(Dx)-H(x)}{1-(D+1)x}
\]
在容许的紧区间上连续补值后严格为正。故只有 \(s=-2\) 时比值可趋于 1。这时
\[
 \gamma-R=e_m\left(1+\frac jh(1-e_n/e_m)\right)
 =e_m(1+O_\delta(\log N/\sqrt N)).
\]
从而全部中段两项组合一致满足
\[
 \log|\gamma-R|=-N\min(H(m/N),H(n/N))+O_\delta(\log N).
\]
原先 \(b=2,h=1,j=\lfloor\log_2(N/3)\rfloor\) 的特例始终 \(s\ge0\)，故充分大时 R 是上界。相反，取 \(N=3\cdot2^j-3\) 就是下界。无论哪侧，最简分母乘误差都趋于无穷。

[有理分数和球算术检查](verify_gamma_gregory_varyingratio.py)在 7 组底数与指数、每组 \(s=-3,\ldots,2\) 检查误差符号。初稿的余项前因子遗漏 \(1-u\)，现已根据积分展开和样本改正。\(s=-2\) 时，\(m=16,32,64,128,\ D=2\) 的 \((\gamma-R)/e_m\) 分别约为 \(0.870,0.920,0.953,0.973\)。
