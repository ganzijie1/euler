# 同一求导公式在固定素数处的精度

取素数 \(p\)，\(h=p^2\)。对正整数 \(n\) 定义
\[
 H_p(n)=\log_p\prod_{1\le k\le n,\ p\nmid k}k ,
\]
这里 \(p\) 进对数消去单位群的挠子群。以下在 \(h\mathbb Z_p\) 上构造 \(H_p\) 的解析延拓，记 \(c_p=-H_p'(0)\)。

## 幂级数的系数

按长度 \(h\) 分块，对非负整数 \(y\) 有
\[
 H_p(hy)=yH_p(h)+\sum_{k\ge1}
 \frac{(-1)^{k+1}h^k}{k}
 \left(\sum_{\substack{1\le i<h\\p\nmid i}}i^{-k}\right)
 \sum_{l=0}^{y-1}l^k .
\]
最后的幂和多项式为
\(\sum_{i=0}^k {k\brace i}\,i!\binom{y}{i+1}\)，其中花括号是第二类 Stirling 数。因而第 \(k\) 项每个系数的赋值至少为
\(2k-\lfloor\log_p k\rfloor-\lfloor\log_p(k+1)\rfloor\)。级数在 \(y\in\mathbb Z_p\) 上一致收敛，并定义解析延拓。若 \(H_p(z)=\sum_{d\ge1} b_d z^d\)，对 \(d\ge2\) 可取
\[
 v_p(b_d)\ge -2-2\lfloor\log_p d\rfloor
\]
因为 \(k\ge d-1\)，且上述系数赋值下界随 \(k\) 单调不减。

在 \(z=p^r\) 上取差商可见
\[
 c_p=-\lim_{r\to\infty}p^{-r}\log_p\prod_{1\le i<p^r,\ p\nmid i}i\in\mathbb Z_p .
\]
最后的整性来自单位剩余类与逆元配对。奇素数时乘积模 \(p^r\) 为 \(-1\)，在 \(p=2,r\ge3\) 时为 1。

## 与实数方向同时取极限

沿用[整数求导公式](gamma_grid_derivative_zh.md)，\(q=L_{2m}\)。取正整数 \(u\)，令 \(x=u/q\)，\(s=v_p(x)\ge2\)。令
\[
 J_p(u)=\sum_{j=1}^m a_j\left[
 b\big(H_p(-jx)-H_p(jx)\big)
 -a\big(\log_p(1+jx)-\log_p(1-jx)\big)\right].
\]
此处 \(a,b\) 为整数。低阶矩精确性给出
\[
 v_p\left(J_p(u)/u-(bc_p-a)\right)
 \ge 2ms-v_p(q)-2-2\lfloor\log_p(2m+1)\rfloor .
\]
逐次展开，线性项为 \(u(bc_p-a)\)，二至 \(2m\) 次项全消。对 \(d\ge2m+1\) 的项用上面的系数界及 \(a_j\) 为整数，再除以 \(u\) 即得。

取 \(0<\alpha<1\)，\(u=p^{\lfloor\alpha\log_p q\rfloor}\)。由 \(v_p(q)=\lfloor\log_p(2m)\rfloor\)，对足够大的 \(m\) 有 \(s\ge2\)。结合[实数插值](gamma_grid_orbit_zh.md)，
\[
\begin{aligned}
 |\log Z(u)/u-(b\gamma-a)|&\le\exp(-(1-\alpha+o(1))(\log q)^2),\\
 |J_p(u)/u-(bc_p-a)|_p&\le\exp(-(\alpha+o(1))(\log q)^2).
\end{aligned}
\]
实数公式在这里不要求 \(u\) 与 \(q\) 互素。若 \(a,b\) 互素且 \(p\mid b\)，则局部主项是单位。相邻两阶在同分母时相减，局部一次项也会消去，故本地确能区分两种构造。

这两个逼近使用相同的有理节点与整数权重。实数端使用经典 Gamma 函数，局部端使用单位阶乘的对数。没有证明两个数是同一代数数在两个嵌入下的像，因而这里不能应用乘积公式。还应注意 \(p\mid u,q\) 使本原特征投影消失。

## 约分后仍能保留整组方向

上段的投影消失只针对模 \(q\)。取 \(e=v_p(q),\ N=q/p^e\)，固定 \(0<\alpha,\beta,\ \alpha+\beta<1\)。令
\[
 s=\lfloor\alpha\log_p q\rfloor,\qquad u=p^{e+s}v,\qquad
 1\le v\le N^\beta,\quad (v,Np)=1.
\]
于是 \(u/q=p^s v/N\)，同时有实数误差至多 \(\exp(-(1-\alpha-\beta+o(1))\log^2q)\) 和局部误差至多 \(\exp(-(\alpha+o(1))\log^2q)\)，均指上节除以 \(u\) 的两种误差。指标数为 \(q^{\beta+o(1)}\)。

对模 \(N\) 的本原奇特征 \(\chi\)，只有 \(j=p^i\) 的项保留，因为其他 \(j\le m\) 均有素因子整除 \(N\)。原来 \(Z(u)\) 的[形式投影](gamma_grid_conductor_zh.md)为
\[
 -2b\chi(p^s)\chi(v)\,D_\chi,\qquad
 D_\chi=\sum_{p^i\le m}a_{p^i}\chi(p)^i .
\]
有 \(|a_j|\le a_1/j\)，因为 \((m!)^2/((m-j)!(m+j)!)\) 随 \(j\) 递减。故
\[
 2a_1\ge |D_\chi|\ge a_1\left(1-\sum_{1\le i\le\lfloor\log_p m\rfloor}p^{-i}\right)\ge a_1/m .
\]
奇素数时下界可换成 \(a_1/2\)。因此除去每行的非零倍数就恢复了特征矩阵。

当 \(p\ne2\)，有 \(8\mid N\)，[近似正交证明](gamma_grid_orbit_zh.md)直接适用。若 \(p=2\)，则 \(N\) 为奇数且对充分大的 \(m\) 有 \(9\mid N\)。在模 \(3^a\) 的分量上，所有特征与从低一层提升的特征均各有一半是奇的，故本原部分也是如此。其余各个局部计算完全一样。于是约分层的特征矩阵仍为满列秩。

还可同时处理多个固定素数。取其乘积 \(P\)，从 \(q\) 中去掉所有这些素数幂得到 \(N\)。此时保留的下标是仅含 \(P\) 的素因子的正整数。上面的三角不等式对多个素数可能失效，但可直接对比 Euler 乘积。令 \(r_j=(m!)^2/((m-j)!(m+j)!)\)，则
\[
 \frac{D_\chi}q
 =\sum_{\substack{j\le m\\\ell\mid j\Rightarrow\ell\mid P}}
 \frac{(-1)^{j-1}\chi(j)r_j}{j}.
\]
这里 \(\ell\) 只指素数。由于固定素数集上的倒数和收敛，\(r_j\to1\) 对每个固定的 \(j\) 成立，故上式一致相差 \(o(1)\) 于
\[
 \prod_{\ell\mid P,\ \ell\ne2}(1-\chi(\ell)/\ell)^{-1}
 \begin{cases}
 1,&2\nmid P,\\
 (1-\chi(2))/(1-\chi(2)/2),&2\mid P .
 \end{cases}
\]
因此对全部为奇数的固定素数集有一致正下界。含 2 时，若 \(\chi(2)=1\)，这一极限表达式为零，不能据此断言所有行都能保留。

## 同时控制多处的列秩

可以直接控制列的 Gram 矩阵，允许个别特征行消失。令 \(P\) 为固定非空素数集的乘积，\(Q=\prod_{p\mid P}p^{v_p(q)}\)，\(N=q/Q\)。取 \(s_p=\lfloor\alpha_p\log_p q\rfloor\)，各 \(\alpha_p>0\)，\(A=\sum_{p\mid P}\alpha_p<1\)。固定 \(0<\beta<1-A\)，令
\[
 d=\prod_{p\mid P}p^{s_p},\quad u=Qdv,\qquad
 1\le v\le N^\beta,\quad (v,q)=1.
\]
归一化后，各局部误差的指数常数为 \(\alpha_p\)，实误差的指数常数为 \(1-A-\beta\)，其中均以 \(-\log^2 q\) 作单位。

记 \(\mathcal J\) 为不超过 \(m\) 且素因子全在 \(P\) 中的正整数。矩阵的第 \(v\) 列在去掉公共系数和每行的单位因子 \(\chi(d)\) 后，等于
\[
 \sum_{j\in\mathcal J}a_j\,(\chi(jv))_\chi.
\]
所有 \(jv\) 两两不同，因为从中取出所有属于 \(P\) 的素因子即还原 \(j\)。这些下标均与 \(N\) 互素且至多 \(mN^\beta\)。模 \(N\) 的本原特征奇偶对半，因为总能选一个不在 \(P\) 中的固定奇素数，其平方最终整除 \(N\)。若 \(2\mid N\)，也有 \(8\mid N\)。

由[特征矩阵估计](gamma_grid_orbit_zh.md)，若将每个特征列先除以本原奇特征数的平方根，将组合列再除以 \((\sum_{j\in\mathcal J}a_j^2)^{1/2}\)，则所得 Gram 矩阵满足
\[
 \|H-I\|_{\mathrm{op}}\le 4m N^{\beta-1}4^{\omega(N)}=q^{\beta-1+o(1)}.
\]
事实上从单列变成组合列的矩阵因支撑互异而是等距嵌入。故即使包含素数 2，仍有满列秩和一致的条件数控制。
