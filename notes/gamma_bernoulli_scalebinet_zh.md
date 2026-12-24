# 尺度参数与 Binet 余项的精确关系

记 \(w(t)=1/(e^{2\pi\sqrt t}-1)\)，\(F(N)=\gamma+\log N-f_N\)。在[整数尺度](gamma_bernoulli_scale_zh.md)中取 \(n=qN\)，置 \(v=q^{-2}\)。则
\[
 J_m(qN)-f_N=\sum_{k=1}^m(-1)^{k-1}
 \frac{\int_0^\infty \prod_{j=1}^{k-1}(t+j^2v)w(t)\,dt}
 {\prod_{j=1}^k(N^2-j^2v)} .
\]
此式对所有正整数 \(q\) 成立，包含 \(q=1\) 的逆差分。证明可将 \(F(N)\) 中的 \(1/(N^2+t)\) 逐次写成
\[
 \frac1{N^2-j^2v}\left(1-\frac{t+j^2v}{N^2+t}\right).
\]
所得前 \(m\) 项与尺度式都是 \(1/\prod_{j=1}^k(N^2-j^2v)\) 的线性组合，固定 \(m,q\) 后余项都是 \(O(N^{-2m-2})\)。比较首个非零差异项的无穷远阶数即可证明系数相同。

## 改变尺度

把右端加 \(f_N\) 记为 \(A_m(v)\)，则所有实数 \(v<N^2/m^2\) 上
\[
 \gamma+\log N-A_m(v)=
 \frac{(-1)^m}{D(v)}
 \int_0^\infty\frac{\prod_{j=1}^m(t+j^2v)}{N^2+t}w(t)\,dt,\qquad
 D(v)=\prod_{j=1}^m(N^2-j^2v).
\]
对 \(v\ge0\)，误差绝对值随 \(v\) 严格递增。极限 \(v=0\) 为 Euler–Maclaurin 截断。若对 \(m+1\) 个互异尺度取 Lagrange 权重 \(\ell_i(v)\)，则
\[
 A_m(v)=\sum_{i=0}^m\frac{\ell_i(v)D(v_i)}{D(v)} A_m(v_i).
\]
因为 \(D(v)A_m(v)\) 的次数至多 \(m\)，且右边权重和为 1。因此这些尺度可以精确外推至负参数，此时余项不再自动同号。引入重复的正根可以恢复非负性。
