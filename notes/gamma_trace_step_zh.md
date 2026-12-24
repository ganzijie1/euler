# 分母整除阶乘的积分判据

固定正整数 \(t\)，记 \(n=kt,\ D_k=(n+t)!/n!\)，定义
\[
 E_t=\sum_{h\ge0}\frac1{(ht)!},\qquad
 L_t=\int_0^\infty e^{-x}\log x\sum_{h\ge0}\frac{x^{ht}}{((ht)!)^2}\,dx .
\]
令 \(u_k=H_{D_k^2}-\log(D_k^2)\)，记 \(\langle\cdot\rangle\) 为居中小数部分，置
\[
 Y_k=\langle n!(L_t-H_n E_t)+u_k\rangle,\quad Z_k=D_k Y_k+u_k .
\]
则 \(Z_k\to0\) 当且仅当 \(t!\gamma\in\mathbb Z\)。更强地，如果 \(\gamma\) 无理，则每个 \(0<\epsilon<1/2\) 都有
\[
 \limsup_{K\to\infty}K^{-1}\#\{k<K: |Z_k|\le\epsilon,\ |Z_{k+1}|\le\epsilon\}\le 2\epsilon.
\]

## 证明

对数矩为 \(j!(H_j-\gamma)\)，由 Gamma 积分求导得出。取绝对值时，负对数部分的积分至多为 1，正对数部分至多为 \((j+1)!\)，足以逐项积分。令
\[
 A_k=\sum_{0\le h<k} n!/(ht)! .
\]
因为 \(n!(H_{ht}-H_n)/(ht)!\) 在 \(ht\le n\) 时是整数，且 \(u_k=\gamma+O(D_k^{-2})\)，得到
\[
 Y_k\equiv -\gamma A_k+(-\gamma+O_t(1/n))/D_k\pmod 1.
\]
这里第一项尾和的调和数差至多 \(t/(n+1)\)，再往后各项的阶乘比至多依次为 \(D_k^{-2},D_k^{-3},\ldots\)，调和数差至多线性增长。

每个 \(A_k\) 都被 \(t!\) 整除，故 \(t!\gamma\) 为整数时 \(Z_k=O_t(1/n)\)。另一方面由 \(A_{k+1}=D_k(A_k+1)\) 得
\[
 Z_k-Y_{k+1}\equiv D_k\gamma+O_t(1/n)\pmod 1 .
\]
若相邻两项都满足界，则 \(|Y_{k+1}|=O(1/D_{k+1})\)，所以 \(\|D_k\gamma\|\le\epsilon+O_t(1/n)\)。无理时 \(D_k\gamma\) 是首系数 \(t^t\gamma\) 无理的多项式，由 Weyl 等分布定理得所述上界。若 \(\gamma=a/b\) 既约且 \(Z_k\to0\)，沿 \(k\equiv0\bmod b\) 有 \(D_k\equiv t!\bmod b\)，故 \(b\mid t!\)。

## 限制

这个判据把分母问题转到单个实积分。若只用相邻两项的同余式，排除收敛就要控制 \(\|D_k\gamma\|\)。对任意实参数替换对数矩中的 \(\gamma\) 并同步更换中心，上述代数推导仍成立。还需要利用积分核的特殊性质。
