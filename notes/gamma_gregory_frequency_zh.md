# 消去对数后的同时同余有一段指数尺度的空档

取[中段构造](gamma_gregory_central_zh.md)的下标 \(I=[\lceil N/4\rceil,\lfloor3N/4\rfloor]\cap\mathbb Z\)。写 \(A_m=A_{m,N}\)，\(e_m=\gamma+\log m-A_m\)，\(h=H(1/4)\)。对固定 \(\tau>0\)，若整数 x 和实数 \(y_p\) 满足
\[
 \max_{m\in I}\left\|xA_m+\sum_{p\le N}y_p v_p(m)\right\|_{\mathbb R/\mathbb Z}\le e^{-\tau N},
\]
则对充分大的 N 必有
\[
 |x|\le C N^{3/2} e^{(h-\tau)N}
 \quad\text{或}\quad |x|\ge c N^{3/2}2^N .
\]
正数 c,C 可取为绝对常数。此处 x 是线性组合中 A 的系数，未要求它在任何范围内取代表元。

## 余项的统一估计

由[余项积分](gamma_gregory_nearhalf_zh.md)，取 \(u=m/N\)，在 I 上一致有
\[
 |e_m|=(1+o(1))N^{-3/2} e^{-NH(u)}
 \sqrt{2\pi u(1-u)}\,(1-u)g(1-u)/u^2 .
\]
确实，积分中提出 \(t^{N-m}(1-t)^m/N\) 后，剩余因子是
\(g(t)(1-t)^{-1}\sum_{j\ge1}Nt^j/(N+j)\)，在内部紧集上一致收敛到 \(tg(t)/(1-t)^2\)。端点附近以 \(tg(t)/(1-t)^2\) 控制，吸收两个 \(1-t\) 的负幂后仍指数小。对提出的核用 Beta 积分和 Stirling 公式即得。

## 两类乘法恒等式

任何整数向量 w 满足 \(\prod m^{w_m}=1,\ \sum w_m=0,\ \sum|w_m|=4\)，均给出
\(\|x\sum w_m e_m\|_{\mathbb R/\mathbb Z}\le4 e^{-\tau N}\)。
取第一组下标
\[
 4j,\quad 4(j+1),\quad 5j,\quad 5(j+1),\qquad j=\lceil N/16\rceil
\]
配权 \(1,-1,-1,1\)。其绝对余项和（先求带符号的和再取绝对值）为
\(D_0\asymp N^{-3/2}e^{-hN}\)，因为第二项与首项之比的绝对值趋于 \(3^{-4}\)，其余两项指数更小。

再对从 \(\lceil\sqrt{N/4}\rceil\) 到 \(\lfloor\sqrt{N/2}\rfloor-1\) 的每个整数 k 取
\[
 k^2,\quad k(k+1),\quad(k+1)^2,\qquad w=(1,-2,1).
\]
记相应绝对值为 \(D_k\)。在这一段 \(H''(u)\le-4\)，故从 \(k^2/N\) 到 \(k(k+1)/N\)，NH 至少增加 \(6k^2/N\ge1.5\)，到末点至少增加 \(8k^2/N\ge2\)。连续正前因子的比一致趋于 1。因 \(2e^{-1.5}+e^{-2}<1\)，有 \(D_k\asymp|e_{k^2}|\)。

依次排列上述 D，首末分别具有尺度 \(N^{-3/2}e^{-hN}\) 和 \(N^{-3/2}2^{-N}\)，相邻比值的对数为 \(O(\sqrt N)\)。若 \(|x|D_0\le1/2\)，同余直接给出第一界。否则若某一项首次降至 \(1/2\) 或以下，该项仍至少为 \(\exp(-O(\sqrt N))/2\)，与同余矛盾。因此末项乘 \(|x|\) 大于 \(1/2\)，得到第二界。

## 限制

若 \(\gamma=a/d\)，取 \(x=d,\ y_p=-d\log p\)，对每个固定 \(\tau<h\) 都满足假设，且总在第一种范围内。此引理无法单独排除固定分母。

## 小系数情形的完整描述

令 \(\eta=e^{-\tau N}\)，\(z_p=y_p+x\log p,\ z(m)=\sum v_p(m)z_p\)。在第一种范围中，统一估计给出
\[
 \|x\gamma+z(m)\|_{\mathbb R/\mathbb Z}\ll\eta \qquad(m\in I).
\]
取 \(j=\lceil N/4\rceil\)，比较 j 和 \(2j\) 得 \(\|z_2\|\ll\eta\)。再取落入 I 的二次幂 \(2^a\)，得到
\(\|x\gamma\|\ll\eta\log N\)。每个 \(p\le3N/4\) 都有 \(2^i p\in I\)，所以 \(\|z_p\|\ll\eta\log N\)。

设 \(V=\{v:\sum_m v_m v_p(m)=0\ (\forall p)\}\)，P 是到 V 的正交投影。令 r 为原同余左侧取最近整数后的带符号余数向量。取 \(a_0\) 是 \(x\gamma\) 最近整数，\(b_p\) 是 \(z_p\) 最近整数。由于 \(\sum_p v_p(m)\le\log_2 N\)，有逐项等式
\[
 r_m=x\gamma-a_0+\sum_p v_p(m)(z_p-b_p)-xe_m,\qquad
 Pr=xPA-a_0P\mathbf1.
\]
右侧第一式模长趋于零，排除了整数跳跃。当 \(h/2<\tau<h\) 时，所有满足小系数界的这种投影共线。事实上两组解对应的整数行列式至多为 \(O(N^{3/2}\log N\,e^{(h-2\tau)N})=o(1)\)。

反向取 \(y_p=-x\log p\)，同余误差至多 \(\|x\gamma\|+|x|\max|e_m|\)。故在小系数区间内，精度损失至多对数因子时，此条件等同于对 \(\gamma\) 本身的有理逼近条件。

## 归一化后的判据

令 \(s_N=N^{-3/2}e^{-hN}\)，用 \(\Delta_N(x)\) 表示开头左侧对全部 \(y_p\) 取最小值。最小值存在，因为可将参数取在有限维环面上。对 \(1\le|x|\le 2^N\)，有
\[
 \Delta_N(x)\le\|x\gamma\|+C|x|s_N.
\]
若 \(\Delta_N(x)\le e^{-hN/2}\)，则
\[
 |x|s_N+\frac{\|x\gamma\|}{\log N}\ll\Delta_N(x).
\]
事实上，沿前面的 D 序列仍可排除首次降至半整数以下的情形，末项满足 \(2^ND_{\rm last}=O(N^{-3/2})\)。于是 \(|x|D_0\le4\Delta_N(x)\)，再做一次翻倍比较即得。

因此定义只含有理数据的量
\[
 M_N=\min_{1\le x\le2^N}\Delta_N(x).
\]
则 \(\gamma\) 无理当且仅当 \(M_N/s_N\to+\infty\)。若 \(\gamma=a/d\)，取 \(x=d\) 即得比值有界。反过来，若此比值沿子列有界，最小值对应的正整数 x 沿子列有界，故可固定 x，而 \(\|x\gamma\|\to0\)，这就给出有理性。这里只是等价改写，尚缺比值发散的证明。

[精确分数检查](verify_gamma_gregory_frequency.py)在 \(N=128,193,256,361,512\) 逐项验证所用的 19 个乘法关系与有理组合非零。计算不使用 \(\gamma\) 的小数。

## 更精确的尺度与两种极限

写 \(L=\log N,\ t_N=Ls_N\)。在上界里也能除去 L。取 \(\beta=x\gamma-a_0\)，令
\(y_p=-(x+\beta/L)\log p\)，余数模 1 为
\(\beta\log(N/m)/L-xe_m\)。故
\[
 \Delta_N(x)\ll |x|s_N+\|x\gamma\|/L.
\]
由抽屉原理，取 \(Q=\lceil1/\sqrt{t_N}\rceil\)，存在 \(1\le x\le Q\) 使 \(\|x\gamma\|\le1/Q\)。于是
\(M_N\ll\sqrt{s_N/L}=o(e^{-hN/2})\)，前面的下界适用于最优解，即
\[
 LM_N\asymp\min_{x\ge1,\ x\in\mathbb Z}\{xt_N+\|x\gamma\|\}.
\]
右边的最小值自动在 \(x\le2^N\) 实现，因为 \(2^Nt_N\to\infty\)。

由此有更强的二分结论
\[
 \begin{array}{ll}
 \gamma\in\mathbb Q& M_N\asymp s_N,\\
 \gamma\notin\mathbb Q&
 0<\limsup M_N\sqrt{L/s_N}<\infty.
 \end{array}
\]
为证第二行，假设上极限为零。令 \(x_N\) 实现右边最小值，\(a_N\) 为最近整数。则 \(x_N=o(1/\sqrt{t_N})\)，\(|x_N\gamma-a_N|=o(\sqrt{t_N})\)。相邻 t 之比趋于正数，故
\(|x_Na_{N+1}-x_{N+1}a_N|=o(1)\)。整数行列式最终恒为零，分数最终固定并收敛到 \(\gamma\)，矛盾。

因此只要能证明 \(M_N\sqrt{L/s_N}\) 沿任一无穷子列有正下界，就可结束。但这个量的下界与原目标在逻辑上等价，现有的乘法恒等式只控制了 \(xs_N\) 这一项。

## 消去全部连续参数

取 \(j=\lceil N/4\rceil\)，让 a 为使 \(2^a\ge j\) 的最小非负整数，写
\[
 B_N=A_{2^a}-a(A_{2j}-A_j),\qquad T_N=aD_0 .
\]
此处 j 的定义仅用于本节，\(D_0\) 仍用前文的四项组合。权重质量为 1 且对数相消，故
\[
 |\gamma-B_N|\ll Ls_N\asymp T_N.
\]
因此只用两个有理数即可得到
\[
 F_N=\min_{x\ge1,\ x\in\mathbb Z}\left(xT_N+\|xB_N\|\right)\asymp LM_N .
\]
证明是对每个 x 应用 \(|\|xB_N\|-\|x\gamma\||\le x|B_N-\gamma|\)，再取最小值。

令 \(Q_N\) 是达到最小值的最小正整数。则 \(\gamma\) 无理当且仅当 \(Q_N\to\infty\)。事实上 \(F_N\ll\sqrt{T_N}\)，有界的最优分母子列将给出固定分母的有理等式。若 \(\gamma=u/d\) 是最简分数，代入 d 得 \(F_N\ll dT_N\)，故最优分母有界，最终必须为 d 的倍数。对有界的这些倍数，目标函数随倍数严格增加，所以最终 \(Q_N=d\)。

计算只须检查 \(B_N\) 的简单连分数收敛分数。这里给出理由。相邻收敛分数 \((p_i,q_i),(p_{i+1},q_{i+1})\) 的行列式为正负一，误差 \(q_iB_N-p_i\) 交替变号，末项误差为零。若 \(q_i\le x<q_{i+1}\)，把 \((b,x)\) 在这两个向量下按整数系数展开。第二系数为零时第一系数为正，非零时两系数异号，故 \(|xB_N-b|\ge|q_iB_N-p_i|\)。末项分母以后的情形由末项直接控制。

[计算脚本](verify_gamma_gregory_frequency.py)将该算法与分母至多 34 的 561 个真分数（含重复表示）、每个取三种正惩罚系数的穷举结果比对，均相符。在 \(N=128,193,256,361,512\) 时 \(Q_N\) 的十进制位数分别是 16、26、33、46、64。有限多个样本不能排除以后固定的可能。
