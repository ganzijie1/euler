# Frobenius 单个系数的两个极限

固定奇素数 p，\(m=n-pl\)，设
\[
 w_l=\left(\frac{n!}{m!\,p^l l!}\right)^2,\quad
 R_n=-\frac{2p}{p-1}\frac{\sum_{0\le l\le n/p}w_l(H_m-H_l/p)}
 {\sum_{0\le l\le n/p}w_l}.
\]
权重是整数，因为括号内可计数恰有 l 个 p 循环且其余为不动点的置换。沿 \(n=p^k\) 有
\[
 \lim_{\mathbb R} R_n=-2\gamma-\frac{2\log p}{p-1},\qquad
 \lim_{\mathbb Q_p} R_n=\frac{2p}{p-1}\Gamma'_p(0).
\]

## 有限处

按[量子联络](gamma_quantum_line_zh.md)的基本矩阵计算，记 \(I_1=I(\pi_p t), I_2=I(\pi_p t^p)\)，S 也这样编号。下三角非对角元为
\[
 2S_1 I_2-2I_1 S_2/p+(1-1/p)a I_1 I_2.
\]
对数项正好相消。因 \(\pi_p^{2(1-p)}=p^{-2}\)，其 \(t^{2n}\) 系数为
\[
 \frac{\pi_p^{2n}}{n!^2}(1-1/p)(a-R_n)\sum_l w_l .
\]
在 \(n=p^k\) 时，前文对 \(I_1 I_2\) 的计算给出 \(\sum_l w_l\equiv2\bmod p\)。代入过收敛的 \(a=a_p\) 得 \(v_p(R_n-a_p)\ge c_p n-O_p(1)\)，其中 \(c_p>0\)。

## 实数处

令 \(b=n^{1/p}\)。在同余类 \(m\equiv n\bmod p\) 上把权重记为 W(m)，则
\[
 \frac{W(m+p)}{W(m)}
 =\frac{(n-m)^2}{((m+1)\cdots(m+p))^2}.
\]
这个比单调递减。对固定 \(0<\epsilon<1/2\)，在 \(m\le (1-\epsilon/2)b\) 时比值一致大于 \(1+c_{p,\epsilon}\)，在 \(m\ge(1+\epsilon/2)b\) 时一致小于 \(1-c_{p,\epsilon}\)，均对充分大的 n 成立。故在 \(|m-b|>\epsilon b\) 上权重占比为 \(O(n e^{-c'_{p,\epsilon}b})\)，调和数至多 \(O(\log n)\)，这部分可忽略。

其余项上有
\[
 H_m-H_l/p=(1-1/p)\gamma+(\log p)/p+O_p(\epsilon+1/b).
\]
先让 n 趋于无穷，再令 \(\epsilon\downarrow0\) 即得。实数论证对一般 n 同样成立。

## 归一化的区别

在实数处做与 \(x=\pi_p t\) 大小相同的伸缩 \(x=p^{1/(p-1)}t\)，衰减解的对数常数正是上式的实数极限。有限处采用 \(\log_p p=0\)，该项的局部对数消失。因此把实数端的极限当成有理候选斜率会丢掉伸缩修正。即便假设 \(\gamma\) 有理，实数极限也因 \(\log p\) 超越而超越。

[有理数核验](verify_gamma_quantum_line.py)覆盖四个素数，展示相邻项差的赋值及实数误差。
