# 对偶误差的量级最优

在[线性区间对偶引理](gamma_cubic_dual_linear_zh.md)中，\(c/R\) 的阶数不能统一改善到任意更大的误差尺度。

令 \(D=2L_{2R}\)，\(D'=2L_{48R+8}\)，选素数 \(R<p<2R\)。对充分大的 \(R\)，\(v_p(D')=1\)。由中国剩余定理取整数 \(\lambda\) 使
\[
 \lambda\equiv0\pmod{D'/p},\qquad
 \lambda\equiv2L_{50}\pmod p.
\]
对所有 \(R/4\le n\le48R+8\)，分母中不含 \(p\) 的项乘以 \(\lambda\) 后均为整数。其余项给出
\[
 \lambda U(n)\equiv
 \frac{2L_{50}}p\left(H_{\lfloor n/p\rfloor}
 -\frac{\mathbf1_{p\mid n}}{2\lfloor n/p\rfloor}\right)\pmod1 ,
\]
零下标处的第二项约定为零。由于括号内的每个分母整除 \(2L_{50}\)，右端绝对值一致为 \(O(1/R)\)。故 \(b=0,f=0\) 已给出这个量级的对偶关系。反过来，任何 \(t\equiv\lambda\bmod D\) 都是非零的 \(D/p\) 倍数，故其绝对值至少为 \(D/p\)。这远大于 \(R^2\cdot O(1/R)\)。

这个例子在任意整数目标 \(s,a\) 上给出零相位，因此只说明恢复 \(\lambda\) 代表的界有极限，不能独立排除某个有理候选。
