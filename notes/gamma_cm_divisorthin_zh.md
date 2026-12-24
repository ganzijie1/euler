# 缩短右端点的消失阶

沿用[正权构造](gamma_cm_divisorpositive_zh.md)，改取
\[
 h=\lceil L/\sqrt{\log L}\rceil,\qquad M=4L+4h,\qquad
 B=2^k\asymp L^2 \exp(K\sqrt{\log L})
\]
其中 \(K\) 为足够大的绝对常数。则[阶乘网格](gamma_cm_divisorround_zh.md)给出有理数 \(W_L\) 满足
\[
 W_L>\gamma,\quad
 -\log(W_L-\gamma)=2L\log L+O_K(L\sqrt{\log L}),\quad
 \log\operatorname{den}(W_L)\le14L\log L+O_K(L\sqrt{\log L}).
\]

将逆 Mellin 线移到 \(\sigma=2L+h+1/2\)。照前文，留数全部非负，令 \(b_T\) 为首项。令 \(v\) 为虚部，新线中
\[
 |w(\sigma+iv)|^2/w(2L)^2\le e^{O(L)} L^{2h+1}(1+|v|/L)^{4L+2h}.
\]
分母乘积给出 \(e^{O(L)}(1+|v|/L)^{-M-1}\) 的界，因 \(M!/\prod_{j=0}^M|j-h-1/2|\) 只需估计两个半整数阶乘之比。所有指数常数在 \(1\le h\le L\) 上一致。因此新积分与 \(b_T\) 的比至多为
\[
 e^{C L}\big(L^2/(Ty)\big)^{h+1/2}.
\]
取 \(K>C+2\) 保证余项小于首项四分之一。首项去掉 \(y^{-2L}\) 后的对数为 \(-2K L\sqrt{\log L}+O(L)\)，整个留数和与首项之比至多 \(e^{O(L)}\)。故原来的误差上下界都只需补入这个新因子。共同分母整除
\(2R^2(2B)^{2L+M}\operatorname{lcm}(1,\ldots,2L+M)\)，其对数主项为 \(2L\log L+12L\log L\)。
