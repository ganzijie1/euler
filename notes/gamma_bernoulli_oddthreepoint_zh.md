# 三个奇节点上的单侧逼近

对任意固定 \(0<\lambda<1\)，充分大 \(N\) 时都能在 \((\lambda N,N]\) 中取三个奇数 \(x<y<z\)，以整数 \(A,B>0\) 满足
\[
 x^Ay^B=z^{A+B-1},\qquad A+B=O_\lambda(\log N).
\]
令 \(f_n=H_n-1/(2n)\)，则有理数
\[
 R=Af_x+Bf_y-(A+B-1)f_z
\]
满足
\[
 0<\gamma-R<\frac1{12}\left(\frac A{x^2}+\frac B{y^2}
 -\frac{A+B-1}{z^2}\right),\qquad
 \gamma-R\asymp_\lambda\frac{\log N}{N^2}.
\]

## 共享上端点

取[相邻收敛分数](gamma_bernoulli_oddshortband_zh.md)得到
\[
 r=3^a/5^b,\quad s=5^d/3^c,\quad ad-bc=1,
 \qquad 1<r,s<\min(2,1/\lambda).
\]
取 \(\lambda\max(r,s)<\sigma<1\)。用前篇的无理旋转论证选 \(z=3^i5^j\in(\sigma N,N]\)，并要求 \(i\ge a,j\ge d\)，只需先除去 \(3^a5^d\) 再选光滑数。令
\[
 x=z/r,\quad y=z/s,\quad A=di+cj,\quad B=bi+aj .
\]
若次序相反则同时交换两点及其权重。由 \(r^A s^B=z\) 得乘积等式。该构造的各前缀权重均为正。

写 \(E(t)=\gamma+\log t-f_t\)，整数处有
\[
 E(t)=\int_0^\infty e^{-tu}\left(\tfrac12\coth(u/2)-1/u\right)du .
\]
括号在 \(0\) 与 \(u/12\) 之间，由双曲余切的部分分式即可得到。因此 \(E(z)+A(E(x)-E(z))+B(E(y)-E(z))\) 满足上述严格界。由 \(E(t)=1/(12t^2)+O(t^{-4})\) 及固定的两个比值可知其量级。

两个节点不足以在 \(\lambda\ge1/2\) 时实现质量一、乘积一的整数列。若两节点 \(x<z\)，必要条件为 \(z=(z/x)^A\)，其中 \(A\) 为正整数。故 \(z/x\) 必为整数，与 \(1<z/x<2\) 矛盾。

## 分母

对 \(y<p<z\) 的每个素数，由 \(y>z/2\) 可知唯一含 \(p\) 分母的贡献是 \(-(A+B-1)/p\)，其分子绝对值小于 \(p\)。于是
\[
 \log\operatorname{den}(R)\ge z-y+o(N)\gg_\lambda N .
\]
这足以排除直接清分母。原[五节点复算](verify_gamma_bernoulli_five.py)允许两组节点差各自选最大端点，从而能在较小的窗口上运行。
