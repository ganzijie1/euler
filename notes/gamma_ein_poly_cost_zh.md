# 整系数多项式中的任意固定次幂

令 \(U=e^{-x},\,Y=\operatorname{Ein}(x)\)。固定 \(P\in\mathbb Z[x,U,Y]\)，假定 \(h=\deg_Y P>0\)。定义 \(C_P(D,k)\) 为使
\[
 C P(x,e^{-x},\operatorname{Ein}(x))+B(x,e^{-x})=O(x^k)
\]
可由某个总次数至多 \(D\) 的整系数 \(B\) 实现的最小正整数 \(C\)。则对 \(200\sqrt{k}\le D\le k\) 有
\[
 \log C_P(D,k)=k\log(k/D)+O_P(k).
\]

## 逐次降低次数

设 \(P=A Y^h+E Y^{h-1}+\dots\)，以 \(\partial=\partial_x-U\partial_U\) 作用于系数。对原式施加
\[
 W_A(H)=x(AH'-(\partial A)H).
\]
消失阶至少 \(k\) 的条件保持，整系数保持，\(B\) 的次数只增加固定常数。\(W_A(P)\) 的 \(Y^h\) 项消失，\(Y^{h-1}\) 项的系数为
\[
 h A^2(1-U)+x(A\partial E-E\partial A).
\]
此式非零。否则 \(\partial(E/A)=-h(1-U)/x\)。在 \(U=0\) 作形式 Laurent 展开，零次项将给出有理函数 \(r\) 满足 \(r'=-h/x\)，与留数矛盾。

当 \(h\ge2\) 时重复到一次，得到一个固定非零的指数多项式乘 \(Y\) 加上另一固定指数多项式。后者乘 \(C\) 后可并入 \(B\)。应用[一次项下界](gamma_ein_fixed_cost_zh.md)即可，其中 \(D+O_P(1)\) 即使稍大于 \(k\)，所求下界也由 \(C\ge1\) 直接满足。

## 同时构造全部低阶系数

用[常数倍上界](gamma_ein_scalar_cost_zh.md)中的节点表示，只须将积分泛函替换为
\[
 \ell(t^n)=(-1)^n n![x^n]P(x,e^{-x},\operatorname{Ein}(x)).
\]
在 \(0\le n<k\) 的范围，所有这些数的分母整除 \(\operatorname{lcm}(1,\dots,k)^h\)。因为将 Taylor 系数乘 \(n!\) 会使各个阶乘之积消掉，最多剩下 \(h\) 个不超过 \(k\) 的整数分母。其共同分母的对数为 \(O_P(k)\)。部分分式插值的其余估计不变。
