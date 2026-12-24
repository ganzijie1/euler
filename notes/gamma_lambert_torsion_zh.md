# 乘法坐标的单位根取值与一阶比较

固定 \(p\ge5,\ r\in\mathbb Q\cap\mathbb Z_p^\times\)，令
\(\lambda=(p-1)(\gamma_p-r)\)。沿用[乘法坐标](gamma_lambert_amice_zh.md)的 \(A(T)\)。取阶为 \(p^h\) 的单位根 \(\xi\)，记
\[
 \alpha=\xi^r,\qquad\beta=\xi^\lambda,\qquad
 \chi(a)=\xi^{\log_p a}\quad(p\nmid a).
\]
指数只按模 \(p^h\) 取值。对 \(h\ge2\)，这是导子恰为 \(p^h\) 的偶特征，因为 \(\log_p(1+p^{h-1})\equiv p^{h-1}\pmod{p^h}\)。对 \(h=1\) 它是模 \(p\) 的主特征。

## 用相同有限阶权重的两个函数

在复端取
\[
 D_\xi(z)=\alpha e^{rz}\frac{-z L(1-z,\chi)}{1-\beta p^{z-1}},
\]
即正整数 \(p^k a,\ p\nmid a\) 的权重为 \(\alpha\beta^k\chi(a)\)。局部端在单位根附近展开 \(A(\xi e^z-1)\)，记作 \(D_{\xi,p}(z)\)。由单位平均有
\[
 D_{\xi,p}(z)=
 \alpha e^{rz}\frac{p-1}{p-\beta e^{\lambda z}}
 \frac p{p-1}\sum_{a\in(\mathbb Z/p^h)^\times}\chi(a)B_{a,p,0}(z),
\]
其中 \(B_{a,p,0}\) 如[插值分支](gamma_lambert_branches_zh.md)。此式由有限平均在 \(\xi e^z-1\) 处展开得到，逐项极限可由乘法坐标笔记中的一致系数界及内圆盘上的收敛交换。

两端常数项均为 \(h=1\) 时的 \(\alpha(p-1)/(p-\beta)\)，以及 \(h\ge2\) 时的零。由于 \(\lambda\equiv r\bmod p\)，在 \(h=1\) 时 \(\alpha=\beta\)。

## 一阶项

对 \(h=1\)，直接求导得
\[
 \frac{D'_\xi(0)}{D_\xi(0)}
 =r-\gamma+\frac{p(\beta-1)}{(p-1)(p-\beta)}\log p,
\qquad
 \frac{D'_{\xi,p}(0)}{D_{\xi,p}(0)}
 =\frac{p(\beta-1)}{(p-1)(p-\beta)}\lambda.
\]
故在假设 \(\gamma=r\) 下，用对数分支 \(\log_p^*p=\lambda\) 可以保留这个公式。在 \(h\ge2\) 时，
\[
 D'_\xi(0)=-\frac{\alpha p}{p-\beta}L(1,\chi).
\]
局部公式相同，只需将 \(L(1,\chi)\) 的分圆对数公式中的复对数换为局部对数。理由是非主特征消去共同常数，[局部对数公式](gamma_dwork_diamond_zh.md)给出其余各项。由于特征非主，所用的分圆数可全部写成单位之比。

因此如果假定 \(\gamma=r\)，所有这些一阶公式在同一分支下彼此相容。若额外要求 \(\log_p p=0\) 而保持主特征公式，\(h=1\) 的右端会被迫为零，但 \(\beta\ne1\) 且 \(\lambda\) 为单位。问题仍在于怎样独立确定该分支。
