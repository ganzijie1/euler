# 同时指定线性增长的局部精度

固定有限素数集 S。用[局部伸缩](gamma_cm_harmoniclocalorbit_zh.md)的记号，令 \(\alpha_2=2,\ \alpha_p=1\) 对奇 p。对任意固定 \(0<\eta<1/2\)，可在每个 p 独立指定
\[
 L_p(U)\equiv y_p\bmod p^{k_p},\qquad
 y_p\in p^{e_p}\mathbb Z_p,\quad
 k_p=\lfloor(1/2-\eta)(\alpha_p+1/(p-1))N\rfloor .
\]
对一切充分大的 N 都可取整数 \(r_j\) 给出
\[
 U=\sum r_j W_j,\qquad T(U)=0,\quad\deg U\le N,\quad
 \|U\|=O_{S,\eta}(N^{-2}).
\]
这里给出可实现的精度，未主张最优。

## 用一个极点分开各素数

写 \(B_p(X)=D(X)G_p(X)\)。所有极点均为单极点。点 \(-1/(2p)\) 为 \(B_p\) 的极点，且不属于其余 \(B_q\) 的极点集。事实上候选分母为 \(qX+s,2qX+s,2qX+q+s\)，其中 \(1\le s<q\)，约分后的极点分母整除 \(2q\)。

取整系数多项式 \(A_p\)，逐一乘入所有函数的其他极点对应的一次因子。于是 \(A_p B_q\) 对 \(q\ne p\) 为多项式，而
\[
 A_p(X)B_p(X)=P_p(X)+\frac{b_p}{2pX+1},\qquad b_p\in\mathbb Q^\times .
\]
固定足够大的整数 \(h_0\)，大于所有出现的多项式部分和 \(A_p\) 的次数。令 \(J=\lfloor\eta N/2\rfloor,\ H=\lfloor N/2\rfloor-1-J\)，对 \(h_0\le h\le H\) 取
\[
 U_{p,h}=\sum_{i=0}^h(-1)^i\binom hi D(J+i)A_p(J+i)W_{J+i}.
\]
T 为零，其他 \(L_q\) 全部精确为零。按部分分式，
\[
 L_p(U_{p,h})=\frac{b_p (2p)^h h!}{\prod_{i=0}^h(2p(J+i)+1)},\qquad
 m_{p,h}=v_p(L_p(U_{p,h}))=v_p(b_p)+\alpha_p h+v_p(h!).
\]

## 逐层选系数

先用前文的固定精度定理同时达到 \(m_{p,h_0}\) 位。再由 h 递增，给每个 \(U_{p,h}\) 选一个非负整数倍，达到下一层精度 \(m_{p,h+1}\)。所需系数严格小于 \(p^{\alpha_p+v_p(h+1)}\le p^{\alpha_p}(h+1)\)。到达 \(m_{p,H}\) 已超过目标精度，因为 \(v_p(H!)=H/(p-1)+O_p(\log H)\)。

## 实数代价

取 \(d=\max_p\deg(D A_p)\)。由 W 的定义，\(U_{p,h}\) 是对
\[
 (1-x)D(\theta)A_p(\theta)[x^J(1-x)^h],\qquad \theta=x\,d/dx
\]
施加 \(1-F_2\) 的结果。逐次求导并用积分核上界，
\[
 \|U_{p,h}\|\ll N^d\int_0^1 x^{J-1}(1-x)^{h-d+1}dx
 \ll_{h_0,\eta}N^{2d-h_0-2}
\]
对 \(h_0>d\) 成立。选 \(h_0\ge2d+3\)，即使把 \(O(N)\) 层和 \(O(N)\) 的系数都计入，额外代价也只有 \(O(N^{-3})\)。从而高精度与固定精度具有同一总范数上界。
