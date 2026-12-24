# 不扩大公分母的二进对数修正

取[二进斜率截断](gamma_ein_dworktwo_zh.md)的 \(R_m=R_m(1)\)，记
\[
 D_m=(2m-1)!!\,\operatorname{odd}(\operatorname{lcm}(1,\ldots,m)).
\]
这里 odd 表示取奇数部分。因为
\[
 R_m=H_m+\sum_{k=1}^m\frac{(-1)^k\binom mk}{k(2k-1)!!},
\]
其奇分母整除 \(D_m\)，而在二进处由收敛到 \(2\Gamma'_2(0)\in\mathbb Z_2\) 可知充分大 m 的分母为奇数。

定义有理数
\[
 B(N,k,b)=b^{-N}\sum_{j=k}^N \binom Nj (b-1)^j ,
\]
\[
 L_m=B(\lfloor2m/5\rfloor,\lfloor11m/50\rfloor,3)
 B(\lfloor6m/25\rfloor,\lfloor4m/25\rfloor,5)
 \sum_{j=1}^{\lfloor m/25\rfloor}
 \frac{2}{(2j-1)3^{2j-1}} .
\]
则对充分大 m，\(D_m L_m\) 是整数。事实上除了最小公倍数，额外分母只需要 \(3^{\lfloor 0.48m\rfloor}5^{\lfloor 0.24m\rfloor}\) 的因子，且
\(v_p((2m-1)!!)=m/(p-1)+O_p(\log m)\)
对奇素数 p 成立。

B 为二项分布的右尾概率。两个门槛比例分别趋于 \(11/20,2/3\)，小于成功概率 \(2/3,4/5\)。故 B 与 1 的差均指数小，可直接用指数矩不等式。末尾的和来自 \(2\operatorname{arctanh}(1/3)=\log 2\)。所以
\[
 L_m-\log2=O(e^{-c m}),\qquad
 v_2(L_m)\ge(11/50+8/25)m-O(1).
\]
因此 \(R_m+L_m\) 同时趋于实数 \(-\gamma\) 和二进数 \(2\Gamma'_2(0)\)，且保留 \(m/2-O(\log m)\) 的二进误差赋值。这里保持的是列出的公分母，约分后的最简分母还需分析。
