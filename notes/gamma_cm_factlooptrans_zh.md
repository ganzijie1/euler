# 归一化级数模素数后的超越性

沿用[局部系数比](gamma_cm_factloopratio_zh.md)中的 \(H=H_c\)。对任意素数 \(p\) 和任意 \(c\in\mathbb Z_p\)，\(\bar H_c\) 在 \(\overline{\mathbb F}_p(X)\) 上超越。研究动机来自 [Kramer-Miller 关于单个 Artin–Hasse 指数的工作](https://arxiv.org/abs/2404.06968)。这里直接处理带无限多个因子的乘积。

## 无参数部分

记 \(U=H_0\)。由对数系数
\[
 [X^n]\log U=p^{v_p(n)}/n^2
\]
知对 \(p\nmid d\)，有
\[
 U(X^d)=\prod_{\zeta^d=1} U(\zeta X)^d .
\]
先在特征零下取对数验证，再约化，所有单位根仍然互异。

假设 \(\bar U\) 代数，令 \(k=\overline{\mathbb F}_p\)，\(K=k(Y,\bar U(Y))\)，\(b=[K:k(Y)]\)。取任意素数 \(d>\max(p,b)\)，令 \(X^d=Y\)。指定展开处 \(Y\) 的赋值是 1，\(\bar U(Y)\) 的赋值是 0。因此 \(K(X)/K\) 是次数 \(d\) 的循环扩张。将乘积等式视为 \(k((X))\) 中的等式。

在 \(K(X)\) 上逐个加入 \(\bar U(\zeta X)\)，每步次数至多 \(b\)，故总次数与 \(d\) 互素。但该合成域含有 \(w=\prod\bar U(\zeta X)\)，其 \(d\) 次幂为 \(\bar U(Y)\)。因为含有全部 \(d\) 次单位根，\(w\) 在 \(K(X)\) 上次数为 1 或 \(d\)，只能为 1。并且 \(X\mapsto\zeta X\) 仅置换乘积中的因子，所以 \(w\in K\)。

于是 \(\bar U(Y)\) 在固定函数域中是任意充分大素数次幂，每个零极点的阶数都被所有这些素数整除，故为常数。这与一次项系数为 1 矛盾。

## 任意局部参数

若 \(\bar H_c=\bar U(1-X)^{-c}\) 代数，则
\[
 \frac{\bar H_c(X^d)}{\prod_{\zeta^d=1}\bar H_c(\zeta X)^d}
 =(1-X^d)^{(d-1)c}
\]
代数，其中 \(d>1,\ p\nmid d\)。所以 \((1-Y)^a\) 对 \(a=(d-1)c\) 代数。设这个幂级数为 \(f\)，取 \(0\le a_n<p^n\) 代表 \(a\bmod p^n\)。则 \(f/(1-Y)^{a_n}\) 在级数域里为 \(p^n\) 次幂。它在 \(k(Y,f)\) 内也是 \(p^n\) 次幂，因为在这个一元函数域中 \(Y\) 不是 \(p\) 次幂，故为 \(p\) 基。具体地，令 \(L=k(Y,f)\)，比较 \([L:k(Y)]\) 和 \([L^{p^n}:k(Y^{p^n})]\) 得 \([L:L^{p^n}]=p^n\)。而 \(1,Y,\ldots,Y^{p^n-1}\) 在 Laurent 级数的 \(p^n\) 次幂子域上线性无关，故是所需基。

在 \(Y=1\) 以上任取整数值赋值 \(v\)，得 \(v(f)\equiv a_n v(1-Y)\bmod p^n\)。令 \(n\to\infty\)，得 \(a=v(f)/v(1-Y)\in\mathbb Q\)。所以 \(c\in\mathbb Q\)，\((1-X)^{-c}\) 代数，从而 \(\bar U\) 代数，已知不可能。
