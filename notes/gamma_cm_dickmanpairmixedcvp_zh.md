# 指数积分给出的四维格距离

令 \(M=\lfloor\lambda a\rfloor,\ 3<\lambda<4\)，\(A,B\) 分别是 \(a!,(M-1)!\) 的奇数部分。置
\[
 T_i=\sum_{j=0}^{a+M}j!(-b_i)^{-j}\pmod{AB},
 \qquad b=(1,2,4),\quad G_i=E_1(b_i).
\]
对整数 \(u,v_1,v_2,v_3\) 要求 \(v_i\equiv T_i(u+B\mathbf1_{i=1})\pmod{AB}\)。令
\[
 P=-e(G_1-2G_2+G_3),\quad Q=-1/e,\quad R=1/(4e^3),\quad S=-eG_1,
\]
\[
 \mu(a,M)=\min\max\left(\frac{|u|}B,\frac{|v_2|}B,\frac{|v_3|}B,
 \frac{|v_1+Pu+Qv_2+Rv_3+SB|}{A^3}\right).
\]
这是一个余体积为 1 的格的平移到原点的最大范数距离。原同余格余体积是 \((AB)^3\)，实变换的行列式绝对值是 \(1/(AB)^3\)。

若 \(\gamma\) 有理，则 \(\mu(a,M)\ge\exp(-o(a\log a))\)。事实上若存在固定正量的指数改进，则将 \(u,v_i\) 同除以 \(B\)，在[六列论证](gamma_cm_dickmanpairmixedsix_zh.md)中取 \(T=1,\rho=\gamma\)。当距离小于 1 时，所有坐标实大小有界，奇素数条件由 \((a+M)!\) 被 \(AB\) 整除得到。末坐标等于 \(eB\ell_\gamma/A^3\)，由[有理目标指数的下界](gamma_cm_dickmanpairmixedoptimal_zh.md)即矛盾。故无穷次有 \(\mu(a,M)\le\exp(-\eta a\log a)\)（固定 \(\eta>0\)）足以推出无理性。

## 有限核验

[复算程序](verify_gamma_dickmanpairmixedcvp.py)用 \(K=2^{100}\)，把向量各分量乘 \(KBA^3\)，将 \(KB(P,Q,R,S)\) 分别取到误差小于 2 的整数。若原长为 \(m\)，则新长度除以 \(KBA^3\) 后误差至多 \((6m+2)/K\)。程序用整数格约化后逆矩阵的列绝对值和给出枚举范围，包含所有可能优于初始候选者的格点。对每个候选用实球运算直接检验至少一坐标绝对值大于 0.14。

在 \(a=8,12,\ldots,100\) 的 72 组中都通过了 0.14 下界。各组近似最小值为

| \(\lambda\) | \(a\) | \(\mu\) |
|---|---:|---:|
| 13/4 | 48 | 0.187732 |
| 14/4 | 12 | 0.254445 |
| 15/4 | 84 | 0.147434 |

这项有限检验不能判定无穷子列。取奇数部分是为了直接利用奇素数处的同余约束，未要求在 2 处恢复全部整数权重。

## 无条件的距离范围

记 \(D=\exp(a\log a)\)。对任意固定 \(3<\lambda<4\)，有
\[
 D^{-(\lambda-2)/3-o(1)}\le\mu(a,M)\le D^{o(1)}.
\]
对下界可设距离趋零。若 \(u=v_2=v_3=0\)，则 \(v_1/B\) 是整数，末坐标的绝对值至少为 \((B/A^3)\operatorname{dist}(eG_1,\mathbb Z)\)，不可能趋零，因为 \(eG_1=\int_0^\infty e^{-t}/(1+t)\,dt\in(0,1)\)。

故 \((u,v_2,v_3)/B\) 非零，实范数至多 \(\mu\)。按[两个尺度行列式](gamma_cm_dickmanpairmixeddensity_zh.md)取 \(n=\lceil(M-1+a)/3\rceil,\ B_0=(2n)!n!\)，可直接使用 \(F_i\) 的列。于是
\[
 \log B_0+\log(a!)-O(a)\le\log\mu+2\log((2n)!)+O(a),
\]
即得下界。

对上界取[四行构造](gamma_cm_dickmanpairmixedfourcut_zh.md)的 \(J=M-1,n=a\)。在齐次同余中，给每行同时乘一个 \(e^{O(a)}\) 大小的整数，使 \(J!n!\) 处的奇数部分满足模 \(AB\) 条件（本参数下已满足）。这些行在距离定义的四个坐标中大小至多 \(D^{o(1)}\)，因为前三项除以 \(B\)，末项由 \(e L_1/A^3\) 控制。它们独立，故对任意平移按这组基展开后取最近整数，就能得到所需上界。

## 异常下标的间距

若固定 \(\eta>0\) 并要求 \(\mu(a,M)\le D^{-\eta}\)，则成功起点的上对数密度至多
\[
 \frac{\log w}{\log w+\log(1+4\eta/\lambda)},\qquad
 w=\min(\lambda/3,(\lambda-3\eta)/2)
\]
当 \(w\ge1\) 时成立。若 \(w<1\)，上节已排除所有充分大下标。

取 \(1<g<1+4\eta/\lambda\)。任意两个充分大的成功起点 \(a\le a'<ga\)，取各自的坐标 \((u,v_i)/B\) 后必完全相同。它们的差 \(W\) 在实处范数至多 \(D^{-\eta+o(1)}\)，因为前三个受控分量有此界，余下分量由末项相减给出。同时 \(|L_1(W)|\le D^{3-\lambda-\eta+o(1)}\)。有限处用起点 \(a\) 的精度和上端 \(M'=\lfloor\lambda'a\rfloor\) 的分母限制，取 \(\lambda g<\lambda'<\lambda+4\eta\)。

取 \(J=\lfloor(3\lambda'+\lambda)a/4\rfloor,\ n=M'-1+a-J\)。于是 \(J-3n=(\lambda-3)a+O(1)\)。若 \(W\ne0\)，按[四行行列式](gamma_cm_dickmanpairmixedfourcut_zh.md)得到实处上界和有限处下界
\[
 D^{2\lambda'+3-o(1)}
 \le D^{3J/a-(\lambda-3)-\eta+o(1)} .
\]
两边指数之差为 \((\lambda'-\lambda)/4-\eta+o(1)<0\)，矛盾。

按[起点分组](gamma_cm_dickmanpairmixedoptimal_zh.md)可知同组首尾比至多 \(\lambda/3+o(1)\)，因为五行论证适用。再把首项 \(a\) 的分母和坐标大小与末项 \(a'\) 的精度合用，上节的两个尺度估计给出
\[
 -\eta a\log a\ge (2a'-\lambda a)\log a/3-O(a).
\]
故另有 \(a'/a\le(\lambda-3\eta)/2+o(1)\)。令 \(g\) 趋近允许上端即得密度界。
