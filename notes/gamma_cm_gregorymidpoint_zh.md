# 弱整性迫使中点取值高度整除

沿用[Gregory 截断](gamma_cm_gregorysmall_zh.md)，取 \(n=N-1\)，
\[
 u_n=\sum_{j=1}^n2^{n-j}/j,\qquad
 h_n=\max_{1\le j\le n}(\lfloor(j-1)/2\rfloor+v_2(j)).
\]
若 \(S\in\mathbb Z\)，则
\[
 \boxed{v_2(C(-1))\ge n-v_2(u_n)-h_n .}
\]
不需要对数消去条件。[三个正例](gamma_cm_gregorylarge_zh.md)的下界分别为 \(49,56,67\)，实际赋值为 \(50,58,68\)。

## 分离二进极点

令 \(A(z)=-\log(1-z)/z=(1-z/2)B(z)\)。二进对数给出 \(A(2)=0,\ B(2)=1\)，后者由求导。对于 \(i\ge1\)，
\[
 [z^i]B=2^{-i}\sum_{h=0}^i\frac{2^h}{h+1}
 =-2^{-i}\sum_{h>i}\frac{2^h}{h+1}
\]
的赋值至少为 \(-i/2\)。确实 \(h-i-\lfloor\log_2(h+1)\rfloor\ge1-\lfloor\log_2(i+2)\rfloor\ge-i/2\)。因 \(B(0)=1\)，\(C(1-z)/B(z)=\sum b_i z^i\) 也有 \(v_2(b_i)\ge-i/2\)。于是
\[
 q_j-2^{-j}C(-1)=-\sum_{i>j}2^{i-j}b_i
\]
赋值至少为 \((1-j)/2\)。除以 j 后求和，得 \(v_2(S-2^{-n}u_n C(-1))\ge-h_n\)，证毕。

## 几乎所有阶数

在 \(X\le n\le2X\) 中，若两个位置 \(n,n+k\) 满足 \(v_2(u_n),v_2(u_{n+k})\ge H\)，则
\[
 u_{n+k}-2^k u_n=\sum_{j=1}^k 2^{k-j}/(n+j)
\]
也具有该整除性。乘所有分母的乘积后得到小于 \((4X)^k\) 的正整数，故 \(k>H/\log_2(4X)\)。取 \(H=\log^2 X\)，例外点至多 \(O(X/\log X)\) 个。因而自然密度一的阶数上，弱整性必有
\[
 v_2(C(-1))\ge N/2-O(\log^2 N).
\]
若 \(C(-1)\ne0\)，则 \(\|P\|_\infty\ge |P(1/2)|\ge 2^{-N/2-O(\log^2 N)}\)。特别地，严格正的候选不能沿这些阶数达到[指数小格向量](gamma_cm_gregorysmall_zh.md)最强的范数界。允许中点为零时仍可实现非负性。
