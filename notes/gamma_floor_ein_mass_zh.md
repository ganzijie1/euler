# 局部修正需要多大的分母

设 \(m=2^k,\ L_m=\operatorname{lcm}(1,\ldots,m)\)，记
\(D_j=H_j-k(H_j-H_{\lfloor j/2\rfloor})\)，令 \(H_0=0\)。有
\[
 \log L_m-O(m^{2/3})\le\log\operatorname{den}(D_m)\le\log L_m.
\]
对任何既约有理数 \(a/b\)，还有
\[
 \big|\log\operatorname{den}(D_m-a/b)-\log L_m\big|
 \le \log b+O(m^{2/3}).
\]

## 对大素数逐个计算

若 \(m^{2/3}<p\le m\) 是素数，令 \(j=\lfloor m/p\rfloor\)。调和和中分母为 \(p\) 的倍数的项合计为 \(D_j/p\)，其余项均在 \(p\) 处整。因此 \(p\) 从分母中消失当且仅当 \(p\mid L_jD_j\)。对 \(1\le j\le m^{1/3}\) 有
\[
 D_j\le 1+\tfrac13\log m-\tfrac k2<0
\]
只要 \(k\) 充分大。这里用到被减去的半段调和和至少为 \(1/2\)。故每个 \(j\) 所有消失素数的乘积至多为非零整数 \(|L_jD_j|\)，对数至多 \(O(j+\log k)\)。求和为 \(O(m^{2/3})\)。小素数连同其全部幂次最多贡献 \(\pi(m^{2/3})\log m=O(m^{2/3})\)。第二式用两次有理数加法的分母上界即得。

## 对无理性证明的限制

由素数定理，若 \(\gamma\) 为固定有理数，则 \(\log\operatorname{den}(\gamma-D_m)=(1+o(1))m\)。由此也能量化[局部修正估计](gamma_floor_ein_project_variable_zh.md)要跨过的差距。即使把例外下标全去掉，现有的对数分母上限仍远小于 \(2^k\)。
