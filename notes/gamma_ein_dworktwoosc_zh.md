# 二进斜率逼近在实端的二阶振荡

记[修正有理数](gamma_ein_dworktwolog_zh.md)为 \(U_m=R_m+L_m\)，其最简分母为 \(b_m\)。设 \(\lambda=\sqrt{m+1/4},\ x=\sqrt2\lambda\)。则
\[
 U_m+\gamma=e^{1/4}\left(\frac{\sqrt2\sin x}{\lambda}
 -\frac{13\cos x}{24\lambda^2}\right)+O(\lambda^{-3}).
\]
所以对任意固定 C，满足 \(b_m|U_m+\gamma|\le C\) 的 \(m\le X\) 至多有 \(o(\sqrt X)\) 个。

## 展开

沿用[实端方程](gamma_ein_dworktwo_zh.md)，记 \(b=\sqrt2,\ E(u)=e^{u^2/8},\ V=V_m\)。在 \([0,b]\) 上
\[
 V(u)=\cos(\lambda u)+\lambda^{-1}\int_0^u
 \sin(\lambda(u-t))\,t^2 V(t)\,dt/16.
\]
设 \(W=u^3/96\)，取 \(Z(0)=0,\ 2Z'=W''-u^2W/16\)。代入方程即得
\[
 V(u)=\cos(\lambda u)+W(u)\sin(\lambda u)/\lambda+
 Z(u)\cos(\lambda u)/\lambda^2+O(u/\lambda^3).
\]
因为近似式有正确的初始数据，剩余的方程误差一致为 \(O(\lambda^{-2})\)，再用正弦积分核即可。

将其代入实积分。对 \(g=(E-1)/u\) 分部积分得
\[
 \int_0^b g(u)\cos(\lambda u)du
 =g(b)\frac{\sin x}\lambda+
 \frac{g'(b)\cos x-g'(0)}{\lambda^2}+O(\lambda^{-3}).
\]
其中 \(g'(0)=1/8\)。对 \((\cos(\lambda u)-1)/u\) 的积分，用余弦积分的尾项两次分部积分得
\[
 -\gamma-\log x+\sin x/x-\cos x/x^2+O(x^{-3}).
\]
W 项给出 \(-E(b)W(b)\cos x/(b\lambda^2)\)，Z 项在积分后仅为 \(O(\lambda^{-3})\)。合并时 \(H_m-\gamma-2\log\lambda=1/(4\lambda^2)+O(\lambda^{-4})\) 抵消了 \(-2g'(0)/\lambda^2\)。余弦系数为
\(2E(b)(1/4-1/b^2-b^2/96)=-13E(b)/24\)，得证。

## 例外下标

由[分母下界](gamma_ein_dworktwoden_zh.md)，若清分母后的误差有界，则对某正整数 k 有
\[
 x=k\pi+\frac{13}{24x}+O(x^{-2}),\qquad
 m=\frac{\pi^2k^2}{2}+\frac7{24}+O(1/k).
\]
所以对每个充分大的 k 至多对应一个整数 m。由 \(\pi^2/2\) 无理及 Weyl 多项式均匀分布，满足该条件的 k 密度为零，因为它们最终须落入任意固定宽度的模 1 邻域。这就得到 \(o(\sqrt X)\) 界。

## 提高到对数个例外

进一步有
\[
 \#\{m\le X:b_m|U_m+\gamma|\le C\}=O_C(\log(2X)).
\]
把自变量换为 \(v=u/\sqrt2\)，频率为 x，方程写成 \(V''+(x^2-v^2/4)V=0\)。令 \(P_0=1\)，
\[
 P_{j+1}(0)=0,\qquad
 2P_{j+1}'=(-1)^j(v^2 P_j/4-P_j'').
\]
对 \(j=0,\ldots,5\) 取 \(x^{-j}P_j(v)\) 乘以偶 j 的 \(\cos(xv)\) 或奇 j 的 \(\sin(xv)\) 再相加。奇偶性保证初值正确。由方程残差及正弦核积分，误差为 \(O(v x^{-6})\)。

按[有理数符号计算](check_gamma_ein_dworktwoosc.py)中的分部积分，得到
\[
 \frac{U_m+\gamma}{2e^{1/4}}=
 \left(\frac1x-\frac{1825}{1152x^3}+O(x^{-5})\right)\sin x+
 \left(-\frac{13}{24x^2}+\frac{1957577}{414720x^4}\right)\cos x+O(x^{-6}).
\]
具体地，令 \(f_j=e^{v^2/4}P_j(v)/v\)，右端点第 k 个边界项取
\(e^{ix}(-1)^{k-1}f_j^{(k-1)}(1)/(ix)^k\) 乘 \(x^{-j}\)，偶 j 取实部，奇 j 取虚部。左端点先从 \(f_0\) 减去 \(1/v\)，利用余弦积分展开处理减去的项。左端点的两项经外部因子 2 放大后为 \(-1/(2x^2)-1/(24x^4)\)，恰与 \(H_m-\gamma-\log(x^2/2)\) 抵消。

由有界误差假设，\(|\sin x|\ll x^{-1}\)，于是
\[
 x=k\pi+\frac{13}{24x}-\frac{7517}{1920x^3}+O(x^{-5}),\qquad
 m=\frac{\pi^2 k^2}2+\frac7{24}-\frac{5849}{1440\pi^2 k^2}+O(k^{-4}).
\]
令 \(c=-5849/(1440\pi^2)\ne0\)。若充分大的 \(k<l\le(1+\epsilon)k\) 同时对应候选 \(m_k,m_l\)，则
\[
 (m_k-7/24)l^2-(m_l-7/24)k^2
 =c(l^2/k^2-k^2/l^2)+O(k^{-2}).
\]
取 \(\epsilon>0\) 充分小，右侧绝对值小于 \(1/24\)，左侧是 \(1/24\) 的整数倍。另一方面右侧主项的绝对值至少为常数乘 \(1/k\)，故不可能为零。于是相邻候选 k 的比至少为 \(1+\epsilon\)，得到对数计数界。

## 三个下标给出双对数界

实际上例外数为 \(O_C(\log\log(3X))\)。用到[Mahler 的 π 超越度量，综述定理 6](https://ems.press/content/book-chapter-files/27396?nt=1#page=10)在固定次数 4 的情形，即非零整数多项式 P 在 \(\pi\) 处的绝对值至少为 \(c_0 H(P)^{-B}\)，其中 \(c_0,B>0\) 固定。

取三个充分大的候选 \(k_1<k_2<k_3\le k_1^{1+\delta}\)，记 \(K=k_1\)。对 \(i<j\) 令
\[
 D_{ij}=(m_{k_i}-7/24)k_j^2-(m_{k_j}-7/24)k_i^2.
\]
前面已知三者均非零，且属于 \(\frac1{24}\mathbb Z\)。置 \(r_{ij}=k_j^2/k_i^2\)，则
\[
 D_{ij}=c(r_{ij}-r_{ij}^{-1})+O(K^{-2+2\delta}),\qquad D_{ij}=O(K^{2\delta}).
\]
记 \(a,b,d\) 为 \(D_{12},D_{23},D_{13}\)。若换为各自主项，则由 \(r_{12}r_{23}=r_{13}\) 有
\[
 (d^2-a^2-b^2)^2-4a^2b^2=a^2 b^2 d^2/c^2 .
\]
直接展开即可验证。

代入 \(1/c^2=(1440/5849)^2\pi^4\)，把上式移项并乘以与下标无关的固定公分母，得到整数多项式 P，在 \(\pi\) 处
\[
 H(P)\ll K^{12\delta},\qquad |P(\pi)|\ll K^{-2+12\delta}.
\]
第二式由六次以内的各个单项式逐项作差即得。因 \(abd\ne0\)，四次项系数非零。选 \(12\delta(B+1)<2\)，与上述超越度量矛盾。故充分大时每三个相继候选中最后一个 k 超过第一个的 \(1+\delta\) 次幂。分奇偶子列计数即得结论。

[复核程序](check_gamma_ein_dworktwoosc.py)也对三个比值的恒等式作了符号化简，差为零。独立使用 \(F_0=1,F_1=0,\ (2j+1)F_{j+1}=4jF_j-2jF_{j-1}\)，这里 \(F_j=F_j(\sqrt2)\)，累加 \(R_m=\sum_{j\le m} F_j/j\)。把 \(R_m+\gamma+\log 2\) 除以 \(2e^{1/4}\)，减去到 \(x^{-4}\) 的各项，乘以 \(x^5\)，在 \(m=100,1000,10000,100000\) 时依次约为 \(16.51,10.93,-0.30,16.57\)。这是数值检查。
