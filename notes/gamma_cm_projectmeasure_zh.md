# 固定尺度的共同分母和逼近指数

这里采用 [Chudnovsky、Fischler 和 Rivoal 预印本定理 1](https://hexagonmath.org/pdf/2612.00136v1#page=3)，并使用 [Ein 取值独立性](gamma_ein_value_orbit_zh.md)。设 \(x_i\) 为 m 个相异正有理数，记
\[
 T_i=E_1(x_i),\qquad G_i=e^{x_i}T_i,
 \qquad X_i=\operatorname{Ein}(x_i).
\]
矩阵 V 第 i 列为 \(x_i\) 的素数赋值向量，只用出现的有限个素数。定义
\[
 d=m-\operatorname{rank} V,\qquad
 d_0=m-\operatorname{rank}\begin{pmatrix}V\\1\ \cdots\ 1\end{pmatrix}.
\]

## 原始端点

若 \(d_0>0\)，对任意 \(\epsilon>0\) 和正整数 B 有
\[
 \max_i\|BT_i\|_{\mathbb R/\mathbb Z}\gg_\epsilon B^{-1/d_0-\epsilon}.
\]
若 \(\gamma\) 有理，只要 \(d>0\) 就可以用 d 替代 \(d_0\)。

证明取增广矩阵或 V 的核的一组整数基行 \(w_l\)，共 h 行。则
\(\xi_l=\sum_i w_{li}T_i=\sum_i w_{li}X_i-\gamma\sum_i w_{li}\)。
在各自假设下，\(\xi_l\) 是有理系数 E 函数在 1 的值，且连同 1 线性无关。令 \(A_l\) 为 \(B\xi_l\) 的最近整数，在边长 \(\lceil B^{1/h}\rceil\) 的整数盒内按模 B 的内积分类，取两点之差得非零整数行 b，满足 \(B\mid\sum b_l A_l\)，高度 \(O(B^{1/h})\)。于是
\[
 B^{-(h+\eta)/h}\ll_\eta
 \left|\sum b_l\xi_l-\frac{\sum b_l A_l}{B}\right|
 \ll B^{1/h-1}\max_i\|BT_i\|.
\]
第一步即引文定理。取 \(\eta=h\epsilon\) 即证。

对 \(x_i=2^i,\ 1\le i\le m,\ m\ge3\)，两界指数为 \(1/(m-2)\) 与 \(1/(m-1)\)。若能找到无穷多个 B 使共同误差小于 \(B^{-1/(m-1)-\epsilon}\)，就能排除欧拉常数有理。尚未找到这种序列。
## 有指数因子的端点

[投影算子](gamma_cm_dickmanproject_zh.md) 给出的有理数直接逼近的是 \(G_i\)。取非零整数行 w，满足 \(Vw=0\)。若 \(\gamma\) 未知，再要求 \(\sum w_i=0\)。记 w 的非零位置数为 h。则
\[
 \max_{w_i\ne0}\|BG_i\|\gg_\epsilon B^{-h-\epsilon}.
\]
事实上取 \(x_*\) 为这些点之一，用 \(A_i\) 表示最近整数。则
\[
 \sum_i w_i e^{x_*-x_i}(BG_i-A_i)
 = B e^{x_*}\sum_i w_i(X_i-\gamma)-\sum_i w_i A_i e^{x_*-x_i}.
\]
右侧是 h+1 个有理系数 E 函数值的整数线性组合，含常数 1。在给定假设下由指数和 Ein 联合独立性，这些值线性无关，适用同一定理。

特别是若 \(\gamma\) 有理，对 \(x_1=4,x_2=16,\ w=(2,-1)\)，任何共同分母为 B 的两个有理数，最大绝对误差均至少为 \(c_\epsilon B^{-3-\epsilon}\)。另一方面，若只用投影步长并选固定 M，在这两点都有 \(\lambda_i=M_{\rm odd}/2^{h_i}\)（d 充分大），\(h_i=d+O(\log d),3d+O(\log d)\)。每个 \(S_d(x_i)\) 的分母也至多 \(2^{h_i}\)，因为在 2 处步长的最小赋值对充分大的 d 由 \(k!\) 已含 M 的 k 达到。故共同分母可取 \(2^{3d+O(\log d)}\)，最近格点的一般误差上界仅为 \(2^{-d+O(\log d)}\)。要用这个办法得到矛盾，还需证明存在显著额外的约分或异常精确的逼近。


