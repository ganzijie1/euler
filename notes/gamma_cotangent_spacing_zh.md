# 一次项的行列式约束与截断阶的间隔

沿用[两倍截断](gamma_cotangent_cutoff_zh.md)。称整数 \(D\) 满足条件，若有次数至多 \(D\) 的整数值奇多项式 \(P\) 在截断 \(2D\) 时消去全部对数，\(A\ne0\)，且
\[
 \sum |b_d\eta(-d)\epsilon_{d,2D}|\le1.
\]
记 \(\rho=\log 3\)。这种多项式满足
\[
 |A|\ll e^{\rho D},\quad |b_1|\ll1,\quad
 \operatorname{den} b_1\mid\operatorname{lcm}(1,\ldots,D).
\]

若 \(D\le D'\le 1.17D\) 都满足条件，充分大时必有
\[
 b_1/A=b'_1/A',\qquad D'/D\le\frac{1+\rho}{2-(\rho-1)/2}+o(1).
\]
事实上对 \(D'<q\le2D\) 的素数，\(2A\equiv qb_1,\ 2A'\equiv qb'_1\bmod q^3\)，故
\(\Delta=2Ab'_1-2A'b_1\)
被 \(q^3\) 整除。乘以 \(\operatorname{lcm}(1,\ldots,D')\) 得到的整数绝对值对数至多 \((1+\rho+o(1))D'\)，若非零则至少 \(3(2D-D')+o(D)\)。因 \(1.17(4+\rho)<6\)，必为零。

对 \(2D<q\le 2D'\) 的额外素数，除去 \(v_q(2A')\ge3\) 的例外，同一三次同余给出 \(b'_1/A'\) 的赋值为 \(-1\)。对非例外素数，因 \(b_1\) 在 \(q\) 处整，\(2A\) 必被 \(q\) 整除。

记例外素数的对数和为 \(E\)。每个例外素数除去必有的一次因子外，至少多出两次因子，故 \(2E\le(\rho-1)D'+o(D')\)。于是
\[
 \rho D+o(D)\ge\log|2A|\ge D+2(D'-D)-E+o(D),
\]
得所列间隔。特别地，充分大时不能同时在两个相差比例为 \(1.08\) 至 \(1.17\) 的截断阶满足条件。

## 200 到 1000 的整数格检验

对 \(D\ge200\) 可用 \(|\epsilon_{d,2D}|\ge 3^{-d}/10\)。确实，主项至少 \(\log(3)3^{-d-1}/\zeta(2)>0.22\cdot3^{-d}\)。对 \(t\le\pi\) 用前文 \(f(t)<0.321\) 和 \(f(t)/t\le\pi/4\)，相对 \(3^{-D}\) 的误差至多 \(\pi^3(0.963)^D/(8\cdot0.321)\)。\(t\ge\pi\) 的余项与零点余项合计至多 \(6\cdot4^{-D}\)。因此有 \(|2A|\le20\cdot3^D,\ |b_1|\le120\)。

记 \(Q=\prod_{D<q\le2D}q,\ M=\operatorname{lcm}(1,\ldots,D)\)，则 \(s=2A/Q,\ y=M b_1\) 均为整数。上面两组同余要求
\[
 y\equiv M(Q/q)s\bmod q^2\quad(D<q\le2D),\qquad
 y\equiv2(M/q)Qs\bmod q\quad(D/3<q\le D).
\]
[整数格检验](../check_gamma_cotangent_spacing.py)将这些条件合成 \(y\equiv Rs\bmod m\)。写 \(X=120M,\ T=20\cdot 3^D\)，对格 \((QXs,Ty)\) 用整数 Gauss 约化。基向量 \(u,v\) 满足 \(\|u\|\le\|v\|\) 和 \(2|u\cdot v|\le\|u\|^2\)，故 \(u\) 是最短非零向量。另检验行列式绝对值为 \(QXTm\)。全部 801 个截断阶都满足 \(\|u\|^2>2(XT)^2\)，故不存在满足本篇条件的整数值奇多项式。这一检验针对绝对误差和至多 1 的特定构造，未排除误差相互抵消。
