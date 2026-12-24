# 三至四倍区间内的有理目标

固定 \(3<\lambda<4,\ C>0,\ M=\lfloor\lambda a\rfloor,\ D=\exp(a\log a)\)。沿用[完整网格](gamma_cm_dickmanpairmixedgrid_zh.md)的整数权重、单位条件及 \(U=\sum w_{id} A_d(b_i)\)。令
\[
 d_a(x)=\min_{|w_{id}|\le e^{Ca},\,S_1+S_2+S_3=1,\,S_2+2S_3=0}|x+U|.
\]
则对每个固定有理数 \(\rho\) 有
\[
 d_a(\rho)=D^{3-\lambda+o(1)} .
\]
这个等式是对数尺度上的等价。上界对每个固定实数成立。

## 有理数下界

取 \(0<\eta<4-\lambda\)。在[六列论证](gamma_cm_dickmanpairmixedsix_zh.md)中保持给定的 \(M\)，取 \(\delta=\eta/10\)。则 \(u/a=\lambda-3+\eta/2+o(1)\)，且 \(u\asymp a,\ r>2(h-k+1)\)，不退化与整除性的证明不变。若 \(|\ell_\rho|\le D^{3-\lambda-\eta}\)，实处配对满足
\[
 |J_0|\le D^{h/a+o(1)}(D^{3-\lambda-\eta}+D^{-k/a})
 \le D^{1-\delta+o(1)}.
\]
与有限处下界矛盾。由于所有 \(B_d\) 贡献之和至多 \(D^{-1+o(1)}\)，且 \(\eta\) 可任取充分小，得到下界。

## 上界与两侧逼近

取 \(0<\sigma<\lambda-3\)。用[四行构造](gamma_cm_dickmanpairmixedfourcut_zh.md)取 \(a'=a,\ J=M-1-\lceil\epsilon a\rceil,\ n=M-1+a-J\)，其中 \(4\epsilon<\lambda-3-\sigma\)。则 \(J-3n\gg a\)。舍入时的坐标误差至多 \(D^{-\epsilon+o(1)}\)，实积分线性形式的误差至多 \(D^{3-\lambda+3\epsilon+o(1)}\)。对固定实数 \(x\)，将实目标取作
\[
 z=0,\quad Y_1=\alpha_1+e(\gamma-x\pm D^{-\sigma}),\quad Y_2=Y_3=0 .
\]
积分主项为 \(\gamma-x\pm D^{-\sigma}\)。相邻初值基的逆矩阵至多 \(e^{O(\sqrt a)}\)，故用核舍入后权重仍在 \(e^{Ca}\) 内。于是 \(x+U=(\pm1+o(1))D^{-\sigma}\)。取 \(\sigma\uparrow\lambda-3\) 即得结论。

这里对实目标使用 \(\gamma\) 只为给出存在性。当 \(x=\gamma\) 时，目标中的未知差自动为零，权重更可取 \(O(a)\)。如能对某个固定 \(\lambda\) 将这一目标的指数沿子列提高固定正量，即可推出 \(\gamma\) 无理。

## 对任意实数的统一下极限

固定 \(\lambda-3<\sigma<1\)。对任意实数 \(x\)，令 \(E=\{a:d_a(x)\le D^{-\sigma}\}\)。则
\[
 \limsup_{X\to\infty}\frac1{\log X}\sum_{a\in E,\ a\le X}\frac1a
 \le\frac{\log(\lambda/3)}{\log((3+\sigma)/3)}<1.
\]
所以
\[
 \liminf_{a\to\infty}\frac{-\log d_a(x)}{a\log a}=\lambda-3,
\]
包括 \(x=\gamma\)。约定 \(-\log0=+\infty\)。

为证密度界，固定 \(1<g<(3+\sigma)/\lambda\)。相邻的成功起点 \(a<a'<ga\) 的输出相减，差的投影必为零。事实上取 \(\lambda g<\lambda'<3+\sigma\)，补零到 \(M'=\lfloor\lambda'a\rfloor\)。在[四行唯一性证明](gamma_cm_dickmanpairmixedfourcut_zh.md)中用 \(M'\) 和 \(J=M'-1+\lfloor\delta a\rfloor\)，取足够小的 \(\delta>0\) 使 \(\lambda'-3+4\delta<\sigma\)。差向量对应的 \(L_1\) 至多 \(D^{-\sigma+o(1)}\)，故同一行列式上界中的 \(\min(1,K/a)\) 可换成 \(\min(\sigma,K/a)=K/a\)，仍得到固定正量的矛盾。

按[起点分组](gamma_cm_dickmanpairmixeddensity_zh.md)将相邻比值小于 \(g\) 的项归到同一组。组内向量 \((z,Y)\) 全部一样。首项为 \(a\)，任意后项为 \(a'\) 时，可将首项的分母约束与后项的局部精度合用。由[五行论证](gamma_cm_dickmanpairmixedfive_zh.md)得 \(\lambda a\ge 3a'-o(a')\)。为避免下标比值无界，先将精度取到 \(\min(a',2a)\)，排除 \(a'\ge2a\)。这里五行证明只需初值向量的大小、分母和局部条件，均可直接使用。于是每组对数长度至多 \(\log(\lambda/3)+o(1)\)，组间间距至少 \(\log g\)。令 \(g\) 增到 \((3+\sigma)/\lambda\) 即得。
