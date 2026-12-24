# 只检查平移差分取整后的奇偶性

对偶数 \(d\) 令 \(b_d=(d!)^2,\ \sigma=(-1)^{d/2},\ q_d=((d+1)(d+2))^2\)。取 \(J_d\) 为使 \(2^{J_d}\ge2q_d\) 的最小整数。对 \(0\le j\le J_d\) 取 \(t=2^j\)，令 \(a\) 为满足
\[
 t L_d(a)\le 3/4,\qquad L_d(a)=
 2b_d\frac{|B_{d+2}|}{d+2}\prod_{i=0}^d(a+i)^{-1}\sum_{i=0}^d(a+i)^{-1}
\]
的最小正整数。这里 \(B_{d+2}\) 是 Bernoulli 数。定义纯有理数
\[
 X_{d,j}=t\sum_{i,k=0}^d c_i c_k(h_{a+i}+h_{a+k}-h_{(a+i)(a+k)}),\quad
 c_i=(-1)^i\binom di(a+i)^d,\quad h_n=H_n-\frac1{2n}.
\]
则有充要条件
\[
 \gamma\notin\mathbb Q
 \iff
 \text{有无穷多个偶数 }d\text{ 各有至少一个 }j\le J_d
 \text{ 使 }\lfloor X_{d,j}+1/2\rfloor\text{ 为偶数}.
\]

## 误差界

由[平移差分](gamma_inverse_shift_zh.md)及[有理主项](gamma_inverse_critical_zh.md)，因 \(1\le t<4q_d\)，一致有 \(a/d^3\to1/(2\pi e^3)\)。这是将 \(a=Cd^3+O(1)\) 的主项分别在极限常数两侧比较得到的，\(L_d(a)\) 随 \(a\) 严格递减。又 \(L_d(a-1)/L_d(a)=1+O(d/a)\)。故一致有
\[
 t b_d\gamma-X_{d,j}=\sigma(3/4+O(d^{-2})).
\]
记 \(n_{d,j}=\lfloor X_{d,j}+1/2\rfloor+\sigma\)，则
\[
 e_{d,j}=n_{d,j}-2^j b_d\gamma,\qquad
 -1/4-o(1)\le \sigma e_{d,j}\le 3/4+o(1).
\]

## 进位

若 \(\gamma\) 有理，则 \(b_d\gamma\) 最终为偶整数，区间内唯一可能的整数误差为零，因此取整值均为奇数。

反之，若所有充分大的偶数 \(d\) 的全部取整值均为奇数，则所有 \(n_{d,j}\) 均为偶数。相邻两项满足
\[
 \sigma(n_{d,j+1}-2n_{d,j})=\sigma(e_{d,j+1}-2e_{d,j})
 \in[-7/4-o(1),5/4+o(1)].
\]
区间内唯一偶数是零。可知 \(|e_{d,0}|\le(3/4+o(1))/(2q_d)\)。于是
\[
 |n_{d+2,0}-q_d n_{d,0}|\le |e_{d+2,0}|+q_d|e_{d,0}|<1
\]
最终成立。该整数为零，故 \(n_{d,0}/b_d\) 最终恒定，极限为 \(\gamma\)，证毕。

尚未证明偶数取整值无穷次出现。这个判据只用每个 \(d\) 的 \(O(\log d)\) 个取整值，定义中没有调用 \(\gamma\) 的小数位。
