# 有界分母时的频率限制

用[全频率](gamma_cm_dirichletfull_zh.md)的记号，写
\[
 Z_p=\sum_{k=1}^{(p-1)/2}c_k A_{p,k},\quad c_k\in\mathbb Q,\quad
 \sum c_k=1,\qquad H_p^2=p\operatorname{Var}(\partial_u Z_p).
\]
则对所有 \(k\) 一致有
\[
 |c_k|\ll H_p/k.
\]
因此若共同分母整除 \(D\)，非零系数只能出现在 \(k\ll DH_p\)。若 \(D,H_p\) 都有界，则只有有限个系数向量可用。如果还能做到 \(Z_p\to0\)，取常向量子列可知 \(\gamma=-\sum c_k\log k\)，将推出 \(\gamma\) 超越。

## 反演

记 \(n=(p-1)/2\)，在奇特征上取平均。由余切正交公式，
\[
 n\alpha_\chi=L(1,\chi)\sum_k b_k\bar\chi(k),\qquad
 b_k=c_k\frac p\pi\tan(\pi k/p).
\]
于是
\[
 k|c_k|\le |b_k|\le(\mathbb E_p|n\alpha_\chi|^2)^{1/2}
 (\mathbb E_p|1/L(1,\chi)|^2)^{1/2}.
\]
第一因子为 \(H_p\sqrt{n/p}\)。

## 负二次矩的一种初等上界

先对非实特征用 \(3+4\cos t+\cos2t\ge0\) 和 Euler 乘积得到
\[
 1\le\zeta(1+h)^3|L(1+h,\chi)|^4 |L(1+h,\chi^2)| .
\]
因 \(\chi^2\) 非主，右侧最后一因子为 \(O(\log p)\)，且 \(1\le s\le2\) 上 \(|L'(s,\chi)|\ll\log^2 p\)，均由截断到 \(p\) 再分部求和得到。令 \(h=(\log p)^{-16}\)，则 \(|L(1,\chi)|\gg(\log p)^{-49/4}\)，因移动误差 \(O((\log p)^{-14})\) 更小。

唯一可能的实奇特征是二次特征。对 \(p>3\)，\(\sum_{a<p}a\chi(a)\equiv0\bmod p\) 由 Euler 判别及有限域幂和得到。故 \(L(0,\chi)\) 为非零整数，函数方程给出 \(|L(1,\chi)|=\pi |L(0,\chi)|/\sqrt p\)，其对平均的贡献有界。

对非实特征令 \(R=\lfloor p^{1/3}\rfloor,\ M=\sum_{d\le R}\mu(d)\chi(d)/d\)。有 \(\mathbb E_p|M|^2\le\zeta(2)\)。把 \(L\) 截断到 \(R\)，按[整块估计](gamma_cm_dirichletfull_zh.md)均方根误差为 \(O(R^{-1/2})\)，乘 \(M\) 后至多多出 \(O(\log p)\)。截断乘积减去 1 仅在 \(R<j\le R^2\) 有系数，模至多 \(\tau(j)/j\)。因 \(2R^2<p\) 对大 \(p\) 成立，正交性给出
\[
 \mathbb E_p|LM-1|^2\ll R^{-1}\log^2 p+
 \sum_{j>R}\tau(j)^2/j^2\ll R^{-1/2},
\]
用到 \(\tau(j)\ll j^{1/4}\)。故非实特征上 \(1/L-M\) 的均方贡献趋零。合并实特征就得所需的一致上界。
