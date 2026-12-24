# 任意阶数的局部指数

用[闭路局部整格](gamma_cm_dickmanpairwalklocal_zh.md)中的记号。固定有理 \(1<c<2\)，p 充分大，只须下界依赖 c。写
\[
 n=se+t,\quad 0\le t<e=p-1,\quad F(j)=j+v_p(j!).
\]
令 a 为 \(-c\bmod p\) 在 \(1,\ldots,p-3\) 中的代表。对目标矩 \(\mathcal L(x^k)=M_k\)，局部指数 d 为以下各量的最大值。
\[
 F(s)+\mathbf1_{t\ge a},\qquad
 F(s+\mathbf1_{t=e-1}),\qquad
 F(s)+1-v_p(\mathcal L(T_s)).
\]
其中 \(v_p(0)=+\infty\)。设 \(s>0,\ h=\lfloor\log_p s\rfloor\)。则
\[
 p^h\mathcal L(T_s)\equiv-H_{\lfloor s/p^h\rfloor}\pmod p.
\]
特别当右边非零时，最后一量恰为 \(F(s)+1+h\)。

## 第一组检验

写 \(c=A/D\)。对 \(k=-1,\ldots,p-3\)，仅 \(k=a\) 时 \(v_p(M_k)=-1\)，其余为零。对 \(k\ge p-2\) 都有 \(v_p(M_k)\ge0\)，因当 \(k<2p-2\) 时分母 \(A+Dk<p^2\)，而更高 k 的阶乘足以覆盖分母（若 \(l=\lfloor(k+2)/p\rfloor\ge2\)，则 \(A+Dk<p^{l+1}\)）。特别地 \(M_{ie},M_{ie-1}\) 对 \(i\ge1\) 均有正赋值，首个区间由 \(c-1,c-2\) 是单位可见，后面区间用 \(A+Dk<p^l\) 即可。

将 \(x^u\binom yj\) 乘以 \(p^jj!\)，得到
\(x^u\prod_{l<j}(x^e-1-pl)\)。首个幂 \(x^u\) 的系数为单位，后续各幂次数均至少 \(p-2\)。故 \(u=a\) 时要求恰好 \(F(j)+1\) 层，\(u=-1,0\) 时恰好 \(F(j)\) 层，其余至多 \(F(j)\) 层。比较所有可用 j 得到前两量。

## 第二组检验

前篇差分公式对全部 \(j\ge1\) 给出
\[
 \frac{j b_j}{p^j j!}\equiv(-1)^{j-1}\pmod p,\qquad
 p^jj!\,\mathcal L\left(\binom yj\right)\equiv(-1)^j\pmod p .
\]
所以 \(j b_j\mathcal L(\binom yj)\equiv-1\pmod p\)。累加时乘以 \(p^h\)，仅留下 \(j\) 被 \(p^h\) 整除的项，即为所述同余。

## 另一种计算

取模 \(p^2\) 的原根 g，其整数次幂在 \(\mathbb Z_p^\times\) 稠密。只允许顶点为 g 的整数次幂时，所得 \(\mathbb Z_p\) 整格已经相同。事实上这些子模在有限自由模中闭，而任意有限组顶点均可同时逼近。

记 G 是插值多项式，满足 \(G(g^k)=M_k\)（\(-1\le k\le n\)）及 \(G'(1)=0\)，次数至多 \(n+2\)。则 d 亦为使 \(p^d G\) 各系数都 p 整的最小非负整数。必要性由闭路的有符号步数多项式模节点多项式取余得到，节点均为单位。充分性因为所有导数在 1 为零的 p 整多项式都是闭路步数多项式的 p 整线性组合。除常数项外，步长 j 用一次 j 步和 j 次负一步实现，额外负一步由导数条件相消。

[双算法复算](verify_gamma_dickmanpairwalkindex.py) 在 \(c=3/2,\ p=7,11,13,17,19,\ 0\le n\le100\) 用 Newton 差商独立核对 505 个指数。计算对数时将 \(\log(1+pi)\) 截断至 \(3\lfloor100/(p-1)\rfloor+11\) 阶，余项逐项的赋值至少为阶数减去阶数的 p 进赋值，足以在除以 \(p^j j!\) 后保留正精度。

