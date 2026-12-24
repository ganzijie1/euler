# 两个 Taylor 截断式的比值

沿用[截断修正](gamma_floor_ein_project_cut_zh.md)，令 \(m=2^k,\ k\ge2,\ m=L^{\beta+o(1)}\)，\(\beta\ge0\) 固定。定义
\[
 S_L=\sum_{j=0}^L\frac{m^j}{j!},\qquad
 R_L=\frac1{S_L}\sum_{j=0}^L D_j\frac{m^j}{j!},
 \qquad D_j=H_j-k(H_j-H_{\lfloor j/2\rfloor}).
\]
令 \(q_L\) 为 \(R_L\) 的既约分母。则
\[
 \log q_L\ge\big(\tfrac12\max(1,\beta)-o(1)\big)L\log L.
\]
特别是分子和分母的 Taylor 截断相除并约分后，仍有这个下界。

## 与两个地方的函数值相比

有 \(|R_L|\le\max_{j\le L}|D_j|=O(\log L)\)，故高度与分母的对数差可忽略。无穷级数之比是 \(G_k(m)\)，因为分子的无穷级数为 \(e^mG_k(m)\)。2 进处 \(S_L,e^m\) 均为单位。两个尾项的 2 进绝对值都至多
\(\exp((-\beta+o(1))L\log L)\)。当 \(0\le\beta<1\) 时，两尾项的实数绝对值至多 \(\exp((\beta-1+o(1))L\log L)\)。在实数处 \(S_L\ge1\)，所以[两处投影](gamma_floor_ein_project_local_zh.md)在 \(D=\lfloor L/2\rfloor\) 时直接给出结论。

若 \(\beta\ge1\)，仍取 \(D=\lfloor L/2\rfloor\)。用[临界尺度的行高度估计](gamma_floor_ein_project_cut_zh.md)得整数行 \(A,B\)，其中
\[
 \log\max(1,|A|,|B|)\le (\beta+O_\beta(\eta)+o(1))D\log D,\qquad
 I=q_L(A+B R_L)\ne0.
\]
2 进处 \(I\) 的负对数绝对值至少为 \((\kappa\beta/2+o(1))L\log L\)。实数绝对值的对数至多为 \(\log q_L+(\beta+O_\beta(\eta)+o(1))D\log D\)。令齐次次数趋于无穷、\(\eta\to0\) 即得。

## 对实误差的含义

当 \(m\to\infty,\ \beta<1\) 时，实数尾项远小于 \(G_k(m)-\gamma\sim(k+1)e^{-m}/m\)。故 \(q_L|R_L-\gamma|\to\infty\)。当 \(\beta>1\) 时，末项支配比值，
\[
 R_L=D_L+O((L/m)\log L)=\log(L/m)+\gamma+o(1).
\]
这时 \(R_L\) 本身不逼近 \(\gamma\)。剩下须考察的是 \(m=L^{1+o(1)}\)。
