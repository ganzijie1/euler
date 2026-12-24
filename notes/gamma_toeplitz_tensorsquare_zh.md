# 用原调和和中的平方倒数实现整数修正

沿用[二进制修正](gamma_toeplitz_tensorbinary_zh.md)的 \(k,p,x,M\)。令
\[
 n=p^{3k+2},\quad D=(p-1)^2\prod_{i=1}^k(p^{2i}-1)^2,\quad
 I=\{1\le i<n:p\nmid i\},\quad L=\operatorname{lcm}_{i\in I}i .
\]
取辅助坐标
\[
 z_i=\frac{M}{D^2 i^2}\quad(i\in I),\qquad
 \Delta=\sum_{i\in I}z_i=p^{-k^2+O_p(k+\log k)} .
\]
这里 \(1/i\) 是构成 \(U_{3k+2}\) 的原始项，\(D\) 是 \(W/c\) 所有系数的公分母。对向量 \((1,x,x^2,(z_i)_{i\in I})\) 的整数关系格，令 \(r=|I|\)。则
\[
 \lambda_{r+2}/M\to(\gamma+\gamma^2)^{-1},\qquad
 \Delta\lambda_{r+1}\to
 \begin{cases}0&\gamma\notin\mathbb Q,\\ \gamma/q&\gamma=a_0/q\text{ 既约}.\end{cases}
\]

## 整数修正的代价

由于 \(p\nmid DL\) 且 \(x\in M(DL)^{-1}\mathbb Z\)，\(c+bx+hx^2\) 可用 \(z_i\) 整数修正到零当且仅当 \(M\mid c\)。事实上 \(z_i\) 生成 \(\frac{M}{D^2 L^2}\mathbb Z\)，因为所有 \((L/i)^2\) 的最大公因数为一。

对每个允许的余差 \(R\)，修正所需的最大系数介于
\[
 |R|/\Delta\quad\text{和}\quad |R|/\Delta+n^2
\]
之间。先取所有系数相同的实解，再与任意整解相减。按自然顺序对每两个相邻下标 \(i,j\) 取 \(i^2e_i-j^2e_j\)。它们线性无关且张成实核。将差在此基下的坐标逐一四舍五入，扣除所得整数核向量。每个位置最多受两项影响，代价至多 \(n^2\)。这也给出 \(r-1\) 个高度至多 \(n^2\) 的独立关系。

现在 \(n^2=o(1/\Delta)\)，\(|x-\gamma|=o(\Delta)\)，\(1/\Delta=o(M)\)。故二进制修正证明中的两次极限全部保留。这一改动仍使用了额外坐标，已将其限定为原始求和项的平方乘同一有理因子。

## 最少需要多少个下标

若仍用同一比例的平方倒数，保留 \(1\) 和每个素数 \(\ell<n,\ell\ne p\) 的最大下标幂 \(\ell^{e_\ell}<n\) 即可。最小公倍数不变，用新集合重算 \(\Delta\) 后，两次极限不变。事实上所有这些幂都大于等于 \(\sqrt n\)（小素数用 \(\ell^{e_\ell}\ge n/\ell\)），所以 \(\Delta\sim M/D^2\)。

反过来，若一个子集 \(J\subset I\) 允许两条 \(c=0\)、投影 \((b,h)\) 线性无关、高度至多 \(\exp(o(n))\) 的关系，则
\[
 |J|\ge (1-o(1))n/\log n.
\]
取既约分母 \(B\) 的素因子 \(\ell\) 不整除 \(D\) 也不整除 \(J\) 中任何一个整数。对两式消去 \(h\)，行列式乘 \(x\) 在 \(\ell\) 处整，故行列式被 \(\ell\) 整除。非零行列式对数为 \(o(n)\)，而 \(\log D=o(n)\)。由 \(\log B=n+o(n)\) 且高次幂贡献 \(o(n)\)，余下的素因子对数之和至少为 \(n-o(n)\)。每个下标可承担的对数至多 \(\log n\)，即得下界。故上述保留方法在主项上最优。
