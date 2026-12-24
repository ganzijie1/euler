# 有限分圆层中指数增长的无关系次数范围

设 \(p\ge5\)，取固定的互异下标 \(N_i\) 且均与 \(p\) 互素。令
\[
 u_{i,h}=p^{h-1}\log_p(1-\zeta_{N_ip^h}),\qquad
 u_h=(u_{i,h})_{i=1}^s.
\]
这些数都在 \(\mathbb Q_p(\zeta_{Lp^h})\) 中，\(L=\operatorname{lcm} N_i\)。存在常数 \(\kappa,C>0\)，使对充分大的 \(h\)，每个非零 \(\mathbb Q_p\) 系数多项式 \(P\)，若次数 \(D\le p^{\kappa h}\)，则
\[
 v_p(P(u_h))\le\min_\alpha v_p([X^\alpha]P)+CD.
\]

## 有效尺度

由[分歧层估计](gamma_cotangent_ramified_zh.md)，\(v_p(u_i-u_{i,h})\ge h-1\)。由[首阶差值](gamma_cotangent_measure_zh.md)，对每个非零行向量 \(A\) 及每个 \(R\ge0\)，有 \(R<r\le R+C_0\) 使
\[
 v_p(A(\sigma_r u-u))\le \min_i v_p(A_i)+R+C_0+1 .
\]
当 \(R+C_0+1<h-1\) 时，用 \(u_h\) 代替 \(u\) 后此界仍成立，所用列向量的整性也保留。故[多中心论证](gamma_cotangent_linear_zh.md)可照用，直到所需尺度超过此范围。

写 \(J=A_0+K\)，其中 \(A_0,K\) 是前文两次尺度增加量，令 \(\theta=1-1/(4(s+1))\)。每步使有效次数至多乘 \(\theta\)。取 \(l=\lfloor(h-C_0-3)/J\rfloor\)，前 \(l\) 步都可实施，因为第 \(j\) 步只需 \(R=(j-1)J+A_0\)。只要 \(D\theta^l<1\)，有效次数就已降到零。取任意
\[
 0<\kappa<-\log_p(\theta)/J
\]
即可。几何求和给出相同的线性赋值上界。

## 上限与单变量

记最小关系次数为 \(D_h\)。域次数至多 \(\varphi(L)p^{h-1}(p-1)\)，故只要 \(\binom{D+s}{s}\) 超过域次数，就必有非零关系。因而
\[
 p^{\kappa h}<D_h\ll_{p,L,s}p^{h/s}.
\]
单变量时，由[惯性赋值](gamma_cotangent_inertia_zh.md)直接在有限层取 \(1\le r<h\)，截掉后续层不会改变首项。因此分圆特征在 \(1+p\mathbb Z_p\) 内的作用至少有 \(p^{h-1}\) 个不同像，故 \(D_h\asymp_{p,L}p^h\)。
