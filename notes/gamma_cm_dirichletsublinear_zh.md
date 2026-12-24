# 次线性频率的极值

若 \(k\) 限制在 \(1\le k\le R(p)\)，其中 \(R(p)\to\infty,\ R(p)=o(p)\)，则[最小方差](gamma_cm_dirichletenergy_zh.md)的常数仍为 \(\pi^2(1+\gamma^2/S)/3\)。因此由[反演估计](gamma_cm_dirichletintegral_zh.md)，共同分母为 \(o(p)\) 的序列也服从这个下界。

## 特征的极限空间

取使 \(p\operatorname{Var}(\partial_u Z_p)\) 趋于有限下极限的子列，\(Z_p\to0\)，令 \(f_p=n\alpha_\chi\)。使用乘积圆群的 Haar 空间，每个素数给一个独立圆坐标，按乘法延拓成 \(X(r)\)，\(r\in\mathbb Q_{>0}\)。这些 \(X(r)\) 是标准正交基。模 \(p\) 奇特征的有限个固定正有理指标在充分大时也精确正交。故由对角选列和 Bessel 不等式，存在 \(f\in L^2\)，满足
\[
 \lim_p\mathbb E_p f_p\chi(r)=\mathbb E fX(r),\quad
 \|f\|_2^2\le\liminf_p\|f_p\|_2^2 .
\]
[全频率论证](gamma_cm_dirichletfull_zh.md)给出 \(U_\chi\) 与
\(U=-\sum\Lambda(a)X(a)/a\) 的固定长度截断的均方误差在先取 \(p\) 极限、再增大截断时趋零，因为投影系数和总二次矩均收敛。因此
\[
 \mathbb E f=1,\qquad \mathbb E fU=\gamma.
\]

令 \(L=\sum X(a)/a,\ M=\sum\mu(a)X(a)/a\)，均按均方收敛，且 \(LM=1\) 几乎处处。这由有限素数 Euler 乘积分别在均方收敛，乘积在一范数收敛得到。令 \(h=f M\in L^1\)。

## 排除非整数指标

对非整数正有理数 \(r=a/b\)，\(b>1\) 且既约，反演给出 \(\mathbb E_p (f_p/L(1,\chi))\chi(r)=0\)，因为 \(a\equiv\pm bk\bmod p\) 对 \(1\le k\le R(p)\) 最终不可能。由[负二次矩证明](gamma_cm_dirichletintegral_zh.md)，非实特征上的 \(1/L(1,\chi)\) 可由 Möbius 和均方逼近。那里用的长度 \(p^{1/3}\) 还可先改成固定长度再令长度增大，因为两截断的均方差由平方和控制。故非实部分的极限为 \(\mathbb E h X(r)\)。固定截断下单个实特征在弱极限中无贡献。

若存在实奇特征 \(\chi_p^*\)，其未截断贡献为 \(b_p\chi_p^*(r)\)，其中 \(b_p=f_p(\chi_p^*)/(nL(1,\chi_p^*))\) 一致有界。可再取子列，令 \(b_p\to b_*\)，对每个 \(r\) 符号也最终固定。若无实奇特征则取 \(b_*=0\)。于是所有非整数指标上 \(|\mathbb E h X(r)|=|b_*|\)。由 \(L^1\) 函数的 Fourier 系数趋零，必有 \(b_*=0\)。

## 闭包与下界

现在 \(h\) 只有 \(\overline{X(k)}\) 方向的频率，\(k\) 为正整数。令 \(E_y\) 为在前 \(y\) 以内素数坐标上取条件期望，\(L_y\) 为相应 Euler 积。则
\[
 L_y E_y h=E_y(f L_y M)\longrightarrow f \quad\text{于 }L^2 .
\]
事实上 \(L_y M\) 仅用尾部坐标，其二范数一致有界。由条件 Cauchy 不等式，右边的算子范数一致有界，且在任一有限坐标多项式上最终是恒等。又 \(L/L_y\) 仅用尾部坐标，在 \(L^2\) 趋于 1，故 \(L E_y h\to f\) 于 \(L^2\)。固定 \(y\) 时 \(L_y^{-1}\) 有界，所以 \(E_y h\) 可在二范数下由有限个 \(\overline{X(k)}\) 逼近，乘 \(L\) 后仍可逼近，因尾部独立且 \(L_y\) 有界。

对有限和 \(g=L\sum k c_k\overline{X(k)}\) 有
\[
 \mathbb E g=\sum c_k,\qquad \mathbb E gU=-\sum c_k\log k,\qquad
 \|g\|_2^2=\zeta(2)\sum_{k,l}c_k\bar c_l\gcd(k,l)^2.
\]
由[协方差分解](gamma_cm_dirichletgram_zh.md)及 Cauchy 不等式，
\(\|g\|_2^2\ge\zeta(2)(|\mathbb E g|^2+|\mathbb E gU|^2/S)\)。取极限得到 \(\|f\|_2^2\ge\zeta(2)(1+\gamma^2/S)\)，乘 \(p/n\to2\) 即得所需下界。上界仍可取 \(k\le\min(R(p),p^{1/8})\) 的截断。
