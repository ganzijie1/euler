# 半阶整函数与逐项最小公分母

沿用[两伸缩判据](gamma_quantum_twoshifts_zh.md)，设 \(a,b/2\) 为整数，\(F=F_{a,b}\)。令
\[
 f_n=(n!)^2[x^n]F,\quad A_n=2^n-1,\quad B_n=3^n-1,\quad
 d_n=\gcd(A_n,B_n),\qquad
 q_n=d_n/\gcd(d_n,f_n).
\]
则 \(a+b\gamma=0\) 等价于存在该判据中的实解析分解
\(F=\Delta_2G+\Delta_3H\)，其中 H 满足
\[
 |H(z)|\le C\exp(C\sqrt{|z|}),\qquad
 q_n(n!)^2[x^n]G,\ q_n(n!)^2[x^n]H\in\mathbb Z\quad(n\ge1).
\]
每个 \(q_n\) 都是该次可能的最小正公分母，因为 \(d_n\mid q f_n\) 是必要条件。

## 构造半阶核

在前文的周期和构造中，将 \(xe^{-x}\) 改为 \(K(x)=D h(x)\)，其中
\[
 h(x)=(1-\cos\sqrt x-x/2)/x^2 .
\]
这两个函数在零点解析，K 在两端分别为 \(O(x)\) 和 \(O(1/x)\)。对 \(0<\Re s<1\)，有
\[
 \int_0^\infty K(x)x^{s-1}\,dx
 =2s\,\Gamma(2s-4)\cos(\pi s).
\]
确实，先对 D 分部积分并令 \(t=\sqrt x\)。在 \(-4<\Re w<-2\) 上，对 \((1-\cos t-t^2/2)t^{w-1}\) 两次分部积分得积分为 \(-\Gamma(w)\cos(\pi w/2)\)，其中 \(w=2s-4\)。因此上述公式延至虚轴，在非零虚点均不为零，且模长按 \(|\Im s|^{-7/2}\) 量级变化。

沿用前文 w 的 Fourier 系数公式，将其中的 Gamma 因子换成上述 Mellin 值在 \(-i\nu_k\) 处的取值。指数衰减依然成立，因此
\[
 H_0(x)=\int_0^L w(u)K(xe^u)\,du
\]
满足所需的周期和条件与半阶增长上界。
## 同时达到所有最小分母

固定 \(\lambda>e\)，令
\[
 \psi(z)=\sum_{n\ge1} c_n\frac{z^n}{(n!)^2}
 \left(\frac{\sin(\lambda\sqrt z/n)}{\lambda\sqrt z/n}\right)^{2n+2},
 \qquad H=H_0+\Delta_2\psi .
\]
第 n 个未知量 \(c_n\) 对 \(h_n=(n!)^2[x^n]H\) 的贡献为 \(A_n c_n\)。要同时达到两个分母条件，只须
\[
 q_n h_n\in\mathbb Z,\qquad B_n(q_n h_n)\equiv q_n f_n\pmod{A_n}.
\]
因为 \(d_n\mid q_n f_n\)，解构成步长为 \(A_n/(q_nd_n)\) 的实数等差数列。逐次就近选择，得 \(|c_n|\le1/(2q_nd_n)\)。

在复平面用 \(|\sin w/w|\le e^{|\Im w|}\)，得 \(|\psi(z)|\le\exp((4\lambda+2)\sqrt{|z|})\)。在正实轴上用 \(|\sin w|\le1\) 和 \(n!\ge(n/e)^n\)，第 n 项绝对值至多
\[
 |c_n| (e/\lambda)^{2n} n^2/(\lambda^2 x).
\]
所以 \(\psi(x)=O(1/x)\)，与前文相同地，伸缩差保持周期和。然后用 \(G=\sum_{j\ge1}(F-\Delta_3H)(2^{-j}x)\) 完成构造。

这个分母条件完全来自逐个系数的同余。仅就这些同余而言，满足实端衰减的调整不会增加任何一步的最小分母。
