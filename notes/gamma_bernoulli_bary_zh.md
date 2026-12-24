# 平方节点消去全部逆差分项

令 \(N=2m+1\)，取
\[
 c_n=\frac{2(-1)^{N-n}(n+m)!^2}{(n-m-1)!^2(N-n)!(N+n)!},
 \qquad m<n\le N .
\]
有
\[
 0<\gamma+\sum c_n\log n-H_m-\tfrac12 H_N
 =\int_0^\infty\frac{\prod_{i=1}^m(t+i^2)}{\prod_{n=m+1}^N(t+n^2)}
 w(t)\,dt
 =16^{-m}e^{O(\log m)}.
\]
仍有素数对数。这里 [Binet 密度](gamma_bernoulli_scalebinet_zh.md)为 \(w(t)=1/(e^{2\pi\sqrt t}-1)\)。

## 部分分式

有理核等于 \(\sum c_n/(t+n^2)\)，由留数直接得到。无穷远首项给出 \(\sum c_n=1\)，代 \(t=-i^2\) 给出 \(\sum c_n/(n^2-i^2)=0\)，因此[逆差分](gamma_bernoulli_inverse_zh.md)的全部 \(U_k\) 修正项在 \(1\le k\le m\) 时消失。把后一个等式乘以 \(2i\) 后累加得
\[
 2\sum c_n f_n=\sum c_n(H_{n+m}+H_{n-m-1}).
\]
核在零点的值为 \((m!)^4/(N!)^2\)。把分子归一化后它至多为 \(\sinh(\pi\sqrt t)/(\pi\sqrt t)\)，乘 \(w\) 可积。取 \(0<t<1\) 得到相反方向常数倍下界，故积分具有所述指数。

## 调和和式

令 \(a=2m+2\)。[Dixon 求和公式](https://dlmf.nist.gov/16.4)取终止参数 \(-m\) 后，写成有限恒等式
\[
 \sum_{j=0}^m\frac{(a)_j(b)_j(-m)_j}{j!(1+a-b)_j(1+a+m)_j}
 =\frac{(1+a)_m(1+a/2-b)_m}{(1+a/2)_m(1+a-b)_m}.
\]
有限式可先在收敛范围内化简 Gamma 比值后按有理函数延拓。取 \(b=a\)，左边第 \(j\) 项是 \(c_{m+1+j}/c_{m+1}\)。对 \(b\) 求导再除以原和，左边给出 \(\sum c_n(H_{n+m}-H_N+H_{n-m-1})\)，右边给出 \(2H_m\)。这证明了常数项。

[检验脚本](verify_gamma_bernoulli_bary.py)计算质量、常数项、误差和公分母。于 \(m=640\)，权重公分母的对数除以 \(m\) 约为 2.270，加入调和项后约为 3.971，超过误差指数 \(\log16\)。
