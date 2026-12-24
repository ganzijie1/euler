# 移动迹在固定参数 1 上的短区间限制

取 \(2\le N\le M\)，令 \(c_N,\ldots,c_M\) 为整数，\(C=\sum|c_j|\)。若
\[
 B=\sum_{j=N}^M c_j F_j(1)\in\mathbb Z\setminus\{0\},
\]
则
\[
 \log C+2\sqrt M\ge\tfrac12 N\log N-O(N).
\]
因此即使只要求 \(\gamma\) 的系数为非零整数，若 \(\log C=o(N\log N)\)，也必须有
\(M\ge(1/16-o(1))N^2\log^2 N\)。

## 共同的阶乘同余

取[Gompertz 逼近](gamma_gompertz_congruence_zh.md)中的
\[
 Q_j=j!F_j(1),\quad
 Q_jG-P_j=j!\int_0^\infty e^{-t}t^j(1+t)^{-j-1}dt,\quad S_h=\sum_{i=0}^h(-1)^i i! .
\]
对 \(j\le M\) 都有 \(P_j\equiv Q_jS_{2M}\pmod{(j!)^2}\)。故
\[
 A'=\sum c_j P_j/j!\in\mathbb Z,\qquad A'\equiv B S_{2M}\pmod{N!}.
\]
且 \(|A'-BG|\le C,\ |B|\le C e^{2\sqrt M}\)。后一式由 \(F_j(1)\le\sum j^k/(k!)^2\le e^{2\sqrt j}\) 给出。

取 \(m=\lfloor N/2\rfloor\)。对 \(i=m,m+1\)，\(A' Q_i-BP_i\) 均被 \((m!)^2\) 整除，因为 \((m!)^2\mid N!\)。相邻逼近对的行列式非零，故至少一个绝对值不小于 \((m!)^2\)。另一方面
\[
 |A'Q_i-BP_i|\le C i!(e^{2\sqrt i}+e^{2\sqrt M}).
\]
代入即得。这里的 \(A'\) 是辅助的 Gompertz 分子，未使用[移动迹](gamma_laguerre_trace_shift_zh.md)中 \(W_j\) 的整性，故调整这一项的分母无法单独绕过该界。

## 反向构造及精确格

记 \(v_j=(Q_j,P_j)/j!\)，\(S=S_{2M}\)。若整数 \(B,A'\) 满足 \(A'\equiv BS\bmod N!\)，则它们必在 \(v_N,v_{N+1}\) 的整数张成中。将第二坐标减第一坐标的 \(S\) 倍后，两行分别为 \((F_j,D_j)\)，其中 \(D_j\in j!\mathbb Z\)。行列式为 \(\pm1/(N+1)\)，故解整数性直接来自
\[
 (N+1)B D_j,\quad (N+1)(A'-BS)F_j\in\mathbb Z\qquad(j=N,N+1).
\]
因而当 \(M>N\)，全体整数输出恰是上述同余格。

设 \(R_j=GF_j-P_j/j!\)，\(E=GB-A'\)。当 \(F_M/R_M\ge2F_N/R_N\) 时，存在同样输出的整数权重，满足
\[
 C\ll M^2+|B|/F_M+|E|/R_N
       +|B|R_M/(F_M R_N)+|E|F_N/(F_M R_N).
\]
先仅用第 \(N,M\) 行实系数求解，行列式下界 \(F_M R_N/2\) 给出四项。再与任一整数解作差。此差在实核中，而由 \(\mathcal L v_j=0\)，所有 \(N<j<M\) 的三项递推向量因首项位置各异，构成实核的一组整数基向量（只要求实线性张成）。将差的展开系数独立取整，每个向量一范数为 \(O(M)\)，总增加至多 \(O(M^2)\)。

由狄利克雷逼近，对 \((G-S)/N!\) 可取
\[
 1\le B\le\lceil N!e^{3\sqrt N}\rceil,\qquad
 |E|\le e^{-3\sqrt N}.
\]
取 \(M=\lceil (N\log N)^2/4\rceil\)。由 Stirling 及 \(F_M\ge\binom M{\lfloor\sqrt M\rfloor}/\lfloor\sqrt M\rfloor!\)，可得 \(B/F_M\to0\)。且 \(R_N=e^{-(2+o(1))\sqrt N}\)，故可实现 \(C=O(M^2)\)。这说明让第一坐标成为非零整数所需的区间终点在 \(N^2\log^2 N\) 量级。
