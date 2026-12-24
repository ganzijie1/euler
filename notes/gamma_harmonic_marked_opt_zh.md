# 删去三的倍数后截断精度与分母的最优比

取[带符号余项](gamma_harmonic_marked_three_zh.md)中的 \(N=4^k,h=2d,Q_{N,h},E\)，令 \(q=\operatorname{den}Q_{N,h}\)，\(L=\log N,\ A=2\pi/3\)。设 \(W\) 为正实 Lambert 函数。则
\[
 \sup_{h\ge2,\ h\text{ 偶}}
 \frac{\log^+(1/|E|)}{\log(2q)}
 =\frac{W(AL)+o(1)}{L}.
\]
可取 \(h\) 为最接近 \(NW(AL)/L\) 的偶数。因而即使逐个 \(N\) 选择最优偶数阶，该比例仍然趋零。

## 既约分母

记 \(\nu=\log_2 N\)，固定 \(C>0\)。当 \(2\le h\le CN\) 时，对于充分大的 \(N\) 有
\[
 v_2(q)=h\nu+1+v_2(h).
\]
事实上对偶数 \(j\ge2\)，Bernoulli 分布关系与反射关系给出
\[
 C_j=-\frac{(3+3^j)B_j}{4j},\qquad v_2(C_j)=-1-v_2(j).
\]
用到了 \(3+3^j\equiv4\bmod8\) 和 von Staudt–Clausen 定理。对奇数 \(j\)，展开 \(3^j B_j(2/3)\) 后每一项均为 2 进整数，因为除末项外都含正次的 2，而奇数阶 Bernoulli 数在 \(j>1\) 时为零。单独计算 \(C_1=1/2\)。所以 \(v_2(C_j)\ge-1\) 对奇数成立。前面的偶数项至少比末项少两个 \(N\) 的分母因子，且 \(v_2(j)\le\nu+O_C(1)\)。调和项的赋值至少为 \(-\nu-1\)。末项因此唯一具有最低赋值。

若 \(h=o(N)\)，有
\[
 \log q=hL+N+o(N).
\]
上界用 \(N^h\)、\(\operatorname{lcm}(1,\dots,N)\) 及修正系数的公分母，后者由 Bernoulli 多项式展开至多为 \(2\operatorname{lcm}(1,\ldots,h)\prod_{\ell\le h+1,\ \ell\ {\rm prime}}\ell\)。下界除已知的 2 次幂外，固定 \(\epsilon>0\)，取 \(\epsilon N<\ell\le N\) 的素数。修正项对 \(\ell\) 整，且
\[
 \ell(3H_N-H_m)\equiv3H_{\lfloor N/\ell\rfloor}-H_{\lfloor m/\ell\rfloor}\not\equiv0\pmod\ell
\]
对充分大 \(N\) 成立，因为右端只取有限个正有理值。用素数定理再令 \(\epsilon\downarrow0\) 得下界。

## 选阶

带符号余项下界和 Stirling 公式表明 \(h\ge 10N\) 时最终有 \(|E|>1\)。若 \(h\asymp N\)，由 2 进下界可知所求比例为 \(O(1/L)\)。故只需研究 \(h=o(N)\)。令 \(y=N/h\)，则
\[
 \log(1/|E|)=h\log(eAy)+O(L),\qquad
 \log(2q)=hL+(1+o(1))N.
\]
对 \(c>0\)，函数 \(\log(eAy)/(L+cy)\) 最大值为 \(W(AL/c)/L\)，在 \(cy\log(Ay)=L\) 处达到。取 \(c=1+o(1)\) 时 \(W(AL/c)=W(AL)+o(1)\)。分子误差对比值贡献 \(O(L/N)\)。取文首偶数阶达到相同精度的下界。
