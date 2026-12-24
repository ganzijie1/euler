# 三角形权重降低逆级数的局部分母

固定正整数 \(h\)，取 \(u=x/2,\ z=e^{-x},\ Y=z+z^{-1}-2\)，定义
\[
 W_h(Y)=\frac{\sinh^2(hu)}{\sinh^2u}
 =\sum_{j=1-h}^{h-1}(h-|j|)z^j,\qquad
 W_h(Y)/g=\sum_{k\ge0}(-1)^k a_{h,k}Y^k.
\]
对 \(p^v\Vert h\)（允许 \(v=0\)）有
\[
 v_p(a_{h,k})\ge -\frac{2k}{p^v(p-1)} .
\]
由此可以将任意有限组素数对分母对数的线性贡献压到任意小，同时保留非零的指数小误差。

## 局部估计

令 \(Y_h=4\sinh^2(hu)=YW_h(Y)\)。由双曲恒等式，
\[
 W_h(Y)/g(x)=h\,\frac{\sinh(hx)}{\sinh x}\frac1{g(hx)}.
\]
前面的比值由递推为 \(2\cosh x=2+Y\) 的整系数多项式。对 \(Y_h\) 的每个非零系数 \(c_i\)，都有
\[
 v_p(c_i)+\frac{2i}{p^v(p-1)}\ge\frac2{p-1}.
\]
事实上 \(Y_h\equiv Y_{h/p^v}^{p^v}\pmod p\)，所以奇素数时次数小于 \(p^v\) 的系数均被 \(p\) 整除。对 2 由 \(Y_{2a}=Y_a^2+4Y_a\) 归纳，次数小于 \(2^v\) 的系数都被 4 整除。现在将[逆级数的赋值](gamma_bernoulli_inverseval_zh.md)用于 \(1/g(hx)\)，逐个乘积即得。

## 截断符号

写 \(P_{h,m}(Y)=\sum_{k=0}^m(-1)^ka_{h,k}Y^k\)，
\[
 T_{h,m}(n)=h^2f_n+\sum_{k=1}^m(-1)^{k+1}a_{h,k}U_k(n).
\]
当 \(m\ge h,\ n>m+1\)，
\[
 E_{h,m}(n)=h^2\gamma+\sum_{j=1-h}^{h-1}(h-|j|)\log(n+j)-T_{h,m}(n)
 =\int_0^\infty e^{-nx}(gP_{h,m}-W_h)\,dx/x .
\]
由[逆积分](gamma_bernoulli_inverse_zh.md)中对 \((1+yt)^{-A}\) 再用 Beta 分布 \(\mathrm B(A,1-A)\) 的混合表示，可写
\[
 1/g=\int_0^{1/4}(1+sY)^{-1}\,d\mu(s).
\]
这里 \(\mu\) 为概率测度，每个开子区间有正质量。该混合表示由 Beta 矩展开后解析延拓得到。将 \(W_h\) 除以 \(1+sY\)，余数为 \(W_h(-1/s)\)。因此
\[
 P_{h,m}-W_h/g=(-1)^m Y^{m+1}
 \int_0^{1/4}\frac{s^{m+1}W_h(-1/s)}{1+sY}\,d\mu(s).
\]
\(W_h\) 首一、次数 \(h-1\)，由单位根表示可知所有根均在 \([-4,0]\)。故 \(E_{h,m}\) 符号为 \((-1)^{m+h-1}\)，且
\[
 |E_{h,m}(n)|<|a_{h,m+1}|U_{m+1}(n),\qquad
 |a_{h,m+1}|=4^{-m}e^{o(m)}.
\]
后式来自正测度的支集右端点。相邻绝对系数之比趋于 \(1/4\)，可由矩的对数凸性得出。如[五节点构造](gamma_bernoulli_inverse_zh.md)，在 \(n=2m\) 处的误差指数仍为 \(3\log3\)。
