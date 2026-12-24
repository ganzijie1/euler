# 两根乘积在节点范围内的素因子总量

沿用[变号点对数](gamma_mixed_schanuel_zh.md)及其记号。令 \(n=2^k\)，设 \(z\) 是任意固定有理数，定义
\[
 D=g_n-2g_{2n}+g_{4n},\quad
 N_k(z)=(28+12k)g_n-(128+60k)g_{2n}+(64+48k)g_{4n}+36z,
 \qquad A_k(z)=-n^4N_k(z)/D.
\]
若 \(\gamma\) 有理可取 \(z=\gamma\)。以下为待复核推导。
\[
 \sum_{\substack{p\le4n\\v_p(A_k(z))\ne0}}\log p=O(n^{2/3}).
\]
这里每个素数只计一次。

## 按整数商分组

小于等于 \(n^{2/3}\) 的部分由切比雪夫估计得出。对其余 \(p\) 设 \(v=\lfloor4n/p\rfloor\)，则 \(1\le v\le4n^{1/3}\)，且充分大时 \(p^2>4n\)，\(p\) 也不整除 \(z\) 的分母。令
\[
 a=H_{\lfloor v/4\rfloor},\quad b=H_{\lfloor v/2\rfloor},\quad c=H_v,\quad
 U_v=a-2b+c,\qquad V_v=(64+48k)U_v+36(k(b-a)-a).
\]
有 \(pD\equiv U_v,\ pN_k(z)\equiv V_v\bmod p\)。故只需检查 \(U_v V_v\) 的分子。

如[先前分组证明](gamma_mixed_schanuel_zh.md)，\(U_v\ne0\)。为使 \(V_v\ne0\) 对整个范围一致成立，记 \(r=\lfloor v/4\rfloor\)。当 \(r\to\infty\)，有 \(b-a,c-b=\log2+O(1/r)\)，所以
\[
 V_v=36(k\log2-a)+O((1+k)/r).
\]
因 \(r\le n^{1/3}\) 且 \(a\le1+\log r\)，先取足够大的固定下界 \(r_0\) 即可使 \(r\ge r_0\) 时主项占优。剩余固定有限多组由 \(k\) 的系数 \(12(4(c-b)-(b-a))>0\) 即得。

设 \(L_v=\operatorname{lcm}(1,\ldots,v)\)。各组的非零整数 \((L_vU_v)(L_vV_v)\) 的绝对值对数为 \(O(v+\log k)\)。求和即为 \(O(n^{2/3})\)。此结论没有限制这些素因子的重数，也没有排除 \(p>4n\) 的贡献。

## 一个可分开的必要条件

若 \(\gamma\in\mathbb Q\)，则 \(\log\operatorname{den}A_k\ge(2-o(1))n\)。因此要么大于 \(4n\) 的素数对分母贡献的对数至少为 \(n/2\)，要么存在 \(p\le4n\) 满足 \(v_p(A_k)\le-c n^{1/3}\)，其中 \(c>0\) 固定。后一种情况要求
\(v_p(D)\ge c n^{1/3}-O(\log n)\)，因为 \(N_k(\gamma)\) 的分母整除固定整数乘 \(2L_{4n}\)。
