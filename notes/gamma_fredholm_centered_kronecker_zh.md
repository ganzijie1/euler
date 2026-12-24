# 用 Schanuel 的对数独立性对齐各素数的阶数

假设 [OpenAI 的 Schanuel 预印本](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)所陈述的 Schanuel 猜想结论。对每个 \(p\ge5\) 任取 \(\xi_p\in\mathbb Z_p\)。存在公共子序列 \(n\to\infty\)，只用节点 \(1,\ldots,n\) 和原分母 \(B=D_n\)，改变[对称乘积](gamma_fredholm_centered_zh.md)的整数指数，使
\[
 X_p\to\xi_p,\qquad
 \log|\log P-\gamma|=-4n^2+o(n^2),\qquad
 \sum_{j=1}^n |a_j|=(1+o(1))BH_n/2 .
\]
这里 \(a_j\) 是 Gamma 比值的指数，\(X_p\) 取[模型对数](gamma_fredholm_centered_window_zh.md)。原来的多项式求导公式仍精确到次数 \(2n-o(n)\)。同时指定至多两个素数时，结论无条件成立。

## 一个单位方向

固定 \(p\ge5,\ q=p^e,\ A=q/p,\ e\ge2\)，置 \(m=(q+A)/2\)。设 \(m\le n,\ 2n<pq\)。此时
\[
 X_{m,p}(B)\equiv0,\qquad X_{m-1,p}(B)\equiv1\pmod p
\]
由[缩放后的区间公式](gamma_fredholm_centered_scale_zh.md)得到，因为 \(2(m-1)\ge q\)，且 \(v_p(B)=e\)。对 \(j\le m\) 令
\[
 v^{(m)}_j=(-1)^{m-j}\frac jm\binom{2m}{m-j}
 =(-1)^{m-1}m\binom{2m}m(w_{m,j}-w_{m-1,j}),
\]
其余补零。该方向为整数向量，消去到 \(2m-2\) 次的所有奇次矩。由于 \(m=(p+1)p^{e-1}/2\)，计算 \(m+m\) 恰进位一次，所以 \(v_p(m\binom{2m}m)=e\)。方向的模型对数为
\[
 U_{m,p}=(-1)^{m-1}\frac{m\binom{2m}m}{B}
 (X_{m,p}(B)-X_{m-1,p}(B))\in\mathbb Z_p^\times .
\]

## 同时选取下标

给定有限素数集 \(S\) 和 \(0<\delta<1/4\)。各 \(\log p\) 在有理数上线性无关，指数均为代数数。Schanuel 的结论使这些对数在有理数上代数独立，从而各 \(1/\log p\) 线性无关。若只有两个素数，由唯一分解即可。由连续形式的 Kronecker 稠密定理，可取任意大的实数 \(T\)，使每个 \(p\in S\) 都有整数 \(e_p\ge2\) 满足
\[
 \delta/3<T-\log((p+1)/2)-(e_p-1)\log p<2\delta/3 .
\]
取 \(n=\lfloor e^T\rfloor\)，则 \(m_p=(p+1)p^{e_p-1}/2\) 都满足 \(n e^{-\delta}<m_p\le n,\ 2n<p^{e_p+1}\)。所以每个素数都有自己的单位方向。

## 整数系数与实端

在原始指数上加 \(\sum_{p\in S}b_p v^{(m_p)}\)。固定精度 \(k\)。在 \(p\) 处令 \(b_p\equiv(\xi_p-X_{n,p}(B))/U_{m_p,p}\bmod p^k\)。在其他 \(l\in S\) 处令该系数为零模 \(l^{k+v_l(B)}\)。因为单个节点的模型值赋值至少为 \(-v_l(B)\)，这些条件足够。中国剩余定理给出绝对值至多 \(\prod_{p\in S}p^k(2n)^{|S|}\) 量级的代表。可按每个方向的符号选择非零代表，使实端贡献与原始误差同号。

固定 \(S,k,\delta\) 时，额外指数绝对值和至多为 \(n^{O_{S,k}(1)}4^n=o(B)\)。由[整数高阶差分公式](gamma_fredholm_centered_sharp_zh.md)，每个方向的实端对数为正，且对数的对数为
\[
 -(2m_p-1)\log B+O(n\log n).
\]
因此误差的绝对值至少为原误差，至多为 \(\exp(-4e^{-\delta}n^2+o(n^2))\)。逐阶段增加有限素数集和精度，令 \(\delta\to0\)，每次取足够大的 \(n\) 吸收此前的固定常数，即得结论。

此处 Schanuel 只用于安排下标。它说明在这套局部模型中，哪怕保留完整网格、最小公分母及几乎全部低阶矩，仍不能凭实端收敛速度传递有理关系。
