# 同时改变两个形状参数的中心一展开

采用[二进尺度](gamma_tensor_binary_scales_zh.md)，把 \(X_0,X_1\) 的形状参数分别换成 \(a,b\)，记所得乘积比为 \(R_{a,b}\)。取
\[
 b_l=\lfloor n^2/l\rfloor,\qquad
 c_l=k-\sum_{\substack{1\le i<n\\ i\lceil n/i\rceil=l}}\lceil n/i\rceil ,
 \qquad n\le l<2n .
\]
对任意函数写
\[
 Wf=f(n,n)+\sum_{l=n}^{2n-1}c_l(f(l+1,b_l)-f(l,b_l)).
\]
由[整数加权](gamma_tensor_weighted_zh.md)的同一倒数等式，\(W1=1,\ W\mathbb E\log R_{a,b}=-\gamma\)，且总变差 \(O(n\log n)\)。每个点均有 \(ab/n^2=1+O(1/n)\)，故可直接在 1 展开。

令 \(P_d(t)=-\sum_{j=1}^d(1-t)^j/j,\ A_d=-W\mathbb E P_d(R_{a,b})\)。定义
\[
 S_j=W\left[\binom{a+j-1}j\binom{b+j-1}j\right],\qquad
 T_j=W\mathbb E R_{a,b}^j
 =j! S_j\,\frac{\binom{n+j-1}j^{k-1}}{\binom{2n-1}j^k}.
\]
注意这里的 \(j!\) 只有一次，因为分子中 \(k+1\) 个 Gamma 变量和分母中 \(k\) 个 Gamma 变量相差一个。最终分数为
\[
 A_d=H_d+\sum_{j=1}^d\frac{(-1)^j}{j}\binom djT_j .
\]
若取 \(d\sim\alpha n/k\)，由[两端指数](gamma_tensor_weighted_centers_zh.md)的证明，所有支撑点的 \(\log R_{a,b}\) 均有相同的指数矩极限 \(3\alpha s^2/4\)。这由两个形状参数都在 \([n/2,2n]\) 且一次项抵消到 \(O(1/n)\) 得出。于是
\[
 \limsup d^{-1}\log|A_d-\gamma|
 \le J(\alpha)=\sup_{x>0}\left(\log(e^x-1)-x^2/(3\alpha)\right).
\]
负轴用 \(1-e^{-x}<e^x-1\) 即可。最大点由 \(2x(1-e^{-x})=3\alpha\) 唯一确定，故
\(J(\alpha)=\frac12\log(3\alpha/2)-\frac12+O(\sqrt\alpha)\)。取小 \(\alpha\) 可使该指数任意负。这里没有推出相匹配的分母上界。

## 未加扰动时的符号

下面推导实际极限和符号
\[
 \lim d^{-1}\log|A_d-\gamma|=J(\alpha),\qquad
 \operatorname{sgn}(A_d-\gamma)=(-1)^d
\]
其中符号结论对充分大的 \(k\) 成立。关键在于 \(l\) 靠近 \(2n\) 时二次项的影响。

令 \(F(t)=\log t-P_d(t)\)。由 \(tF'(t)=(1-t)^d\) 对 \(X_0\) 分部积分得到
\[
 A_d-\gamma=\mathbb E F(R_{n,n})+
 \sum_{l=n}^{2n-1}\frac{c_l}{l}\mathbb E(1-R_{l,b_l})^d .
\]
当 \(l>3n/2\)，若 \(i\lceil n/i\rceil=l\)，必有 \(i>n/2\)，故 \(c_l\ge k-2\)。所有这些高下标项中，\(R>1\) 的贡献有相同符号。对所有下标，\(R<1\) 部分的指数上界为
\(\sup_{x>0}(\log(1-e^{-x})-x^2/(3\alpha))<J(\alpha)\)，可由前文的有限区间覆盖估计得到。该上界也适用于 \(F\) 在 \(R<1\) 处的绝对值。

## 区分同一主指数的各项

令 \(\alpha_k=dk/n\)，取 \(x_k\) 为
\(2x_k(1-e^{-x_k})=3\alpha_k\) 的正根，\(s=(1-e^{-x_k})^{-1}\)。
置
\[
 B_d=(e^{x_k}-1)^d e^{-dsx_k},\qquad
 M_l=\mathbb E R_{l,b_l}^{ds}.
\]
下标 \(l=n\) 时 \(b_n=n\)。由 \(\log(e^x-1)\) 的凹性有
\[
 \mathbb E(R_{l,b_l}-1)_+^d\le B_d M_l.
\]
反向估计为 \(B_d M_l\exp(-O_\alpha(d/k^2+1))\)。事实上，按相对密度 \(R^{ds}/M_l\) 换测度后，各 Gamma 变量仍独立，分子形状增加 \(ds\)，分母形状减少 \(ds\)。由 \(\psi(a)=\log a+O(1/a),\ \psi'(a)=O(1/a)\)，在新测度下
\[
 \mathbb E_{\rm new}\log R=3kds/(2n)+O_\alpha(1/k)
 =x_k+O_\alpha(1/k),\qquad
 \operatorname{Var}_{\rm new}(\log R)=O_\alpha(1/d).
\]
故至少一半的质量在距 \(x_k\) 为 \(O_\alpha(1/k+1/\sqrt d)\) 的区间内。其上凹函数与切线之差为距离的平方量级，得到所述下界。

令 \(t=l/n\)。对 \(M_l/M_n\) 只有前两个 Gamma 因子需要比较，展开给出
\[
 \log(M_l/M_n)=\frac{d^2s^2}{2n}(t+1/t-2)
 +O_\alpha(d/n+d^3/n^2).
\]
误差为 \(o(d^2/n)\)。因 \(t+1/t\) 在 \([1,2]\) 上严格递增，\(l=2n-1\) 的正侧矩相对所有 \(l\le3n/2\) 的正侧矩至少有 \(\exp(c_\alpha d^2/n)\) 倍优势。此因子压过全部权重及 \(1/l\) 的多项式损失。基项在 \(R>1\) 时由 \(|F(R)|\le(R-1)^d/d\) 控制。最后 \(d^{-1}\log(B_d M_n)\to J(\alpha)\)，于是负侧的指数损失同样足以忽略，符号和极限得证。

[精确分数计算](verify_gamma_tensor_balanced.py)覆盖 \(8\le k\le14\)，另调用同一程序的 \(\mathrm{run}(15,182)\)。以高精度浮点值仅作误差诊断。在 \(k=9,10,11\) 的六组样本中，符号与渐近结论相反。在 \(12\le k\le15\) 的八组样本中一致。\(k=15,d=182\) 时误差负对数约为 238.64，既约分母对数约为 18289.42。此计算不构成渐近结论的验证。
