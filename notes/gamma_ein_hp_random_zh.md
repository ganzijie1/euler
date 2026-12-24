# 线性组合后的既约分母

记 \(a\sim\alpha\log n\)，\(\alpha>0\)。取[整数导数列](gamma_ein_hp_tensor_zh.md) \(X,Y\)，前文的模素数秩证明对每个整数 \(a\ge3\) 适用。独立均匀取 \(c_h\in\{1,\ldots,M\},\ 0\le h<a,\ M=n^3\)。令
\[
 A=cX,\quad B=cY,\qquad R(c)=aH_n-B/A,\qquad Q=X_0 .
\]
以下结论不假设 \(\gamma\) 无理。对所有这些组合有
\[
 |R(c)-\gamma|\le\exp(-(C(\alpha)+o(1))n/\log n).
\]
事实上在[鞍点证明](gamma_ein_hp_optimal_zh.md)中将 \(F(z)\) 换为 \(F(z)\sum_h c_h(n-z)^h\)，整数点导数产生的附加项正是 \(Y\) 中的导数项并带负号。围道与外侧整数点上的多项式及其导数代价至多 \(\exp(O(\log^2 n))\)，分母至少是 \(Q\)。

令 \(d=\operatorname{den}(R(c)),\ b=\operatorname{den}(aH_n)\)。则
\[
 0\le\mathbb E\log(Ab/d)=O(\log n).
\]
特别地，以趋于 1 的概率，
\[
 \log d=\log Q+n+o(n).
\]
这里的概率只描述选取系数，未对常数的数位作随机性假设。

## 公因数

设 \(G=\gcd(A,B)\)。对每个素数 \(p\)，有两个坐标组成模 \(p\) 可逆的二阶子式。条件固定其他坐标，故 \(p^k\le M\) 时
\(\Pr(p^k\mid G)\le(1/p^k+1/M)^2\le4/p^{2k}\)。
这些素数幂对 \(\mathbb E\log G\) 的贡献为 \(O(1)\)。

把每个素数分配给一个满足 \(p\nmid X_i\) 的坐标 \(i\)。固定除 \(c_i\) 以外的坐标后，
\(D_i=X_i B-Y_i A\) 与 \(c_i\) 无关。若 \(D_i\ne0\)，只需计入 \(p^k\mid D_i\) 的大素数幂 \(p^k>M\)，每个至多对应一个 \(c_i\) 使 \(p^k\mid A\)。条件期望贡献至多 \(\log|D_i|/M\)。若 \(D_i=0\)，用 \(\log A\) 作界，此事件概率至多 \(1/M\)，因 \(D_i\) 至少有一个非零系数。由各项大小可知 \(\log A,\log(1+|D_i|)=O(n\log n)\)。对 \(i\) 求和，大素数幂共贡献 \(O(an\log n/M)=o(1)\)。

## 调和数分母

将 \(B/A\) 约分后分母为 \(A/G\)。两个既约分数相减时，分母乘积最多损失两分母公因数的平方，故
\[
 0\le\log(Ab/d)\le\log G+2\log\gcd(A,b).
\]
由于 \(b\mid\operatorname{lcm}(1,\dots,n)\)，对 \(p^k\mid b\) 用单坐标可逆性得 \(\Pr(p^k\mid A)\le2/p^k\)。因此第二项期望由 \(\sum_{p\le n}\log p/(p-1)=O(\log n)\) 控制。

最后 \(\log b=n+o(n)\)。上界由素数定理。下界固定正整数 \(J\)，对 \(n/(J+1)<p\le n\) 的大素数，\(pH_n\equiv H_{\lfloor n/p\rfloor}\not\equiv0\bmod p\)，因为仅有有限个非零调和数需考虑，且 \(p>a\)。再取 \(J\to\infty\)。由 \(Q\le A\le Ma n^{a-1}Q\) 和 Markov 不等式即得结论。

这排除了用一般的正整数小系数组合稳定得到所需分母上界的方案。特定的稀疏系数或依据递推精心选择的系数仍有可能例外。

## 相邻幂次的张量组合

取
\[
 S=X_a\otimes X_{a+1},\qquad T=(a+1)Y_a\otimes X_{a+1}-a X_a\otimes Y_{a+1}.
\]
沿用上述系数分布，在 \(a(a+1)\) 个坐标上独立取值，令 \(A=cS,B=cT\)。由于 \(a,a+1\) 互素，张量积基底中这两列仍在每个素数下独立。各坐标的误差估计由前面多项式论证逐项相乘相加得到
\[
 |B/A+\gamma|\le\exp(-(C(\alpha)+o(1))n/\log n).
\]
这里两幂次的 \(H_n\) 已消去。上面公因数论证仍适用，大素数幂贡献仅增至 \(O(a^2n\log n/M)\)。还可精确求出约分因子的极限分布。对任意固定 \(m\ge1\)，
\[
 \lim_{n\to\infty}\Pr(\gcd(A,B)=m)=\frac{1}{\zeta(2)m^2},\qquad
 \lim_{n\to\infty}\mathbb E\log\gcd(A,B)=-\frac{\zeta'(2)}{\zeta(2)}.
\]
事实上固定模数 \(q\)，系数向量模 \(q\) 与均匀分布的总变差距离至多 \(a(a+1)q/M\)，由中国剩余定理及各素数下满秩，输出模 \(q\) 渐近均匀。对有限素数集取各自赋值，极限为独立几何分布，尾概率为 \(p^{-2k}\)。对 \(p^k>J\) 的对数贡献由 \(4\sum_{p^k>J}(\log p)p^{-2k}+o(1)\) 控制，令 \(J\to\infty\) 即得两式。

因此约有 \(6/\pi^2\) 的组合完全不约分。若允许根据递推主动选择系数，该分布不能约束所选单点。
