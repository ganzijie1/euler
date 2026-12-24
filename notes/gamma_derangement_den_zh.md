# 错排展开的三阶递推和典型既约分母

写 \(D_n=n!(n+1)!\)（本页不以此符号代表错排数）。令
\[
 X_n=D_n\sum_{j=0}^n\frac{(1-j)Q_j}{D_j},\qquad
 Y_n=D_n\sum_{j=0}^n\frac{(1-j)P_j}{D_j}.
\]
则在自然密度一的下标上
\[
 \log\operatorname{den}(X_n/D_n)\sim2n\log n .
\]
因此[两组有理系数](gamma_derangement_laguerre_zh.md)即使同时约分，典型公分母的主项也不会降低。

## 递推与行列式

两列均为整数，且
\[
 X_n=n(n+1)X_{n-1}+(1-n)Q_n,\quad X_0=1 .
\]
将 \(X,Q\) 换成 \(Y,P\) 得另一式。又由[非齐次递推](gamma_ein_hp_gap_zh.md)，
\[
 X_n=(n+1)(p_{n+1}Q_n-p_nQ_{n+1}),\quad
 Y_n=(n+1)(p_{n+1}P_n-p_nP_{n+1}).
\]
直接代入初值和递推即可。

## 模素数的零点

对任意素数 \(p\)，由 \(Q_n=\sum_l\binom nl^2 l!\) 有 \(Q_{n+p}\equiv Q_n\)。上面的一阶递推给出 \(X_{n+p}\equiv X_n\bmod p\)，因 \(X_p\equiv Q_p\equiv1\)。一个周期中 \(X_n\) 有 \(O(p^{3/4})\) 个零点。

为证明此界，设 \(0\le x<x+h<x+k<p\) 均为零点。写 \(L_0=(1,0), L_1=(0,1)\)，用
\[
 L_{i+1}=2(x+i+1)L_i-(x+i)^2L_{i-1}
\]
表示 \(Q_{x+i}=L_i(Q_x,Q_{x+1})^t\)。向量 \((Q_x,Q_{x+1})\) 模 \(p\) 非零，可倒推至 \(Q_0\)。两次从零点递推到下一个零点，得到消去同一非零向量的两行
\[
 \sum_{i=1}^h A_{i,h}L_i,\qquad
 \sum_{j=h+1}^k A_{j,k}L_j,\qquad
 A_{i,h}=(1-x-i)\prod_{s=i+1}^{h}(x+s)(x+s+1).
\]
行列式作为 \(x\) 的整数多项式非零。对 \(i<j\)，\(\det(L_i,L_j)\) 的次数为 \(i+j-1\)，首项系数为 \(j-i\)。事实上相邻时行列式是 \(\prod_{s=1}^i(x+s)^2\)，再对第二行递推，首项满足二阶等差递推。故双和的每项次数为 \(2h+2k+1-i-j\)，唯一最高次项来自 \(i=1,j=h+1\)，首项系数为 \(h\)。模 \(p\) 仍非零。

令 \(T=\lfloor p^{1/4}\rfloor\)。连续三个零点中首尾距离不超过 \(T\) 者，依上式按 \(h,k\) 求和至多 \(O(T^3)\) 组。其余三元组至多 \(2p/T\) 组，因每个间距只计两次。得到零点界。

## 约分

固定 \(\epsilon>0\)，对 \(N^\epsilon<p\le N\)，在 \(N\le n\le2N\) 中约去该素数的下标比例至多 \(O(p^{-1/4})\)。在这些下标即使损失该素数的全部贡献，平均损失也至多
\[
 O\left(N\sum_{p>N^\epsilon}\frac{\log p}{p^{5/4}}\right)=o(N).
\]
小于 \(N^\epsilon\) 的素数总贡献至多 \((2\epsilon+o(1))n\log n\)，大于 \(N\) 的素数贡献为 \(O(N)\)。用 Markov 不等式后令 \(\epsilon\) 充分小即得结论。
