# 多项式长度与有理逼近下界

对[变阶判据](gamma_quantum_stair_zh.md)或[改变参数的版本](gamma_quantum_tilted_zh.md)，以下两项等价。

1. 存在固定 \(A>0\)，充分大 N 时有 \(K(N)\le N^A\)。
2. 存在固定 \(B>0\)，充分大正整数 q 和任意整数 p 满足
\[
 |\gamma-p/q|\ge \exp(-(\log q)^B).
\]
第二项允许非既约分数。

## 两个辅助常数的联合下界

设 \(f=\operatorname{Ein}(1)\)。先证明对充分大 H 和非零整数三元组 \((u,v,w)\)，若各坐标模长至多 H，则
\[
 |u+v/e+w f|\ge\exp(-O(\log H\log\log H)).
\]
取[伴随矩阵的三行](gamma_quantum_dualrec_zh.md)，这里专门用 \(h=J-1\)。因矩阵可逆，\(uD_J+v B_J-w A_J\) 至少一个分量为非零整数。由两种指数逼近，得到
\[
 1\le\|D_J\|_\infty |u+v/e+w f|+
 H\exp(-J\log4+O(\sqrt J+\log J)).
\]
取 \(J=\lceil2\log H\rceil\)，并用 \(\|D_J\|\le e^{O(J\log J)}\)，得证。

## 从短证书得到下界

若 \(\eta=|q\gamma-p|\le1\)，取 z 为 \(qg\) 的最近整数，其中 \(g=eE_1(1)\)。由 \(q f-p-z/e=(qg-z)/e+q\gamma-p\)，有
\[
 \|qg\|_{\mathbb Z}+\eta\ge e^{-C\log q\log\log q}
\]
对某个绝对常数 C 成立。取
\(N=\lceil(\log q\log\log q)^2 L\rceil\)，L 为足够大的常数。任一成功证书都给出整数 \(a,d\) 满足
\[
 |a+g+\gamma d|\le e^{-c\sqrt N},\qquad
 |d|\le e^{C_1\sqrt{K(N)}} .
\]
这是[末端下标估计](gamma_quantum_pathlength_zh.md)的两个不等式，改变参数时只需更换常数。于是
\[
 \|qg\|_{\mathbb Z}\le q e^{-c\sqrt N}+|d|\eta .
\]
第一项小于前述下界的一半。因此若第一项条件成立，则
\[
 |\gamma-p/q|\ge\exp(-O((\log q\log\log q)^A))
\]
（由末端下界可设 \(A>2\)）。这给出第二项，任取 \(B>A\) 即可。

## 从有理逼近下界得到证书

若第二项成立，\(\gamma\) 无理。取其首个分母 \(q\ge L_N M_N e^{3\sqrt N}\) 的连分数收敛分数，记上一分母为 r。则
\[
 (rq)^{-1}>|\gamma-p'/r|\ge e^{-(\log r)^B}
\]
对充分大 N 成立。因 \(\log r=O(N\log N)\)，得 \(\log q=O((N\log N)^B)\)。按末端下标证明取 t、s，保证
\[
 |\ell y|\le2e^{-3\sqrt N},\qquad
 \log(2+\|y\|)=O((N\log N)^B).
\]
可以增大 B 到至少 1。取 \(K=\lceil C_2 (N\log N)^{2B}\rceil\)，其中 \(C_2\) 充分大，末端逆矩阵的限制估计足以使实端系数模长不超过 1。逐阶取整即得第一项。
