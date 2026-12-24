# 用有限 Gamma 乘积实现辅助级数

对 \(N\ge 2\)，令 \(M=\operatorname{lcm}(1,\ldots,N)\)，定义
\[
 P_N(T)=\prod_{j=1}^N\Gamma(1+jT/M)^{m_j},\qquad
 m_j=(-1)^{j-1}\binom Nj M/j .
\]
这是整数幂乘积。有限差分给出
\[
 \sum_j m_j(j/M)^k=\begin{cases}1& k=1,\\0&2\le k\le N.\end{cases}
\]
故 \(\log P_N(T)=-\gamma T+O(T^{N+1})\)。

用 Gamma 倍乘公式，令
\[
 D(s)=\frac{\Gamma(1+2s)\Gamma(1/2)}
 {\Gamma(1+s)\Gamma(1/2+s)}=2^{2s}.
\]
取 \(T=\log(1+t)\)，
\[
 P_N(T)D(\epsilon(\sinh T-T)/2)
\]
至 \(N\) 次恰为[无理性判据](gamma_auxiliary_pi_zh.md)中的 \(F_\epsilon\)，其中 \(c=\log 2\) 由 Hermite–Lindemann 定理知为超越数。参数 \(\sinh T-T\) 也可在 \(T\) 中截断为有理多项式。

## 分母最优性

任取有理斜率 \(a_j\) 和整数 \(m_j\) 满足同样的一至 \(N\) 次矩条件，设所有斜率的公分母为 \(L>0\)。对次数至多 \(N\)、常数项为零的多项式 \(f\) 有
\[
 \sum_jm_j f(La_j)=L f'(0).
\]
取 \(f(X)=\binom Xk\)，则左端为整数，右端为 \((-1)^{k-1}L/k\)。于是 \(M\mid L\)。这对负斜率和任意多因子仍成立。

特别是用 \(N=p\) 检验第 \(p\) 阶同余时，至少一个斜率的分母必须含有 \(p\)。即使放宽到 \(p\) 整有理幂，也不能全部采用 \(p\) 整斜率，因为一次矩和第 \(p\) 次矩在剩余域中必须相等。

## 精确实端误差

对实数 \(T\ge0\)，记 \(E_N=\log P_N+\gamma T\)。用
\(\psi(1+z)+\gamma=\sum_{r\ge1} z/[r(r+z)]\)
及二项式部分分式展开得到
\[
 E_N'(T)=\sum_{r\ge1}\frac1r
 \prod_{j=1}^N\frac{jT}{Mr+jT}.
\]
确实，对 \(h=T/M>0\)，有
\(\sum_{j=0}^N(-1)^j\binom Nj/(r+jh)=N!h^N/\prod_{j=0}^N(r+jh)\)。
由此 \(T>0\) 时
\[
 \frac{N! T^{N+1}}{(N+1)M^N}
 \exp\!\left(-\frac{N(N+1)T}{2M}\right)
 \le E_N(T)\le
 \frac{N! T^{N+1}}{(N+1)M^N}\zeta(N+1).
\]
下界只取 \(r=1\) 并用 \(1+u\le e^u\)。固定正 \(T\) 时 \(\log E_N(T)=-(1+o(1))N^2\)，由素数定理 \(\log M\sim N\)。

该构造使每个固定阶都来自真实 Gamma 乘积。对有理 \(T\) 而言，乘积使用有理点 Gamma 值，但其整数指数绝对值之和至少为 \(M(2^N-1)/N\)。取极限仍需要一致的算术控制。
