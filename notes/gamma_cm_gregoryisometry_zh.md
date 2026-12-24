# Gregory 截断与普通多项式的等距变换

取 \(c_N=0\)，以[积分公式](gamma_cm_gregorysmall_zh.md)的记号写
\[
 H=P/t^2,\quad U(t)=\sum_{j=0}^{N-1} q_j t^{N-1-j},
 \quad w(t)=1/(\log^2((1-t)/t)+\pi^2).
\]
则
\[
 \int_0^1 U(t)\,dt=0,\qquad
 H(x)=\int_0^1\frac{U(x)-U(t)}{x-t}\,dt,\qquad
 \int_0^1 H^2w=\int_0^1 U^2.
\]
特别地，H 的有理系数可用单个三角变换和 U 互换。这里 H 为整系数恰好等价于原 C 整，U 不必整。

## 证明

令 \(A(x)=\log(x/(x-1))\)，定义 \(\mathcal C_f(x)=\int_0^1 f(t)/(x-t)\,dt\)。在无穷远展开，\(x^{N-1}Q(1/x)=H(x)/A(x)\) 的多项式部分为 U。于是
\[
 UA-H=\mathcal C_U=O(x^{-2}).
\]
其中首个等号来自取 UA 的负次部分，第二个来自 \(U-H/A=O(x^{-1})\)。这同时给出零均值和差商式。由割线积分，
\[
 \mathcal C_{Hw}(x)=-\sum_{i\ge0}q_{N+i}x^{-1-i}
 = U(x)-H(x)/A(x)=\mathcal C_U(x)/A(x).
\]
因此 \(U\mathcal C_U=(H+\mathcal C_U)\mathcal C_{Hw}\)。比较 \(x^{-1}\) 系数即得等距性。

## 连续截断

对任意整数 \(m\ge0\)，以下等价。
* \(S_N=S_{N+1}=\cdots=S_{N+m}\)。
* \(q_N,\ldots,q_{N+m-1}\) 均为零。
* U 与所有次数至多 m 的多项式在普通积分下正交。
* H 与所有次数小于 m 的多项式在 w 加权积分下正交。

这是因为 \(A(x)\sim x^{-1}\)。若还消去对数，则
\[
 L\gamma+S_N=\int_1^\infty x^{-N}\frac{\mathcal C_U(x)}{A(x)}\,dx.
\]
所以若非零 U 在开区间恰有 \(m+1\) 次变号，右侧严格定号。事实上以 W 为所有变号点构成的首一多项式，用正交性得
\[
 \mathcal C_U(x)=\frac1{W(x)}\int_0^1\frac{U(t)W(t)}{x-t}\,dt,\qquad x>1.
\]
若 \(L=S_N=0\)，则 U 至少变号 \(m+2\) 次。
## 原函数定号判据

置 \(F(y)=\int_y^1 U(t)\,dt\)。由零均值得 \(F(0)=F(1)=0\)，分部积分给出
\[
 \mathcal C_U(x)=\int_0^1\frac{F(t)}{(x-t)^2}dt,\qquad x>1 .
\]
因此非零 F 在开区间不变号就足够。这个判据包含 H 非负的情形。事实上对任意多项式 g，由 \(\mathcal C_U=A\mathcal C_{Hw}\) 比较系数，
\[
 \int_0^1 g(t)U(t)\,dt
 =\int_0^1\int_0^1\frac{g(t)-g(s)}{t-s}H(t)w(t)\,ds\,dt .
\]
对单调递增的 g，若 H 非负，右侧非负。用递增连续函数逼近 \({\bf1}_{[y,1]}\)，再用其 Bernstein 多项式作递增逼近（按自变量单调），从左侧取极限即得 \(F(y)\ge0\)。

[原函数证书](verify_gamma_gregoryprimitivecone.py)中的 80 阶 H 在开区间变号 42 次，而 \(F(y)/(y(1-y))\) 在闭区间严格为正，故
\[
 0<32951332651950708\gamma-19020025386087318<9.84\cdot10^{-15}.
\]
实际值约 \(1.64027\cdot10^{-17}\)。该对系数曾在[短向量检验](gamma_cm_gregorysmall_zh.md)出现。这里的正性证明用有理多项式根隔离，上界用 H 的 Laurent 系数绝对值和与积分界。

[等距核验](verify_gamma_gregoryisometry.py)用有理数检查四个较长证书与 32 个单项式的变换、矩和等距性。

## 只检查一个有理数的大小

若 \(F\ge0\) 且对数消失，令 \(I=\int_0^1 F(t)dt=-q_N\)。最后等式由 \(\int tU=-q_N\) 得到。则有绝对常数给出
\[
 \frac{I}{N\log N}\ll L\gamma+S_N\ll\frac{N^2I}{\log N}.
\]
特别地，若能在无穷多个长度获得 \(S_N\) 整、\(F\ge0\) 和 \(0<-q_N=o(\log N/N^2)\)，即可证明无理性。

由分部积分，误差为 \(\int_0^1 F(t)K_N(t)\,dt\)，其中
\[
 K_N(t)=\int_1^\infty \frac{x^{-N}\,dx}{A(x)(x-t)^2}.
\]
下界限制在 \(1+1/N\le x\le1+2/N\) 即得。上界在 \(1\le x\le1+1/\sqrt N\) 用 \(A(x)\ge(\log N)/2\)，其余用 \(A(x)\ge1/x\) 并提出 \(x^{1-N}\) 的指数衰减，故 \(K_N(t)\ll1/((1-t)\log N)\)。由 Markov 不等式 \(\|F\|_\infty\ll N^2 I,\ \|F'\|_\infty\ll N^4 I\)。在 \(1-t\ge N^{-2}\) 上直接除以 \(1-t\)，在更靠近 1 的区间用 \(F(1)=0\) 与导数界，得到 \(\int F/(1-t)\ll N^2 I\)，如所需。

## 两端的必要条件

假设 \(F\ge0,\ I>0,\ H(0)=H(1)=0\)。则
\[
 \min\{-q_{N-1},\ \sum_{j<N}q_j\}\gg I/\log N.
\]
事实上这两个量是 \(F'(0),-F'(1)\)。写 \(\alpha=F'(0)\ge0\)。由差商公式和分部积分，
\[
 0=H(0)=\alpha-\int_0^1\frac{F(t)-\alpha t}{t^2}\,dt.
\]
取 \(h=N^{-8}\)。利用 \(\|F\|_\infty\ll N^2I\) 和 \(\|F''\|_\infty\ll N^6 I\)，右侧积分在 \([0,h]\) 上的绝对值为 \(O(N^{-2}I)\)，在 \([h,1]\) 上至少为 \(I-O(N^{-6}I)-8\alpha\log N\)。这给出第一端的下界，对 \(F(1-t)\) 重复得到第二端。若只需严格正性，令 \(\alpha=0\) 就会直接得到矛盾。

当 H 为整系数且 \(\|H\|_\infty=o(1/N)\) 时，两端条件自动成立，且由等距性与多项式的 \(L^2\) 端点估计，\(\|U\|_\infty\ll N\|H\|_\infty=o(1)\)。该估计也可由 Markov 不等式在极大值附近取长度 \(\gg N^{-2}\) 的区间得到。因此任一端点量为整数就排除了非零原函数定号。

