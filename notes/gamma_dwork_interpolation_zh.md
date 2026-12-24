# Dwork 系数在复数和 p 进两端的同一插值

取奇素数 \(p\ge5\)，记
\[
 \exp(t+t^p/p)=\sum_{k\ge0}B_k t^k,\qquad
 J_\pm(s)=\frac{\Gamma(1+s/p)}{\Gamma(1+s)}
               e^{s(\log p\pm i\pi)/p}.
\]
虚部中的符号对应两条射线。两函数都是整函数，因为分子 Gamma 的每个极点都被分母的极点抵消。并且
\[
 J_\pm'(0)=(1-1/p)\gamma+(\log p\pm i\pi)/p .
\]

## 共同取值

对非负整数 \(n\)，有
\[
 J_\pm(-n)=\sum_{k=0}^n B_k(-1)^k \frac{n!}{(n-k)!}
 =\begin{cases}(-1)^a (pa)!/(p^a a!),&n=pa,\\0,&p\nmid n.\end{cases}
\]
中间等式可由 \([t^n] e^t\exp(-t-t^p/p)\) 得到，左侧在 \(n=pa>0\) 时取两个 Gamma 极点留数之比。由 [Shapiro 的命题 2.6 与推论 3.4](https://arxiv.org/pdf/1006.0382#page=5)，同一批取值在 \(\mathbb Z_p\) 上的连续插值为
\[
 J_p(s)=\sum_{k\ge0} B_k\,s(s+1)\cdots(s+k-1)
 =\mathbf1_{p\mid s}\Gamma_p(-s),\qquad
 J_p'(0)=\sum_{k\ge1}B_k(k-1)!=-\Gamma_p'(0).
\]
这里 \(k=0\) 项为 1，\(\Gamma_p\) 为 Morita 函数。连续插值唯一，因为非正整数在 \(\mathbb Z_p\) 稠密。复数端的同一导数级数发散，因为 \(B_k\ge 1/k!\)。
## 复积分与转向

在射线 \(\arg t=\pm\pi/p\) 取连续对数，则对 \(\Re s>0\)
\[
 J_\pm(s)=\frac1{\Gamma(s)}
 \int_{0}^{\infty e^{\pm i\pi/p}}t^{s-1}e^{-t}\exp(t+t^p/p)\,dt .
\]
直接设 \(u=-t^p/p>0\) 即得。将指数因子换成 1 时积分为 \(\Gamma(s)\)，因为射线仍在右半平面。因此
\[
 J_\pm'(0)=\int_{0}^{\infty e^{\pm i\pi/p}}\frac{e^{t^p/p}-e^{-t}}t\,dt .
\]
两条路径的导数差为 \(2\pi i/p\)，整数点取值相同。这一比较给出了路径对导数的影响。

## 消去对数与连续性的代价

定义 \(G_N(s)=N^s\Gamma(1+s)/\Gamma(1+Ns)\)，\(N\) 取正整数。它的负整数取值为
\[
 G_N(-m)=(-1)^{(N-1)m}\frac{(Nm)!}{N^m m!}.
\]
且 \(G_N'(0)=(N-1)\gamma+\log N\)。于是
\[
 H(s)=G_{p^2}(s)/G_p(s)^2
 =\frac{\Gamma(1+ps)^2}{\Gamma(1+s)\Gamma(1+p^2s)},\qquad
 H'(0)=(p-1)^2\gamma.
\]
这是零点附近与所有非正整数附近的解析函数。样本 \(H(-m)=(p^2m)!m!/(pm)!^2\) 是正整数，因为可写成两个连续整数积之比，分母区间 \(m+1,\ldots,pm\) 平移至上方不自动给出整除，但分子中所有 \(p(m+1),\ldots,p(pm)\) 的乘积已提供所需因子。由 Legendre 公式
\[
 v_p(H(-m))=(p-1)m.
\]
取 \(m=p^j\)，有 \(-m\to0\) 而 \(H(-m)\to0\) 在 \(p\) 进意义下成立，与 \(H(0)=1\) 冲突。
## 固定有理基数的有限乘积

取 \(a>0\) 有理，\(u_j\) 正整数，\(c_j\) 整数。定义
\[
 R(s)=a^s\prod_j\Gamma(1+u_j s)^{c_j},\qquad
 \sum c_j=0,\qquad d=-\sum c_j u_j .
\]
则 \(R'(0)=d\gamma+\log a\)。对任意素数 \(\ell\)，如果 \(R(-m)\) 在 \(m=0\) 处可作 \(\ell\) 进连续插值，必有
\[
 v_\ell(a)=d/(\ell-1).
\]
事实上，Gamma 留数给出
\(R(-m)=(-1)^{dm}a^{-m}\prod_j((u_j m)!)^{-c_j}\)。
取 \(m=\ell^k\)，由 Legendre 公式，赋值为
\[
 \ell^k\big(d/(\ell-1)-v_\ell(a)\big)+\sum_j c_j s_\ell(u_j)/(\ell-1),
\]
其中 \(s_\ell\) 是数位和。连续性迫使这个值最终为零。于是若要在此类中完全去掉 \(\log a\)，必须 \(a=1\)，从而 \(d=0\)。若希望同一式在无穷多个素数处插值，亦有 \(d=0\)。

这个限制只用有理取值的局部连续性。它允许绕开的一种方式是使对象依赖于素数，并在比较时保留对数方向。


