# 调和数插值的贝塞尔级数与对数项

令
\[
 W_N(f)=\sum_{j=1}^N w_{Nj} f_j,\qquad
 w_{Nj}=\frac{2(-1)^{N-j}j^{2N}}{(N-j)!(N+j)!}.
\]
这是在 \(j^{-2}\) 插值所得的常数项。定义生成函数
\[
 K_f(z)=\sum_{N\ge1}W_N(f)z^N
 =2\sum_{j\ge1} f_j J_{2j}(2j\sqrt z).
\]
最后一步直接展开第一类贝塞尔函数。各阶系数都是有限和。当 \(f_j=O(\log(2j))\) 时，原点附近还有绝对收敛性，因为 \(|w_{Nj}|\le 2N^{2N}/(N!)^2\)。由插值常数函数，\(K_1=z/(1-z)\)。

## 哪个组合保留了欧拉常数

令 \(h_j=H_j-1/(2j),\ l_j=\log j\)，由[Binet 公式](gamma_cm_dickmanrecipbinet_zh.md)有
\[
 K_h-K_l=\frac{\gamma z}{1-z}-D(z),\qquad
 D(z)=\sum_{N\ge1}D_Nz^N,\qquad
 D_N=\int_0^\infty\frac{t^{N-1}}{\prod_{j=1}^N(t+j^2)}
 \frac{dt}{e^{2\pi\sqrt t}-1}.
\]
这是将有理函数 \(1/(j^2+t)\) 按上述权重求和得到的。\(D_N>0\)，且 \(-\log D_N/N\to\lambda=\log(1+b^2)\)，其中 \(b=\pi+\arctan b\)。事实上它与[连续节点积分](gamma_cm_dickmanrecipbinetrate_zh.md)中的密度之比为 \(1+e^{-2\pi\sqrt t}\)，在 1 与 2 之间。因此该组合亚纯延拓至 \(|z|<1+b^2\)，在 1 处的留数为 \(-\gamma\)。

## 只用调和数消去主项时的抵消

令 \(X_N=\sum_{j=1}^N j^2 E_j\)，其中 \(E_j\) 为独立均值 1 的指数变量。拉普拉斯变换分解为
\[
 \prod_{j=1}^N(1+j^2 u)^{-1}=\sum_{j=1}^N\frac{w_{Nj}}{1+j^2u}.
\]
对密度逐项取对数期望，得 \(2W_N(l)=\mathbb E\log X_N+\gamma\)。于是
\[
 W_N(h)=\tfrac32\gamma+\tfrac12\mathbb E\log X_N-D_N.
\]
写 \(T=\sum j^2\)，\(Y=X_N/T\)。有
\[
 \mathbb E(Y-1)^2=\frac{\sum j^4}{T^2}=\frac{9}{5N}+O(N^{-2}),\qquad
 \mathbb E(Y-1)^4=O(N^{-2}).
\]
第四矩界由中心化后展开得到，只有四次项和两对二次项留下。偏离 1 超过 \(1/2\) 的概率指数小，因为对充分小的固定 \(|v|\)，
\(\log\mathbb E\exp(vN(Y-1))=O(v^2N)\)，直接由指数变量的母函数可见。又 \(E_N/N\le Y\)，故 \(\mathbb E|\log Y|^2=O(1+\log^2 N)\)。在中间区域 Taylor 展开，两端用 Cauchy–Schwarz，得到
\[
 \mathbb E\log X_N=\log T-\frac9{10N}+O(N^{-3/2})
 =3\log N-\log3+\frac3{5N}+O(N^{-3/2}).
\]
从而
\[
 W_N(h)-\tfrac32 H_N=-\tfrac12\log3-\frac9{20N}+O(N^{-3/2}).
\]
所以用有理数列 \(\tfrac32 H_N\) 代替 \(W_N(l)\) 会改变 1 处的留数。原组合的系数含有随 \(N\) 增长的素数对数，不能从有理数列的结论直接判定原留数的有理性。
