# 只用 e 的平方矩上界

定义线性泛函 \(\mathcal L\) 在下降阶乘基上的值为
\[
 \mathcal L((x)_{\underline k})=2k!d_k-e d_k^2,\qquad
 d_k=\sum_{j=0}^k(-1)^j k!/j!\in\mathbb Z.
\]
由[边界矩](gamma_hp_square_moments_zh.md)，对任何实多项式 \(P\) 有
\[
 \mathcal L(P)=\sum_{n=0}^\infty a_n P(n),\qquad a_n=U_n/n!.
\]
特别 \(a_0=-\gamma\)，[双侧估计](gamma_hp_bracket_zh.md)给出 \(n\ge3\) 时 \(a_n>0\)，且 \(a_n\sim\sqrt{\pi/e}\,n^{-1/4} e^{-2\sqrt n}\)。

对 \(d\ge2\) 定义
\[
 C_d=\min_{\deg P\le d,\ P(0)=1,\ P(1)=P(2)=0}\mathcal L(P^2).
\]
则 \(C_d\in\mathbb Q(e)\)，\(-C_d\) 从下方单调逼近 \(\gamma\)，并且存在 \(c>0\) 使
\[
 0<C_d+\gamma\le\exp(-c(\log d)^2)
\]
对充分大 \(d\) 成立。令 \(B(x)=(x-1)(x-2)/2\)，以 \(B,xB,\ldots,x^{d-2}B\) 为基，固定第一系数为 1。其余系数的二次型为严格正定，因为非零多项式不能在所有 \(n\ge3\) 处消失。解线性方程即得唯一极小点与所述值域。

## 显式逼近

令 \(b_0=1,\ b_n=a_n n^4\ (n\ge3),\ b_1=b_2=0\)，对序列用 \(\|u\|^2=\sum b_n|u_n|^2\)。在 \(|z|<1\) 内考虑向量值函数
\[
 H(z)_n=\cos\big((2/\pi)\operatorname{arctanh}(z)\sqrt n\big).
\]
由于 \(|\Im\operatorname{arctanh}z|<\pi/4\)，范数一致有界。第 \(2j\) 个 Taylor 系数是关于 \(n\) 的次数不超过 \(j\) 的多项式，奇次为零。各系数的范数由 Cauchy 估计一致有界。对 \(|t|\le R=(\log d)/(2\pi)\)，取 \(z=\tanh(\pi t/2)\)，则 \(1-|z|\gg d^{-1/2}\)。截断到 \(2d-4\) 阶便以次数至多 \(d-2\) 的多项式在上述范数下逼近 \(\cos(t\sqrt n)\)，误差 \(O(e^{-c_1\sqrt d})\)，且在 \(n=0\) 处精确等于 1。

取 \(K=\lfloor(R/(\pi+1))^2\rfloor\)，构造
\[
 W(y)=\prod_{j=1}^K\cos\frac{\pi y}{2\sqrt j}
 \left(\frac{\sin(y/\sqrt K)}{y/\sqrt K}\right)^K .
\]
这里正弦商因子只乘一次，其次数是 \(K\)。这是对称概率分布的特征函数，因为每个余弦对应一次对称两点选择，正弦商对应均匀分布。支撑半径至多 \(\sum_{j=1}^K\pi/(2\sqrt j)+\sqrt K\le R\)。故将上述逼近按该分布平均，得到实多项式 \(Q\)，满足 \(Q(0)=1,\deg Q\le d-2\) 且 \(\|Q(n)-W(\sqrt n)\|\ll e^{-c_1\sqrt d}\)。

当 \(1\le n\le K\) 时，乘积中有一个零因子。对 \(n>K\)，模至多 \(\rho^K\)，其中 \(\rho=\sup_{u\ge1}|\sin u/u|<1\)。令 \(P=BQ\)，由 \(B(n)^2\le n^4\) 得
\[
 C_d+\gamma\le \sum_{n\ge3}a_n P(n)^2
 \ll e^{-2c_1\sqrt d}+\rho^{2K},
\]
即得上界。
## 同一方法给出的上界

令 \(D_d=\min\mathcal L((x-1)P^2)\)，可行条件同前。则
\[
 -C_d<\gamma<D_d,\qquad
 D_d+C_d\le\exp(-c'(\log d)^2)
\]
对充分大 \(d\) 成立。上界的证明只需将 \(b_n\) 改为 \(n^5a_n\)（\(n\ge3\)）。\((x-1)P^2\) 在 0 处取值 \(-1\)，故第零项贡献为 \(+\gamma\)。两个极值的矩阵都是已知整数矩阵关于 \(e\) 的一次式。
## 反向估计

还有常数 \(C>0\) 使
\[
 \min(C_d+\gamma,D_d-\gamma)\ge e^{-C\log^2 d}.
\]
取 \(L=\log(2ed),\ J=\lceil A L^2\rceil,\ N=d+1\)，其中 \(A\) 是充分大的固定常数。令 \(L_j=\log(eN/j)\)，
\(x_j=(j/(B L_j))^2,\ n_j=\lceil x_j\rceil,\ J\le j\le N\)。
这里先选大常数 \(B\)，再取 \(A>10B^2\)。充分大 \(d\) 时 \(N\le2d\)，从下标 \(J\) 起相邻实节点间隔至少 10，且 \(n_J\ge3\)。

记 \(\ell_j\) 为用整数节点插值在 0 处的权重。先在所有 \(1\le i\le N\) 的实节点作比较。对 \(i\ne j\)，
\[
 |1-x_j/x_i|\ge |1-j^2/i^2|.
\]
在 \(j/3\le i\le j/2\) 时，左边除以右边至少为 \(1+c/L_j\)，因为 \(L_i\ge L_j+\log2\)。又
\[
 \prod_{1\le i\le N,\ i\ne j}|1-j^2/i^2|^{-1}
 =2(N!)^2/((N-j)!(N+j)!)\le2.
\]
所以全部实节点的权重至多 \(2\exp(-c_0j/L_j)\)，\(c_0>0\) 绝对。对 \(i<J\) 令 \(n_i=i+2\)。因 \(x_J\ge 10J\)，各节点严格递增。若 \(j\ge J\)，用整数前段替换实节点，权重被额外乘上的因子至多
\[
 \prod_{i<J}\frac{2(i+2)}{x_i}
 \le \prod_{i<J}\frac{6B^2L^2}{i}\le \exp(O_{A,B}(L^2)).
\]
这由 \(x_j\ge10J\) 及阶乘公式得出。后段取整时，后段因子的对数增量至多
\(O(\sum_{i\ge J}1/x_i+\sum_{i\ne j,\,i\ge J}1/|x_j-x_i|)=O_{A,B}(L)\)，前段因子只会缩小。若 \(j<J\)，前段自身的权重至多 \(\exp(O(J))\)，由连续整数节点的阶乘公式可知。后段的贡献对数至多 \(O(J\sum_{i\ge J}1/x_i)=O_{A,B}(L^2)\)。

因此在 \(j\ge J\) 时
\[
 |\ell_j|\le\exp(O_{A,B}(L^2)-c_0j/L_j).
\]
因 \(\sqrt{n_j}\le 1+j/(B L_j)\)，取 \(B>4/c_0\)，则 \(\sum_j|\ell_j|^2/a_{n_j}\le\exp(O(L^2))\)。对任意可行的 \(P\)，由 \(1=P(0)=\sum_j\ell_jP(n_j)\) 和 Cauchy–Schwarz 即得下界。

[区间算术核验](verify_gamma_hp_moment_min.py)只用 \(e\) 和整数得到端点，另用 \(\gamma\) 检验夹逼。七组次数为 2、3、4、8、16、32、64，最后一组给出 \(0.57177490<\gamma<0.64276787\)。此法的价值在于识别该类多项式能达到的收敛尺度。
