# 连续三次非零整数差对素数整除比例的限制

使用[相邻整数差](gamma_mixed_carry_zh.md)中的 \(M_j,u_j,d_j\)，\(j\) 遍历素数幂。令 \(0<\alpha\le1\)，
\[
 D_j=\prod_{(1-\alpha)j<p\le j}p,\qquad
 G_j=\gcd(D_j,u_j),\qquad F_j=D_j/G_j .
\]
设 \(r>1\) 由
\[
 \alpha=(1+r)(1-r^{-2})
\]
唯一确定。以下推导待复核。若 \(\gamma\) 无理，则
\[
 \limsup_j\frac{\log F_j}{j}\ \ge\ \alpha\frac{r}{1+r}.
\]
这是对[两次比较](gamma_bernoulli_slide_zh.md)的加强，采用了所有素数幂下标。证明只需要 \(u_j=M_jx+O(1)\)、非零差出现无穷多次且归一化取值不回返。以下使用 \(1/2+o(1)\) 的误差保证最后一点。

## 两次非零整数差

反设存在 \(\delta>\alpha/(1+r)\) 使 \(\log G_j\ge\delta j\) 最终成立。选连续三个非零差的下标 \(a<b<c\)。记
\[
 u_b=(M_b/M_a)u_a+d_b,\qquad
 u_c=(M_c/M_b)u_b+d_c.
\]
有 \(0<|d_j|\le j\) 对充分大的这些下标成立。因此 \(G_b\) 中超过 \(a\) 的素数之积整除 \(d_b\)，且 \(\gcd(G_a,G_b)\mid d_b\)。先得 \(\delta b\le a+o(a)+O(\log b)\)，故 \(b=O(a)\)，同理 \(c=O(b)\)。再把两个集合并起来，除去对数和 \(O(\log b)\) 的素数后，并集包含在 \(((1-\alpha)a,a]\) 中。于是
\[
 \delta(a+b)\le\alpha a+o(a),\qquad
 \delta(b+c)\le\alpha b+o(b).
\]
故两相邻比都至多为 \(R+o(1)\)，其中 \(R=\alpha/\delta-1<r\)，并且必须有 \(R\ge1\)。

## 三次非零整数差

\(G_a,G_c\) 的公因子整除 \((M_c/M_b)d_b+d_c\)。该整数非零。否则 \(u_a/M_a=u_c/M_c\)，进而
\[
 |u_b-(M_b/M_a)u_a|
 \le 1/2+o(1)+(M_b/M_c)(1/2+o(1))<1,
\]
与 \(d_b\ne0\) 矛盾。故两端公因子的对数不超过 \(c-b+o(a)\)。三个集合的并除去对数和 \(O(\log c)\) 的素数后包含于 \(((1-\alpha)a,b]\)。容斥得
\[
 \delta(a+b+c)\le b-(1-\alpha)a+c-b+o(a).
\]
写 \(x=b/a,\ y=c/b\)。因 \((1-\delta)xy-\delta x\) 在 \(x,y\ge1,\delta\le1/2\) 时单调不减，上式推出
\[
 \delta(1+R+R^2)\le R^2-1+\alpha,
 \quad\text{即}\quad\delta\le1-R^{-2}.
\]
但 \(R<r\) 且 \(\delta>1-r^{-2}\)，矛盾。特别是 \(\alpha=1\) 时 \(r^3=r+1\)，所得下界约为 \(0.56984\)。若 \(\gamma\) 有理，\(F_j\) 受固定分母控制，故左端为零。
