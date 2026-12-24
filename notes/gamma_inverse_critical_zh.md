# 临界分母处的整除判据

采用[平移差分](gamma_inverse_shift_zh.md)，取 \(d\) 为趋于无穷的偶数，\(a=d^3\)，设 \(b_d=(d!)^2,\ \sigma_d=(-1)^{d/2}\)。用 \(A_d\) 记该文的原始调和值。以下构造均只使用整数与有理数。

## 临界尺度

用 \(B_j\) 记 Bernoulli 数。令
\[
 L_d=2b_d\,\frac{|B_{d+2}|}{d+2}
 \prod_{i=0}^d(a+i)^{-1}\sum_{i=0}^d(a+i)^{-1}.
\]
由偶次 zeta 值公式及平移差分中的导数估计，
\[
 b_d\gamma-A_d=\sigma_d L_d(1+O(d^{-2})),\qquad
 -\log L_d=(3+\log(2\pi))d+O(\log d).
\]
取 \(R_d=3/(4L_d)\)。令 \(P_d\) 为不超过 \(R_d/d\) 的最大连续首段素数乘积，取
\[
 M_d=P_d\lfloor R_d/P_d\rfloor .
\]
则 \(M_dL_d=3/4+O(1/d)\)。由素数定理，首段之后的下一素数为 \(O(d)\)，故取整因子为 \(O(d^2)\)。每个整除 \(M_d\) 的素数幂均为 \(O(d^3)\)，所以 \(M_d\mid\operatorname{lcm}(1,\ldots,N-1)\)，其中 \(N=(a+d)^2\)。

## 整除判据

令 \(j_d=\lfloor M_d A_d+1/2\rfloor\)。由[调和值投影](gamma_inverse_free_zh.md)，可以用整数权重实现 \(j_d/M_d\)，保持质量、对数和及前 \(d/2\) 个倒数偶次矩。此时
\[
 \frac14-o(1)\le \sigma_d(M_db_d\gamma-j_d)\le\frac54+o(1).
\]
特别地，若 \(\gcd(M_d,j_d)\) 在子列上无界，则可证明无理性。下述条件是充要的
\[
 \gamma\in\mathbb Q\quad\Longleftrightarrow\quad
 M_d\mid j_d+\sigma_d\quad\text{对一切充分大的偶数 }d .
\]
若 \(\gamma\) 有理，则 \(b_d\gamma\) 最终为整数，由上界区间内只有整数 1 即得。反向取 \(z_d=(j_d+\sigma_d)/M_d\)，则 \(z_d\) 最终为整数且
\[
 |b_d\gamma-z_d|\le 1/M_d.
\]
设 \(q_d=((d+1)(d+2))^2\)。整数 \(z_{d+2}-q_d z_d\) 的绝对值至多 \(1/M_{d+2}+q_d/M_d\to0\)，故最终为零。因此 \(z_d/b_d\) 最终为常数，极限即 \(\gamma\)。

## 可以减少到多项式大小的模数

取 \(U_d\) 为首个达到 \(d^4\) 的连续首段素数乘积。置
\[
 t_d=M_d/P_d,\qquad m_d=t_d U_d.
\]
有 \(m_d=O(d^6\log d)\)，因为跨过 \(d^4\) 的那个素数为 \(O(\log d)\)。则
\[
 \gamma\in\mathbb Q\quad\Longleftrightarrow\quad
 m_d\mid j_d+\sigma_d\quad\text{对一切充分大的偶数 }d .
\]
正向由 \(m_d\mid M_d\) 得到。反向令 \(z_d\) 仍如上，分母整除 \(P_d/U_d\)。由 Stirling 公式和 \(a=d^3\) 得到
\(L_d\sim (4/\sqrt{2\pi}) d^{-5/2}(2\pi e^3)^{-d}\)
，所以 \(M_{d+2}/M_d\to (2\pi e^3)^2\)，且 \(P_d\mid P_{d+2}\) 最终成立。

由于 \(U_d\mid U_{d+2}\)，差 \(z_{d+2}-q_d z_d\) 乘 \(P_{d+2}/U_d\) 得到整数，其绝对值至多
\[
 \frac{1+q_d M_{d+2}/M_d}{t_{d+2}U_d}=O(1/d).
\]
这就迫使差最终为零。

