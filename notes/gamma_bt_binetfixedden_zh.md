# 固定权重时公分母的增长率

令 \(w\) 是非零的有限支撑整数权重，\(R\) 为最大非零下标。\(Q_M\) 是 \(A_1,\ldots,A_M\) 的最小公分母，\(Q_{M,o}\) 是其奇部。则
\[
 \log Q_{M,o}\sim\log Q_M\sim RM\qquad(M\to\infty).
\]
当权重也随 \(M\) 变化时，若 \(R=o(M)\) 且 \(\log|w_R|=o(RM)\)，结论仍然成立。

## 首次越过素数的行

取奇素数 \(R^2<p\le RM\)，\(j=\lceil p/R\rceil\)。则 \((R-1)j<p\le Rj<2p\)。模 \(p\) 计算 \(pA_j\)，仅 \(R\) 这一项有贡献，值为 \(w_R\) 或 \(w_R/2\)，后者在 \(p=Rj\) 时出现。故只要 \(p\nmid w_R\)，就有 \(p\mid Q_{M,o}\)。记 \(\vartheta(x)=\sum_{p\le x}\log p\)，得到
\[
 \vartheta(RM)-\vartheta(R^2)-\log|w_R|-\log2
 \le\log Q_{M,o}\le\log Q_M
 \le\log(2\operatorname{lcm}(1,\ldots,RM)).
\]
两端由素数定理给出结论。

## 第一行可以完全固定

取 \(w=e_1\)，有 \(A_1=1/2\)，质量一、零对数和，绝对积分为 \(\gamma-1/2<1/8\)。最后的不等式也可直接由核 \(t^2/(1+t^2)\le t^2\) 的积分 \(1/12\) 得到。因此这个例子满足[整数多项式下界](gamma_bt_binetcentralpoly_zh.md)的全部假设，公分母增长却完全来自后续各行。这个例子的实误差固定，不能检验要求误差趋零的加强命题。
