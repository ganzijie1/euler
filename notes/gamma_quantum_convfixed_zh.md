# 每个连续 2p 项中都有对数级赋值的卷积系数

沿用[量子联络卷积](gamma_quantum_convnormal_zh.md)，\(p\ge5\) 固定，写 \(c_n=[t^{2n}]I(\pi_pt)I(\pi_pt^p)\)。则
\[
 \min_{0\le j<2p}v_p(c_{n+j})=O_p(\log(n+2)).
\]
因各项赋值非负，只需证明上界。

## 有限阶递推

取 \(x=(\pi_p t)^2,\ \theta=x\,d/dx\)，定义
\[
 y=\sum_{k\ge0} x^k/(k!)^2,\qquad
 z=\sum_{k\ge0}(x^p/p^2)^k/(k!)^2 .
\]
于是 \(\theta^2y=xy,\ \theta^2 z=x^p z\)。令 \(f=yz,\ g=(\theta y)z,\ h=y(\theta z),\ k=(\theta y)(\theta z)\)。由乘法公式，
\[
 \theta f=g+h,\quad\theta g=xf+k,\quad
 \theta h=x^p f+k,\quad \theta k=xh+x^p g.
\]
下标表示幂级数系数。由前三式
\[
 2g_j=j f_j+(f_{j-1}-f_{j-p})/j,\quad
 2h_j=j f_j-(f_{j-1}-f_{j-p})/j,\quad
 2k_j=j^2 f_j-f_{j-1}-f_{j-p}.
\]
代入最后一式，对于 \(j\ge2p\) 得
\[
 j^3 f_j=(2j-1)f_{j-1}+(2j-p)f_{j-p}
 -\frac{f_{j-2}}{j-1}
 +\left(\frac1{j-1}+\frac1{j-p}\right)f_{j-p-1}
 -\frac{f_{j-2p}}{j-p}.
\]
且 \(c_j=\pi_p^{2j} f_j\)。从右向左解出最早一项并换成 \(c\) 后，每向前一个下标，块内最小赋值至多损失
\[
 4p/(p-1)+v_p(j-1).
\]
确实清除最早项的分母只须乘 \(j-p\)，其余可能分母只剩 \(j-1\)，换尺度最多引入 \(\pi_p^{-4p}\)。

## 把较长区间的密度压到固定长度

对 \(n\) 附近任意长度至多 \(\log^2 n\) 的连续区间，[短区间估计](gamma_quantum_convblocks_zh.md)的证明给出至多 \(C_p\log n\) 个下标满足 \(v_p(c_i)>C'_p\log n\)。这里使用该证明中 \(L=\lceil4\log_p(4n)\rceil\)，同时吸收数位和与进位次数的确定性上界。

从 \(n,\ldots,n+2p-1\) 向较小下标递推 \(H=\lceil 2(C_p+1)\log n\rceil\) 步。出现的 \(v_p(j-1)\) 之和至多
\[
 \sum_{b\le\log_p(2n)}(H/p^b+1)=O_p(\log n).
\]
故若原始块内最小赋值超过充分大的常数乘 \(\log n\)，前面 \(H\) 项都将超过短区间阈值，矛盾。

## 同时逼近两端

在每个这样的块中选 \(v_p(c_i)\) 最小的下标 \(i\)，可只用整数 \(R_i\) 和数位和选择。对应[有理数 \(A_i\)](gamma_quantum_convblocks_zh.md)同时满足
\[
 A_i\longrightarrow-2\gamma-2\log p/(p-1),\qquad
 v_p(A_i-a_p)\ge \alpha_p i-O_p(\log i).
\]
其中有限处沿用真正 Frobenius 矩阵的过收敛性。该结论不需要预先指定极稀疏的素数幂下标。

[五个素数的精确分数检验](check_gamma_quantum_convfixed.py)逐项比较两级数直接卷积与递推，在 \(p=5,7,11,13,17,\ 2p\le j\le240\) 共核对 1099 个等式。
