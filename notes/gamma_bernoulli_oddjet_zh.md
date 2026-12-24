# 奇数节点的端点插值

令 \(C_m(a,z)=\sum C_i z^{a+2i}\)，其中系数见[奇数节点](gamma_bernoulli_odd_zh.md)。取大于 \(m\) 的最小奇数 \(a\)，并设 \(k\ge1,\ k=o(m)\)。存在整数 \(w_0,\ldots,w_{k-1}\)，总质量 \(D=\sum w_j>0\)，且
\[
 \sum |w_j|=e^{o(m)},\qquad
 \sum_j w_j C_m(a+2j,z)\equiv 4^mD\frac{z+z^{-1}}2
 \pmod{(1-z)^k}.
\]
同一组合的误差严格为正，且指数仍为 \(3\log3-\log4\)。

## 对平移权重的微分作用

写 \(X=(1-z)^2/z\)。由核递推，将 \(m\) 阶权重生成函数 \(W(z)=\sum w_a z^a\) 改写为 \(m-1\) 阶权重（每阶质量先除以 \(4^m\)），得到算子
\[
 L_m W=\frac{m(1+3z^2)W+(z^2-1)zW'}{4m}.
\]
直接求导验证，若
\[
 \rho_j=\left(\frac4{4+X}\right)^j\left(1+\frac X{2(j+1)}\right),
\]
则 \(L_j\rho_j=\rho_{j-1}\)。因算子保持在 1 处的消失阶，只需用右移的奇数节点匹配 \(\rho_m\) 到 \(k-1\) 阶。最终 \(\rho_0=(z+z^{-1})/2\)。

## 正性和高度

在 \(y=1-z^2\) 下展开
\[
 z^{-a}\rho_m=z^{m-a}\left(\frac2{1+z}\right)^{2m}
 \left(1+\frac{(1-z)^2}{2(m+1)z}\right)=\sum_{j\ge0}b_j y^j.
\]
每个 \(b_j\ge0\)，因为 \(2/(1+z)=2(1-\sqrt{1-y})/y\)。由二项式和 Catalan 系数，\(D=2(m+1)4^k\) 清掉 \(j<k\) 的分母。取 \(W=D z^a\sum_{j<k} b_j(1-z^2)^j\)。在 \(y=k/m\) 处估计得 \(\sum_{j<k}2^j b_j\le\exp(O(k\log(em/k)))\)。

为验证正性，令 \(R(a,t)=\prod_{i=0}^m(t+(a+2i)^2)^{-1}\)。其平移差不显然逐阶同号，故不能只凭 \(b_j\ge0\) 推断。可改用
\[
 R(a,t)=4^{-m-1}\frac{1}{(m!)^2}
 \int_0^1\int_0^1 (uv)^{a/2-1}(1-u)^m(1-v)^m
 (u/v)^{i\sqrt t/2}\,du\,dv .
\]
因此组合后双积分的附加权为 \(D\sum_{j<k}b_j(1-uv)^j\)，在 \(D\) 和 \(De^{o(m)}\) 之间。先对 \(t\) 积分并除去 \((m!)^2\)，取实部后得到
\[
 J_m(y)=\int_0^\infty\prod_{i=1}^m(1+t/i^2)\,w(t)\cos(y\sqrt t)\,dt,\quad y=\tfrac12\log(u/v).
\]
由乘积至多为 \(\sinh(\pi\sqrt t)/(\pi\sqrt t)\)，这些函数一致有界且在零点等度连续，\(J_m(0)\) 有固定正下界。\(u,v\) 的未加权分布均为 \(\mathrm{Beta}(a/2,m+1)\)，在 \(1/3\) 的任意固定邻域外质量为 \(e^{-\Omega(m)}\)，由密度对数的严格最大点即得。故双积分正且保留原误差指数。
