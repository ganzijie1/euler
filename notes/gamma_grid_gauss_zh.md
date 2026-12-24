# Gross–Koblitz 轨道中的一次项

取奇素数 \(p\)，\(f\ge1\)，\(z_i=p^i/(p^f-1)\) 对 \(0\le i<f\)。
[Gross–Koblitz 公式](https://www.numdam.org/article/RSMUP_2001__105__157_0.pdf) 把有限域上的高斯和与整条轨道的 Morita Gamma 乘积相联系。对逆 Teichmüller 特征，标准归一化下 \(g_f=-\pi_p\prod_i\Gamma_p(z_i)\)，其中 \(\pi_p^{p-1}=-p\)。选 \(\log_p p=0\)，得
\[
 L_f=\log_p(g_f)=\sum_{i=0}^{f-1}\log_p\Gamma_p(z_i).
\]
实数端另记 \(A_f=\sum_i\log\Gamma(1+z_i)\)。所有 \(z_i\) 满足
\(\sum_i z_i=1/(p-1)\)，故两层之差中任何与自变量成正比的项都严格消失。

## 实数端

取 \(y=p^{-f}\)。用 \(\log\Gamma\) 的收敛展开逐项求几何和，
\[
 A_f=-\frac{\gamma}{p-1}
 +\sum_{n\ge2}\frac{(-1)^n\zeta(n)}{n(p^n-1)}
 \frac{1-y^n}{(1-y)^n}.
\]
右边在 \(y=0\) 的一个固定邻域内正常收敛，故
\[
 A_f=A_\infty+p^{-f}\sum_{n\ge2}
 \frac{(-1)^n\zeta(n)}{p^n-1}+O_p(p^{-2f}),
 \quad A_\infty=\sum_{k\ge1}\log\Gamma(1+p^{-k}).
\]

## 局部端

记 \(G(z)=\log_p\Gamma_p(z)\)，在 \(p^2\mathbb Z_p\) 上等于[单位阶乘对数](gamma_grid_local_zh.md) \(H_p(z)\)，因为从 \(z\) 移到 \(z+1\) 只改变符号。令
\[
 U_i=\prod_{1\le k\le p^i,\ p\nmid k} k,\qquad
 S_i=\sum_{1\le k\le p^i,\ p\nmid k}1/k,\qquad T=p^f .
\]
令 \(s_i=-p^i T/(1-T)\)，于是 \(z_i=-p^i+s_i\)。由单位阶乘的平移关系，
\[
 G(z_i)=G(s_i)-\log_p U_i
 -\sum_{1\le k\le p^i,\ p\nmid k}\log_p(1-s_i/k).
\]
把 \(G(s_i)=-c_p s_i+O(s_i^2)\) 与对数展开合并。这里及以下局部余项 \(O(T^2)\) 指赋值至少 \(2f-O_p(1)\)。求和得
\[
 L_f=-\sum_{i<f}\log_p U_i+
 \frac{T}{1-T}\sum_{i<f}p^i(c_p-S_i)+O(T^2).
\]
因为 \(\log_p U_i=-c_p p^i+O(p^{2i})\) 对 \(i\ge2\) 成立，故极限
\(L_\infty=-\sum_{i\ge0}\log_p U_i\) 存在。减去极限时尾部贡献为
\(-c_p T/(1-p)+O(T^2)\)，恰好消去上式中 \(c_p\) 的贡献。最终
\[
 L_f=L_\infty-p^f\sum_{i\ge0}p^i S_i+O(p^{2f})
 \quad\text{（在 }\mathbb Q_p\text{ 中）}.
\]
这里 \(S_0=1\)，故局部一阶系数模 \(p\) 等于 \(-1\)。

高斯和在每个复嵌入下的绝对值都为 \(p^{f/2}\)，所以由乘积公式得到的实对数绝对值是 \((f/2)\log p\)。实数端的 \(A_f\) 则收敛到有限值。要比较这两种数据，需要额外的周期比较定理。

## 对局部公式消去所有 Gamma 导数

把 \(z_i\) 的定义延伸到全部 \(i\ge0\)。关键是 \(s_i=z_{i+f}\)。故将平移等式从 \(i=0\) 加至无穷，左侧的 \(G(z_i)-G(z_{i+f})\) 望远镜相消，因 \(z_i\to0\) 在局部成立。得到精确等式
\[
 L_f-L_\infty=
 \sum_{n\ge1}\frac{1}{n}\left(\frac{T}{T-1}\right)^n
 \sum_{i\ge0}p^{in}\sum_{\substack{1\le k\le p^i\\p\nmid k}}k^{-n}.
\]
每个 \((n,i)\) 项的赋值至少为 \((f+i)n-v_p(n)\)，故可交换求和。每个内层级数都模 \(p\) 同余于 1，来自 \(i=0\) 的唯一一项。对奇素数，所有 \(n\ge2\) 的贡献赋值至少 \(2f\)。于是对所有 \(f\ge1\) 都有
\[
 v_p(L_f-L_\infty)=f,\qquad
 (L_f-L_\infty)/p^f\equiv-\sum_{i=0}^{f-1}p^iS_i\pmod{p^f}.
\]
[直接模运算](check_gamma_grid_gauss.py) 在 \(p=3,5,7\) 共十组样本中通过检验，计算时用正整数代表上的单位阶乘独立求出左侧。

## 公共的有理多项式

令 \(N=p^r\)，对任意 \(n\ge1\)，按分母的 \(p\) 进赋值分组有
\[
 \sum_{i=0}^r p^{in}\sum_{\substack{1\le k\le p^i\\p\nmid k}}k^{-n}
 =N^n H_N^{(n)},\qquad H_N^{(n)}=\sum_{k=1}^N k^{-n}.
\]
因此在 \(w=p^f/(p^f-1)\) 处，
\[
 L_f-L_\infty=-\lim_{r\to\infty}\log_p C_N(w),\qquad
 C_N(w)=\binom{N(1-w)}{N}=\prod_{k=1}^N(1-Nw/k).
\]
对 \(w\in p\mathbb Z_p\) 该极限的收敛一致，因为每个 \(N^n H_N^{(n)}\in\mathbb Z_p\)，而 \(|w^n/n|_p\) 一致趋于零。若 \(w=p^f/(p^f-1)\)，则 \(1-w<0\)，在实数端 \(C_N(w)\) 是带符号的广义二项式。

在实数端靠近零，取 \(|t|<1\)，有
\[
 N^t C_N(t/N)\longrightarrow1/\Gamma(1-t),\qquad
 -\left.\frac{d}{dt}\log\left(N^t C_N(t/N)\right)\right|_{t=0}
 =H_N-\log N\to\gamma.
\]
实数端的 \(t/N\) 伸缩在局部使对数导数 \(H_N\) 具有赋值 \(-r\)，因为唯一分母为 \(p^r\) 的项不能抵消。若使用 \(\log_p p=0\)，形式上的 \(\log_p N\) 修正为零。故直接使用这一伸缩无法同时保留局部的一阶极限。

即使只考察未伸缩的一阶有理系数 \(NH_N\)，其既约分母的对数也为 \(N+o(N)\)。上界来自 \(\operatorname{lcm}(1,\ldots,N)\)。对固定 \(\epsilon>0\)，每个 \(\epsilon N<\ell\le N\) 的素数在充分大的 \(N=p^r\) 上满足
\(\ell NH_N\equiv N H_{\lfloor N/\ell\rfloor}\not\equiv0\bmod\ell\)，因为这些正调和数只取有限多个不同的值。由素数定理并令 \(\epsilon\) 趋于零即得下界。
