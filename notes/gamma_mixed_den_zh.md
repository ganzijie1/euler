# 混合除法的分母代价

记 \(L=\operatorname{lcm}(s+1,\ldots,n)\)，\(D=\operatorname{den}(2H_n)\)。由[精确步长](gamma_mixed_lattice_zh.md)，固定非零整数 \(b\) 时，所有可达的有理部分为 \(C=2bH_n+k/L\)。要使 \(C\) 为整数的充要条件是
\[
 D/\gcd(D,L)\mid b .
\]
固定 \(b\) 时可达的最小既约分母是
\[
 \prod_{p:\ v_p(D)>v_p(L)+v_p(b)}p^{v_p(D)-v_p(b)} .
\]
各因子在相应素数处无法由 \(k/L\) 消掉。其余素数处可用中国剩余定理选择 \(k\) 同时消去分母。

设 \(s/n\to\theta\in[0,1]\)。有
\[
 \log(D/\gcd(D,L))=(c(\theta)+o(1))n,\qquad
 c(\theta)=\sum_{j\ge1}\max\left(0,\frac{\theta}j-\frac1{j+1}\right).
\]
固定 \(b\) 时最小既约分母具有相同的对数渐近式。事实上固定 \(\epsilon>0\)，仅看 \(p>\epsilon n\)。当 \(n\) 足够大时 \(p^2>n\)，且 \(pH_n\equiv H_{\lfloor n/p\rfloor}\bmod p\)，右侧为单位，因为只涉及有限多个固定非零有理数。置 \(j=\lfloor n/p\rfloor\)，这些 \(p\) 不出现在 \(L\) 中正好等价于
\(n/(j+1)<p\le s/j\)。由素数定理求和即可。其余小素数贡献至多 \((\epsilon+o(1))n\)，令 \(\epsilon\) 趋于零。
