# 把三尺度完整网格的上端降到四倍

固定 \(\epsilon>0\)，在[完整阶乘网格](gamma_cm_dickmanpairmixedgrid_zh.md)中可取 \(M=\lceil(4+\epsilon)a\rceil\)。即每个 \(r\in(1/M!)\mathbb Z\) 且 \(|r-\gamma|\le1/a!\) 都能以整数权重达到
\[
 S_1+S_2+S_3=1,\quad S_2+2S_3=0,\quad
 \sum_{i,d}w_{id} A_d(b_i)=-r .
\]
这里 \(b=(1,2,4)\)，下标在 \([a,M]\)，高度可取 \(O_\epsilon(a^4)\)。主要改变是舍入前单独控制实端的一条线性形式。

## 四行插值

取 \(c=(1,-2,1)\)，令
\[
 F_i=\sum_{j\ge0}j!(-b_i x)^{-j},\quad
 L_x(q,p_i)=\sum_i c_i e^{-b_i x}p_i/b_i
       -xq\sum_i c_i\operatorname{Ein}(b_i x).
\]
给定 \(J,n\asymp a\) 且 \(J-3n\gg a\)，令 \(K=J-3n-\lceil a/\sqrt{\log a}\rceil\)。可以在 \(x=1\) 得到四个线性无关整数行 \((q,p_i)\)，令 \(D_a=\exp(a\log a)\)，则
\[
 \|(q,p_i)\|_\infty\le D_a^{J/a+o(1)},\qquad
 |L_1|\le D_a^{(J-K)/a+o(1)},\qquad
 p_i-q F_i(1)\in J!n!\mathbb Z_p\quad(p\text{ 奇}).
\]
最后一式在相应的素数进域解释。

取 \(q(x)=\sum_{j=0}^J q_j x^j/j!\)，\(p_i=[qF_i]_{\ge0}\)。要求三组负次幂前 \(n\) 项为零，另加 \(L_x=O(x^K)\)。如[多列插值](gamma_cm_dickmanpairmixedmanycond_zh.md)，负次幂方程除以对应阶乘，正次幂方程乘以对应阶乘后，均可用 \(e^{O(a)}\) 大小的整数系数表示。具体地，\(p_i\) 的第 \(\ell\) 项乘 \(\ell!\) 后出现 \(1/\binom j\ell\)，而 \(\binom j\ell\mid\operatorname{lcm}(1,\ldots,j+1)\)，逐素数比较阶乘赋值即可。抽屉原理给非零整数解 \(q_j=D_a^{o(1)}\)（取绝对值上界）。

行操作为
\[
 \mathcal D(q,p_i)=(\theta q+q,\theta p_i-b_i x(p_i-q)),\qquad
 \theta=x\,d/dx .
\]
因 \(\sum c_i=0\)，它将 \(L_x\) 换为 \(\theta L_x\)。形式余项变为 \((\theta-b_i x)(p_i-qF_i)\)。前四行的行列式非零，因按列变换后对应
\[
 xq,\qquad e^{-b_i x}p_i-b_i xq E_1(b_i x)\quad(1\le i\le3)
\]
的 Wronskian。后三项按指数衰减率分离，每项去掉指数后有非零首项，因为 \(F_i\) 的阶乘展开不可能是有理函数。零点用 \(L_x\) 换一列得零阶至少 \(K\)，无穷远用三个形式余项减列得次数至多 \(J-3n+O(1)\)。故在 1 处零阶为 \(o(a)\)。用[逐行求导](gamma_cm_dickmanpairmixedfive_zh.md)知前 \(o(a)+4\) 行可取四个独立值。

全部行乘 \(J!4^J\) 后整系数。形式余项的负次幂 \(x^{-m}\) 原来含 \(m!\)，且 \(m>n\)，迭代保留素数进整除性。实处在乘公共因子前，\(L_x\) 的第 \(l\) 项绝对值至多 \(D_a^{o(1)}C^l/l!\)，由阶乘基的乘积展开得出。作用 \(\theta^j\) 只再乘 \(l^j\)，\(j=o(a)\)，从 \(K\) 起求和即给上述估计。

## 兼顾实积分的舍入

可设 \(0<\epsilon<1\)（较大的上端仍可在最后修正时使用）。置 \(\eta=\epsilon/20,\ a'=\lceil(1+\eta)a\rceil,\ J=M-1-\lceil\eta a\rceil,\ n=M-1+a'-J\)。令 \(D\) 是 \((M-1)!\) 和 \(J!n!/a'!\) 最大公约数的奇数部分。因为 \(J+n=M-1+a'\)，二项式系数比较给
\[
 \log D=(M-1)\log a+O(a).
\]
将四个独立行分别变成[局部格](gamma_cm_dickmanpairmixedtriple_zh.md)的齐次增量
\[
 \delta z=2^B q/D,\qquad
 \delta Y_i=2^B c_i(p_i-q)/(b_i D).
\]
奇素数处条件由定义即得。取 \(B=O(a)\) 足够大即可保证 2 处的条件，例如 \(B=4M\)，此时全部坐标可被 \(2^{\lfloor\log_2 M\rfloor}\) 整除。各坐标至多 \(D_a^{-\eta+o(1)}\)。

写 \(X_i=(\mathbf1_{i=1}+c_i z)/b_i\)，并令
\[
 \mathcal L=\sum_i e^{-b_i}(Y_i-\alpha_{b_i}X_i),\qquad
 \alpha_b=b e^b E_1(b)-1 .
\]
因 \(\sum c_i=\sum c_i\log b_i=0\)，上述增量在此形式上的值为 \(2^BL_1/D\)，大小至多
\[
 D_a^{(3n-M)/a+o(1)}=D_a^{-1-\epsilon+6\eta+o(1)}.
\]
从[单位特解](gamma_cm_dickmanpairmixedgrid_zh.md)出发，把到实目标 \(z=0,\ Y=(\alpha_1,0,0)\) 的差按四个增量展开，系数取最近整数。于是坐标误差至多 \(D_a^{-\eta+o(1)}\)，同时 \(\mathcal L=o(1/a!)\)。两种界都只对四个舍入误差求和，无须控制原始实展开系数。

在 \([a',M]\) 中按[整数核舍入](gamma_cm_dickmanpairmixedtriple_zh.md)取 \(O(a)\) 权重，因目标在相邻初值基中的系数由 \(R_{a'},R_{a'+1}\) 控制，扰动乘逆基的 \(e^{O(\sqrt a)}\) 后仍趋零。[积分拆分](gamma_cm_dickmanpairmixedsplit_zh.md)的 \(B_d\) 项合计为 \(D_a^{-1-\eta+o(1)}\)。故初始有理输出 \(U_0\) 满足 \(|\gamma+U_0|=o(1/a!)\)。最后用[完整网格](gamma_cm_dickmanpairmixedgrid_zh.md)中从 \(a\) 起的三项递推修正，将 \(U_0\) 精确改成 \(-r\)。

## 小于四倍时的唯一性

当 \(M\le(4-\epsilon)a\)，在权重 \(e^{O(a)}\) 内，满足两个单位条件及 \(|\gamma+U|\le e^{O(a)}/a!\) 的投影 \((z,Y)\) 至多一个。可补零将 \(M\) 取到 \(\lfloor(4-\epsilon')a\rfloor\)，其中 \(0<\epsilon'\le\min(\epsilon,1/4)\)。若有两个不同投影，则差给非零行
\[
 W=(\Delta z,\ \Delta z+b_i\Delta Y_i/c_i).
\]
它满足 \(|L_1(W)|\le D_a^{-1+o(1)}\)，实处范数及 2 处分母至多 \(e^{O(a)}\)。奇素数处首项分母整除 \((M-1)!\)，后三项减 \(F_i(1)\) 乘首项后属于 \(a!\mathbb Z_p\)。

取 \(\delta=\epsilon'/8,\ J=M-1+\lfloor\delta a\rfloor,\ n=M-1+a-J\)。从四个独立行中取三行与 \(W\) 组成非零行列式。由奇素数处减列及 \(J+n=M-1+a\)，其绝对值至少为
\[
 D_a^{2M/a+3-o(1)} .
\]
具体地，各奇素数处赋值至少为 \(2v_p(J!n!)+\min(v_p(a!),v_p(J!n!)-v_p((M-1)!))\)，仍用二项式系数控制损失。实处换一列为 \(L_1\) 得上界
\[
 D_a^{3J/a-\min(1,K/a)+o(1)}
 =D_a^{2M/a+3-\delta+o(1)} ,
\]
矛盾。这只证明投影唯一，递推核内的有理项修正仍须单独考虑。

[四行有理复算](verify_gamma_dickmanpairmixedfourcut.py)对实线性形式消失和三个多项式同时消失两种构造各核验 96 组，全部在前三次求导后满秩。核验包括三组阶乘同余。
