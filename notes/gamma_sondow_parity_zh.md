# 每阶一个整数的整除检验

这里给出一个不需要计算 \(\gamma\) 或对数的判据。所有参数由整数 \(h\ge2\) 明确决定。设
\[
 B_h=\prod_{p\le h}p^{\lfloor(h-1)/(p-1)\rfloor},
 \quad r_h=B_{h+1}/B_h=\prod_{p-1\mid h}p.
\]
取 \(m=2^b\) 为至少 \(4h\lceil\log_2 h\rceil\) 的最小二次幂。递推
\[
 c_0=1,\quad c_i=-\sum_{j=1}^i c_{i-j}/(j+1),\qquad
 L(s)= H_{s-1}-\sum_{j=1}^{m-1}\frac{c_j}{j\binom{s+j-1}j}
 -\frac1{m\binom{s+m-1}m}.
\]
定义有理数与整数
\[
 X_h=B_h((b+1)L(m)-bL(2m)),\quad
 n_h=\lfloor X_h+1/2\rfloor,\qquad
 z_h=n_{h+1}-r_h n_h .
\]
则 \(\gamma\) 无理当且仅当无穷多个 \(z_h\) 非零。进一步，令
\[
 e_h=\min\{j\ge0:\ \lfloor2^j X_h+1/2\rfloor\text{ 为奇数}\},
\]
空集时为无穷大。则 \(\gamma\) 无理当且仅当无穷多个 \(h\) 满足
\[
 e_h\le \lceil\log_2 r_h\rceil+1 .
\]
每个阶数只需要对一个有理数作舍入和二进制检查，或对前后两个最近整数作比较。

## 证明

由[正端点积分](gamma_sondow_positivecorner_zh.md)取消失阶 \(m\)，只乘 \(B_h\)，不要求整数分子。得
\[
 0<B_h\gamma-X_h\le 2(b+1)B_h\operatorname{Beta}(m,m)
 \le e^{-3h\log h}
\]
对充分大的 \(h\) 成立，因 \(\log B_h\le h\log h+O(h)\)，而 \(m\ge4h\log_2 h\)。又 \(\log r_h=O(\sqrt h\log h)\)。

若 \(\gamma\) 有理，充分大的 \(h\) 上 \(B_h\gamma\) 是偶整数，所有受检的二进伸缩也舍入到偶整数。此时 \(z_h=0\)。反过来，若 \(z_h\) 最终恒零，\(n_h/B_h\) 最终恒定，而极限为 \(\gamma\)。若奇偶检验最终总失败，记 \(J=\lceil\log_2 r_h\rceil+1\)。连续两次舍入的结果满足
\[
 |\lfloor 2^{j+1}X_h+1/2\rfloor-2\lfloor 2^j X_h+1/2\rfloor|\le 1.
\]
由于前一项是偶整数，差为零。因此 \(|X_h-n_h|\le2^{-J-1}\le1/(4r_h)\)，从而
\[
 |z_h|\le 1/(4r_{h+1})+1/4+o(1)<1.
\]
这又给出 \(z_h\) 最终恒零。

## 每阶只作一次整除检验

注意更直接的等价条件是
\[
 r_h\nmid n_{h+1}\quad\text{无穷多次成立}.
\]
事实上 \(|z_h|\le(r_h+1)/2+o(1)<r_h\)，而 \(z_h\equiv n_{h+1}\bmod r_h\)。这也说明为什么只检查 \(n_{h+1}\) 的奇偶性一般不能替代伸缩检验。若 \(h\) 为奇数，\(r_h=2\)，这时才直接化成奇偶性。

[有理数验证](verify_gamma_sondow_parity.py)对 \(2\le h\le32\) 逐项计算。31 次中有 21 次 \(r_h\nmid n_{h+1}\)，其中 14 次 \(n_{h+1}\) 为奇数。每次均核实 \(X_h\) 到真实值的误差界不足以改变舍入结果。这些数据只检验有限项。

## 改用距离

定义 \(j_h\) 为使 \(|X_h-n_h|2^{j_h}>1/2\) 的最小非负整数，当差为零时置为无穷大。若 \(j_h\) 有限且至少一，则 \(\lfloor 2^{j_h}X_h+1/2\rfloor\) 与 \(2^{j_h}n_h\) 之差为 \(\pm1\)，故为奇数。于是等价地可以只检验
\[
 4r_h\,|X_h-n_h|>1
\]
是否无穷多次成立。若最终总不成立，用上面的 \(z_h\) 估计即可。这个条件只含整数比较，不需要检查对数的数值。尚未证明无穷多次成立。
