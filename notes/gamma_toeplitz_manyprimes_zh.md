# 同时在多个素数处消去局部项

令 \(P>1\) 为平方自由正整数，素因子全不小于 5。令 \(c=\varphi(P)/P\)，\(n=\prod_{p\mid P}p^{j_p}\)，\(j_p\ge2\)。对 \(P\mid m\) 定义
\[
 U(m)=\sum_{\substack{1\le a<m\\(a,P)=1}}\frac1a,\qquad
 R(n)=\frac{U(n)-\sum_{p\mid P}(j_p+1/(p-1))(U(n)-U(n/p))}{c}.
\]
这个变式只用不超过 \(n\) 的下标。

## 实端和局部端

由容斥，
\[
 U(m)=\sum_{d\mid P}\frac{\mu(d)}{d}H_{m/d-1}
 =c\left(\gamma+\log m+\sum_{p\mid P}\frac{\log p}{p-1}\right)
 -\frac{\prod_{p\mid P}(1-p)}{12m^2}+O_P(m^{-4}).
\]
所以固定 \(P\) 时
\[
 R(n)-\gamma=
 -\frac{\prod_{p\mid P}(1-p)}{12cn^2}
 \left(1+\sum_{p\mid P}(j_p+1/(p-1))(p^2-1)\right)
 +O_P((\log n)n^{-4}).
\]
各对数的系数精确为零。

对 \(p\mid P\) 令 \(l=v_p(m)\)，有 \(v_p(U(m))\ge2l\)。将 \(a\) 与 \(m-a\) 配对，平方倒数和在模 \(p^l\) 下为零，因为乘 2 置换模 \(m\) 的单位群。因此
\[
 v_p(R(n))\ge 2j_p-1-v_p(\varphi(P))-\max_{r\mid P,\ r\ {\rm prime}}v_p(r-1).
\]
固定 \(P\) 时令各 \(j_p\to\infty\) 即同时收敛到零。

## 代价

所有大于 \(n/2\) 且小于 \(n\) 的素数只出现在 \(U(n)\) 中。其系数为
\(c^{-1}(1-\sum_{p\mid P}(j_p+1/(p-1)))\)，非零。即使让 \(P\) 变化，分子分母均能取为 \(n^{O(1)}\)，因为 \(P\le\sqrt n\) 且 \(\sum j_p\le\log_2 n\)。故
\[
 \log\operatorname{den} R(n)\ge (1/2+o(1))n .
\]
各素数处由配对保证的正赋值总对数至多 \(2\log n\)。这给出了所能保证的局部增益与实际分母之间的差距，不排除其他机制给出更大赋值。

## 实际分母主项

即使 \(P\) 变化，仍然有
\[
 \log\operatorname{den} R(n)=n+o(n).
\]
固定整数 \(J\)，对 \(\ell>n/(J+1)\) 的素数令 \(t=\lfloor n/\ell\rfloor\le J\)，只看 \(\ell<n\)。置
\(H_P(t)=\sum_{a\le t,(a,P)=1}1/a\)。充分大时 \(\ell\) 不整除任何参数分母，且
\[
 \ell c R(n)\equiv H_P(t)-\sum_{r\mid P,\ r\ {\rm prime}}
 (j_r+1/(r-1))\big[H_P(t)-H_P(\lfloor t/r\rfloor)\big]\pmod\ell.
\]
若某个 \(r>J\)，则该项的方括号等于 \(H_P(t)\)，故右侧严格负。否则 \(P\) 取有限多值，某个 \(j_r\) 趋于无穷（可取最大者）。方括号总为正，因为 \((t/r,t]\) 中存在与 \(P\) 互素的二次幂。故右侧最终严格负。对每个 \(t\) 该有理数分子的对数为 \(O_J(\log n)\)，只可能损失对数和 \(O_J(\log n)\) 的素数。让 \(J\to\infty\) 得下界；上界用 \(\operatorname{lcm}(1,\ldots,n)\) 及参数分母至多多项式增长。

## 实数误差的统一符号

对全部允许的 \(P,n\)，\(R(n)-\gamma\) 与所列主项同号。令 \(E(m)\) 为 \(U(m)\) 扣除精确的常数和对数部分后的误差，\(D=-\prod_{p\mid P}(1-p)/12\)。由 Binet 余差逐项估计，
\[
 \left|\frac{E(m)}{D/m^2}-1\right|
 \le\frac1{10m^2}\prod_{p\mid P}\frac{p^3+1}{p-1}.
\]
取 \(m=n\) 或任意 \(n/p\)。令 \(r\) 为最大素因子，则 \(m\ge P^2/r\)。右端至多
\[
 \frac{1}{10}\frac{1+r^{-3}}{1-r^{-1}}
 \prod_{\substack{p\mid P\\p<r}}\frac{1+p^{-3}}{p^2(1-p^{-1})}
 \le0.126.
\]
故每个 \(E(n/p)-E(n)\) 与 \(D\) 同号。将 \(c(R(n)-\gamma)\) 写成 \(E(n)\) 与这些差值的正系数和，即得结论。

[数值核算](../check_gamma_manyprimes.py)对七组参数使用有理数计算 \(U,R\) 与赋值，并用实数球核验误差符号。
