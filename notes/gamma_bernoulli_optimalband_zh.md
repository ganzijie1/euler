# 最小上端与固定比例下端同时成立

设 \(s,a\) 为整数，\(s\to\infty,\ 0<\delta=s\gamma-a\le1,\ s\delta\log s\to\infty\)。记
\[
 X=\sqrt{\frac{s}{12\delta}\log(s/\delta)}.
\]
存在绝对常数 \(\kappa>0\)，可用支撑在 \([\kappa X,(1+o(1))X]\) 的整数权重实现
\[
 \sum w_n=s,\qquad \prod n^{w_n}=1,\qquad
 \sum w_n f_n=a,\qquad W_m=\sum_{n\le m}w_n\ge0 .
\]
上端常数 1 由[原最小支撑下界](gamma_forest_optimal_zh.md)保证最优。以下推导仍以给定正间距为前提。

## 预留正的部分和

令 \(c,H>0\) 为[固定上端的线性修正](gamma_bernoulli_tightprefix_zh.md)的下端比例与部分和上界常数。取固定整数 \(k\) 使 \(2^{-k}<c\)。固定 \(0<\epsilon<1/10\)，取 \(\eta<\epsilon/10\)。照[端点构造](gamma_forest_optimal_zh.md)，选
\[
 M=2^u3^v\in[(1+\epsilon)X,(1+2\epsilon)X],\qquad
 v=O_\epsilon(1),\quad u\ge k .
\]
在 \([M/2^k,M)\) 放整数高度 \(B=\lceil (H+1)M\rceil\)，在 \(m\ge M\) 放 \(s\)，其余为零。将前缀还原为权重时，尾段贡献 \(s[M]\)，预留段贡献 \(B([M/2^k]-[M])\)。剩余的对数和为 \((su-kB)\log2+sv\log3\)。因
\[
 M/(s\log M)\to0,\qquad M\delta\to\infty ,
\]
两坐标非负，预留段对正间距贡献为 \(O_k(B/M^2)=o(\delta)\)。

## 两组等对数的区间

取整数 \(b_1,b_2,d_1,d_2\) 使 \(b_1d_2-b_2d_1=1\)，且
\[
 1<2^{b_1}/3^{b_2}<1+\eta,\qquad
 1<3^{d_2}/2^{d_1}<1+\eta .
\]
由相邻收敛分数可得。用 \((b_1,-b_2),(-d_1,d_2)\) 表示剩余坐标，系数 \(m_1,m_2\) 为非负整数。每个比值 \(p/q\) 可用两个半开区间实现相同的对数和
\[
 [qh,ph),\qquad [qh/2,ph/2),\qquad
 h=2\lfloor M/(2p)\rfloor .
\]
在其中一个区间上加一次单位高度，对数和恰减少 \(\log(p/q)\)。对固定 \(\epsilon,\eta\) 且 \(M\) 充分大，第一种区间落在 \([(1-2\eta)M,M)\)，第二种落在 \([(1-2\eta)M/2,M/2)\)。

记 \(\ell_n=\log(1+1/n),\ a_n=(1/n+1/(n+1))/2\)。当所有区间放在第一组时，由
\[
 s\gamma-F=s(\gamma+\log M-f_M)+\sum_{n<M}W_n(a_n-\ell_n),\qquad
 (a_n-\ell_n)/\ell_n\sim1/(6n^2)
\]
以及 \(s\log M/(6M^2)\sim \delta X^2/M^2\)，间距至多
\[
 \frac{1+o(1)}{(1-2\eta)^2(1+\epsilon)^2}\delta<\delta .
\]
全部改放第二组时，间距至少为 \((4-o(1))\delta/(1+2\epsilon)^2>\delta\)。于是可用同一实数比例分割 \(m_1,m_2\)，使实列精确达到目标。各自将放入第二组的数量舍入，余下放入第一组。每个区间贡献 \(O(M^{-2})\)，故调和项余量为 \(O(M^{-2})\)，分母整除 \(2L_M\)。

## 修正和取极限

固定上端的线性修正给出支撑 \([cM,M]\)、部分和绝对值至多 \(HM\) 的零质量、零对数和修正列。它在 \(m\ge M\) 的部分和为零，在其余受影响位置已有 \(B>HM\) 的预留量。于是最终部分和非负，且所有节点至少为 \(\min(2^{-k},1/8)X\)。这个比例不依赖 \(\epsilon\)，可按对角法令 \(\epsilon\) 趋零。

上式只说明怎样实现已有的正间距。若 \(\gamma\) 有理，固定正间距的序列仍可能满足全部假设。
