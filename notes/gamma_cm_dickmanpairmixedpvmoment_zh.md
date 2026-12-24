# 固定参数后的两种矩

令 \(D=N!, L=\operatorname{lcm}(1,\ldots,N)\)，
\[
 \Lambda_h(f)=\operatorname{PV}\int_0^\infty e^{-x}(\log x+\gamma)^h f(x)\,dx,\qquad h=0,1.
\]
对 \(W\in\mathbb Z[x]\) 置
\[
 R_W=\frac{x^N W(x)}{D(1-x^2)},\qquad
 l_b=(-b)^N W(-b)/2,\quad b=\pm1.
\]
则
\[
 \Lambda_h(R_W)-\sum_b\frac{l_b}D(\Phi_h(b)-T_{b,h})\in (2L)^{-1}\mathbb Z,
\]
负实轴仍取平均值。事实上 \(W/(1-x^2)\) 的部分分式中 \(1/(1+bx)\) 系数为 \(W(-b)/2\)，多项式部分的系数均为半整数。用有限几何级数展开即得两项余式。对多项式部分使用
\[
 \Lambda_h(x^{N+j}/D)=(N+j)!H_{N+j}^h/D.
\]
在 \(h=1\) 时分开 \(H_N\) 和其后的项，后者的分母都能被阶乘商吸收。

固定 \(\lambda\ge0,s=(2+\lambda)/4\)。若对某个 \(\epsilon>0\) 和无穷多个 N，能取整数 \(1\le k\le D^\lambda\) 和 W 使
\[
 \max_b|kc_b/(be^b)-l_b/D|\le D^{-s-\epsilon},\qquad
 \max_{h=0,1}|\Lambda_h(R_W)|\le D^{-s-\epsilon},
\]
则 \(\gamma\) 无理。因为将 k 和两个 l 都乘 \(2L\) 后，[五列判据](gamma_cm_dickmanpairmixedpv_zh.md)中的四个误差都只有 \(O(LD^{-s-\epsilon})\)。第二种矩减去第一种矩的 \(\gamma\) 倍，等价地只需带 \(\log x\) 的普通积分，其在 1 处没有奇点。

## 任意次数的绝对值代价

若满足上述端点条件，则
\[
 \frac1D\int_0^\infty x^N e^{-x}|W(x)|
       \frac{|\log x|}{|1-x^2|}\,dx\ \ge\ k D^{1-o(1)}.
\]
这里不限制 W 次数。记 \(m=\deg W\)。若 \(m\le (2+\lambda)N\)，在 \([N,2N]\) 内选 \(m+1\) 个长度 \(d=N/(2m+2)\) 的小区间，彼此间距至少 d。各取一点使函数绝对值不超过该小区间平均值。在 1 处用这些点插值，得
\[
 |W(1)|\le d^{-1}\int_N^{2N}|W(x)|dx\cdot(2N/d)^m 2^m/m!.
\]
最后的乘数至多 \(e^{O_\lambda(N)}\)，而 \(|W(1)|\gg kD\)。该区间上的积分权重至少 \(e^{-O(N)}\)，即得结论。

若 \(m>(2+\lambda)N\)，由最高系数为非零整数，在 \(N+t,\ldots,N+t+m\) 做 m 次差分，并对 \(0\le t\le1\) 积分，有
\[
 \int_N^{N+m+1}|W(x)|dx\ge m!/2^m.
\]
区间上的权重至少 \(e^{-N-m-1}/(N+m+1)^2\)，故下界为 \(D^{2+\lambda-o(1)}\) 或更大。

由于 \(\log x/(1-x^2)\) 始终为负，W 若在正半轴不变号，就无法满足小矩要求。即使变号，正负两部分也必须在至少 \(kD^{1-o(1)}\) 的总规模上抵消到 \(D^{-s-\epsilon}\)。单靠增加次数再对被积函数取绝对值无法实现。

## 整数降次

写 \(W=(1-x^2)Q+R,\ \deg R\le1,\ Q=\sum_j q_j x^j\)。令
\[
 F(z)=\sum_j q_j\prod_{i=1}^j(N+i+z),\qquad A=F(0),\ B=F'(0).
\]
则唯一的次数至多三且保持两端点和两个矩的代表为
\[
 W_* =R+(1-x^2)(A+B(x-N-1)).
\]
事实上多项式部分对两个矩的贡献分别为 \(A,H_N A+B\)，而替换后的两项恰好给出同样的值。两个端点固定 R，两个矩依次固定 A,B。由 F 的整性，降次完全保留整数系数。[复算](verify_gamma_dickmanpairmixedpvcubic.py) 用 600 个多项式精确核对。

反向从五列判据的四误差出发，设 \(l_\pm,m_0,m_1\) 为相应整数。先取 \(R(-b)=2(-b)^N l_b\)，则 R 是整数多项式，部分分式给出精确的
\(\Lambda_h(R_R)=\sum_b l_b(\Phi_h(b)-T_{b,h})/D\)。
取 \(A=-m_0,\ B=-m_1+H_Nm_0\)，对应的两个矩恰好是原来的第零、一阶误差减去两端逼近误差与 \(\Phi_h(b)\) 的内积。最后同时乘 L 清分母。因而允许 k 高度损失 \(D^{o(1)}\) 时，三次多项式法与原来的判据等价。若要严格保持 \(k\le D^\lambda\) 的形式，可以将 \(\lambda\) 增大任意小的固定量，预留一部分误差指数即可。
