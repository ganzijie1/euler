# 原点质量沿不同分圆层的局部极限

记[原点质量](gamma_prevost_trace_zh.md)为 \(I_d=H_{d-1}+1/(2d)-\log d\)。用跨层组合
\[
 T_p(d)=\frac{p I_{pd}-I_d}{p-1}
 =\frac p{p-1}\sum_{\substack{1\le j<pd\\ p\nmid j}}\frac1j
 -\log d-\frac p{p-1}\log p.
\]
等式直接由把 \(H_{pd-1}\) 中的 \(p\) 倍数单独取出得到。所有层实端都满足 \(T_p(d)=\gamma+O(d^{-2})\)，常数可取与 \(p\) 无关，因 \(|a_k|\le(2\pi k)^{-2}\) 对 \(k\ne0\) 成立。

在 \(p\) 进端将对数解释为 \(\log_p\)，取 \(\log_p p=0\)。则
\[
 v_p(T_p^{(p)}(d)+\log_p d)\ge 1+v_p(pd)
\]
在 \(pd\) 为奇数或 \(v_2(pd)\ge2\) 且 \(p=2\) 时由 \(j,pd-j\) 配对得到。对奇素数及偶数 \(pd\) 也成立，因为中点被 \(p\) 整除。故
\[
 \lim_{n\to\infty}T_p^{(p)}(p^nu)=-\log_p u\qquad(p\nmid u).
\]
其中 \(u=1\) 与 \(u=1+p^2\) 给出不同的局部值。实端极限完全相同。

## 有限多处同时指定

对任意固定有限素数集 \(S\)，在某处 \(p\in S\) 作上述组合 \(T_p\)，可在同一串整数 \(d_n\) 上分别指定各自的局部极限 \(b_p\in p\mathbb Z_p\)（\(b_2\in4\mathbb Z_2\)）。只需令
\[
 d_n\equiv p^n\exp_p(-b_p)\pmod {p^{2n}}\qquad(p\in S)
\]
并用中国剩余定理。这里跨层算子的参数随考察的素数而变。

## 固定一个跨层算子

若希望所有素数都使用同一个表达式，对每个 \(p\in S\) 令 \(E_p I(d)=I(pd)\)，取
\[
 T_S(d)=\prod_{p\in S}\frac{pE_p-1}{p-1}I(d).
\]
实端极限仍为 \(\gamma\)。在 \(p\) 处先应用与 \(p\) 对应的因子，其余因子分别将 \(-\log_p d\) 增加 \(-q\log_p q/(q-1)\)。故沿上式选取的 \(d_n\)，局部极限为
\[
 b_p-\sum_{q\in S\setminus\{p\}}\frac q{q-1}\log_p q .
\]
有限层的对数是固定分支上的代数数对数，这些等式与[二进原点余项](gamma_prevost_trace2_zh.md)相容。仅用实极限及逐处收敛不能唯一确定同一组局部极限。

