# Charlier 有理和在所有阶数上的分母主项

对[离散展开](gamma_charlier_zh.md)中的 \(A_n\)，无须限制 \(n\) 的素因子，都有
\[
 \log\operatorname{den} A_n=n\log n+O(n\log n/\log\log n).
\]
上界来自分母整除 \(n^n\operatorname{lcm}(1,\ldots,n)\)。

## 大素数幂

令 \(p^h\Vert n\)，若 \(p^h\log(p^h)>2\log n\) 且 \(p^h>2\)，则
\[
 v_p(A_n)=v_p((n-1)!)-nh .
\]
将双重和中 \(j=i=n\) 的项 \((-1)^n(n-1)!/n^n\) 提出。令 \(j=n-r,\ i=n-l,\ 0\le r\le l\le n,\ r<n\)，其余各项与该项的比为
\[
 (-1)^l\frac{n}{n-r}\binom{n-r}{n-l}\frac{n^l}{l!}.
\]
若 \(0<l<p^h\)，则 \(v_p(n-r)\le h\)，且 \(lh-v_p(l!)>0\)。若 \(l\ge p^h\)，则
\(lh-v_p(l!)\ge lh/2>\log_p n\)，仍为正赋值。调和项 \(H_n\) 赋值至少 \(-\log_p n\)，严格高于提出项。故成立。

未覆盖的素数幂均为 \(O(\log n/\log\log n)\)，其乘积的对数由最小公倍数估计为 \(O(\log n/\log\log n)\)。对已覆盖素数，损失至多
\(n\sum_{p\mid n}\log p/(p-1)=O(n\log\log n)\)，按 \(p\le\log n\) 与其余两段求和即可。从而得结论。
