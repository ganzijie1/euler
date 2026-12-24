# 用有理二次型检测短向量张成空间

取 \(H=\lceil N^{3/5}\rceil,\ I=[H/N,2H/N],\ M=\lceil\log_2 N\rceil^3\)，定义
\[
 Q=\sum_{h=H}^{2H}\binom Nh y^h(1-y)^{N-h},\qquad
 \|R\|_*^2=\int_I R^2dy/y+M\int_{[0,1]\setminus I}R^2dy/y .
\]
采用[同阶空间](gamma_jacobi_band_zh.md)的整数格 \(\Lambda\)，\(V=\operatorname{span}_{\mathbb R}\Lambda\)。令 \(W_N\) 为满足 \(\|R\|_*\le N\) 的格向量的实张成，定义
\[
 d_N=\operatorname{dist}_*(Q,W_N)/\|Q\|_* .
\]
结论如下。

* \(\operatorname{dist}_*(Q,V)\to0\)，且 \(\|Q\|_*^2\to\log2\)。
* 若 \(\gamma\) 有理，则 \(1-d_N^2=O(1/\log^2N)\)。

因此，若无穷多个 \(N\) 使 \(d_N\le0.99\)，就能证明 \(\gamma\) 无理。阈值可取任意严格小于 1 的正常数。

## 目标的实数逼近

在[叠加误差证明](gamma_jacobi_distance_zh.md)中取 \(B=2H\)。该证明的上界只使用 \(B^{3/2}/N\)，故有
\[
 \operatorname{dist}_*(Q,V)\ll \sqrt M\,H^{3/2}/N=o(1).
\]
还可直接估计 \(\|Q-\mathbf1_I\|_*\)。令 \(u=Ny/H\)，在 \([1/2,3]\) 中删去离 1 或 2 不到 \(H^{-1/4}\) 的区间，余下由二项分布方差得概率误差 \(O(H^{-1/2})\)。删去的区间对平方积分贡献 \(O(H^{-1/4})\)。在 \(u<1/2\) 用 \(Q\le4u/H\)，在 \(u>3\) 用 \(Q\le9/(Hu)\)，都由同一方差界得到。故
\[
 \|Q-\mathbf1_I\|_*\ll\sqrt M H^{-1/8}=o(1/\log N).
\]

## 有理假设下的正交性

由[积分上界](gamma_jacobi_distance_zh.md)，若 \(\gamma\) 有理，\(E\) 最终在 \(W_N\) 上为零。设 \(R\in W_N,\ \|R\|_*=1\)。在 \(I\) 上一致有
\[
 N\log^2H\,y\omega_N(y)=1+O(1/\log N).
\]
为得到此误差，在 \(v\) 密度 \((N+1)v^N\) 下，\(X=\log(N(1-v))\) 满足 \(\Pr(X<-s)\le2e^{-s}\) 及 \(\Pr(X>s)\le e^{-e^s}\) 对 \(s\ge0\) 成立。故 \(\mathbb E|X|=O(1)\)。在 \(|X|\le(\log H)/2\) 时用中值定理，余下事件用概率界。于是在 \(I\) 内归一化积分与 \(\int_I Rdy/y\) 之差为 \(O(1/\log N)\)。

在 \(I\) 外，对 \(y\ge H^2/(100N^2)\) 用 \(y\omega_N\ll1/(N\log^2N)\) 和 Cauchy，归一化积分为 \(O(\sqrt{\log N/M})=O(1/\log N)\)。极小 \(y\) 部分用高阶 Markov 界。合并即得
\[
 |\langle R,Q\rangle_*|\le|\int_I Rdy/y|+o(1/\log N)\ll1/\log N .
\]
取上确界后用勾股定理即得结论。

## 有限检验

[检验程序](check_gamma_jacobi_band.py)对格基逐个验算有理二次型，取满足长度限制的基向量，再用精确有理投影求相对距离。对 \(N=53,67,83,101,127\)，该组基全部满足条件，维数依次为 \(16,23,31,44,59\)，对应距离约为
\[
 9.04\cdot10^{-8},\quad 5.74\cdot10^{-10},\quad
 3.03\cdot10^{-13},\quad 2.26\cdot10^{-18},\quad 7.20\cdot10^{-25}.
\]
平方距离用精确分数计算。\(N=37\) 时本次约化基没有通过长度限制的向量，不能由此推断所有短向量均为零。尚未证明任意大的 \(N\) 上的投影下界。

