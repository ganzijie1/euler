# 增长窗口内的分母与误差

固定 \(\alpha,\beta>0\)，满足 \(4\alpha+\beta<2,\ \alpha<1/3\)。取 \(T\le d\le2T,\ L=\lfloor T^\alpha\rfloor\)。除 \(O_{\alpha,\beta}(T^{4\alpha+\beta-1})\) 个下标外，任意非零整数权重 \(\max_{j\le L}|b_j|\le \exp(T^{1+\beta}/4)\) 满足
\[
 \left|\sum_{j=0}^L b_j(u_{d+j}-U)\right|
 \ge \exp(-C_{\alpha,\beta} T^{1+\alpha+\beta}).
\]
当 \(4\alpha+\beta<1\) 时，对全部充分大的下标成立。

## 估计

令 \(n=2^d,\ r=L+2,\ h=\lceil T^\beta\rceil\)。对尺度 \(1,2,\ldots,2^{r-1}\) 中的各二次幂，采用[满秩小系数行](gamma_bt_cuberank_zh.md)。次数为 \(O(rh)\)，对数高度为 \(O_{\alpha,\beta}(r^3h)\)。因此行列式对数高度为 \(O_{\alpha,\beta}(r^4h)\)。去掉零根后的常数项被所有不同整数根的乘积整除，故至多 \(O_{\alpha,\beta}(r^4h/T)\) 个 \(d\) 会命中整数根。

若未命中，则由 Binet 余项，所有行有
\[
 \max_i |Q(n)f_i(n)-P_i(n)|
 \le \exp(O_{\alpha,\beta}(r^3h)-hT\log 2).
\]
因为 \(r^3=o(T)\)，换元后的整系数（先清分母 3）至多 \(O(T+L)\exp(T^{1+\beta}/4)\)，与误差相乘后求和趋零。用满秩性取一行使整数内积非零，且 \(|Q(n)|\le\exp(O_{\alpha,\beta}(rhT))\)，得到结论。

若权重总和非零，设 \(s\) 为最后一个非零权重的位置。由[最高尺度素数](gamma_bt_cubeheight_zh.md)，归一化输出的分母对数至少为 \((1-o(1))2^{d+s}\)，远大于允许的误差负对数。故上述适用范围内不能由这些输出直接得到分母乘误差趋零的证书。
