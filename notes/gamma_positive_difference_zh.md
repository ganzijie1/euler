# 前向差分的二进分母障碍

用[正矩](gamma_positive_laguerre_zh.md)定义
\[
 a_n=\Delta^n p_0,\qquad b_n=\Delta^n Q_0,\qquad
 \Delta f_k=f_{k+1}-f_k .
\]
则每个 \(n\ge1\) 都满足
\[
 \lceil n/2\rceil!\mid b_n,\qquad
 v_2(a_n)=-\lfloor\log_2(n+1)\rfloor-v_2(n+1).
\]
因此 \(a_n/b_n\) 的既约分母至少为 \(2^{n/2-O(\log n)}\)。

## 两侧的整除性

在 \(Q_k=\sum_i i!\binom ki^2\) 中，次数 \(2i<n\) 的项被消去。其余项的整数差分都含有指定阶乘。差分 \(\Delta^n\binom ki^2|_{k=0}\) 由容斥计数两个大小为 \(i\) 的子集覆盖全体 \(n\) 个元素的方式，故 \(b_n>0\)。

在 \(p_k\) 中分别处理调和数与修正项。令 \(h=\lfloor\log_2(n+1)\rfloor\)。因 \(i!H_i\) 为整数，而 \(v_2(2H_{k-i})\ge1-h\)，调和数部分差分的赋值至少是 \(1-h\)。修正项为
\[
 \Delta^n\frac1{(k+1)^2}\bigg|_{k=0}
 =(-1)^n\int_0^1(1-t)^n(-\log t)\,dt
 =(-1)^n\frac{H_{n+1}}{n+1}.
\]
最后一步展开 \(-\log(1-u)\) 并逐项积分。因 \(1,\ldots,n+1\) 只有 \(2^h\) 一个数含 \(2^h\) 因子，该项赋值恰为 \(-h-v_2(n+1)\)，严格更低。结论由此得到。

## 实误差

两正半轴积分的权都乘上 \((x-1)^n\)。在 \([0,1]\) 的绝对贡献和紧支撑贡献均为 \(O(1)\)。在 \(x>1\) 令 \(t=x-1\)，提出 \(n!\) 后相当于对 Gamma 形状参数 \(n+1\)、速率 1 的变量取平均。固定 \(0<\epsilon<1\)，区间 \([(1-\epsilon)n,(1+\epsilon)n]\) 外的概率为指数小，由矩母函数 \((1-s)^{-n-1}\) 得到。乘上 \(I_0(2\sqrt{t+1})\) 仍指数小，由 Cauchy 不等式及 \(4\sqrt{t+1}\le(t+1)/\sqrt n+4\sqrt n\) 得到。\(K_0\) 在这里的自变量至少为 2，故无需额外估计。中段用贝塞尔函数渐近式，再令 \(\epsilon\downarrow0\)，得
\[
 b_n=n!\exp((2+o(1))\sqrt n),\qquad
 a_n-\gamma b_n=n!\exp((-2+o(1))\sqrt n).
\]
因而即使充分约分，整数线性形式仍趋向正无穷。

## 奇素数补充

当 \(p\) 是奇素数且 \(0\le r\le p-2\)，有
\[
 p a_{p+r}\equiv 2b_r+\frac{(-1)^{p+r}}{r+1}\pmod p .
\]
修正项由上式直接求得。其余项乘 \(p\) 后只剩 \(k=p+t,\ i\le t\) 的 \(2H_{k-i}\) 项，由 Lucas 同余两次约去高位即得。见[精确核验](verify_gamma_positive_difference.py)，包括 250 阶差分与 1562 组奇素数比较。
