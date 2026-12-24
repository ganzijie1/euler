# Charlier 截断点的极点与固定多项式权重

取素数 \(p\)，令 \(B_m\) 取[固定参数](gamma_charlier_window_zh.md) \(n=p\)。固定 \(s\) 及 \(P_0,\ldots,P_s\in\mathbb Q[z]\)，若 \(S=\sum P_j\ne0\)，则存在整数 \(d\ge0\)，对充分大的 \(p\) 有
\[
 v_p\left(\sum_{j=0}^s P_j(p)B_{p-j}\right)=-p+d.
\]
这里权重和是 \(\gamma+\log p\) 的系数。多项式次数和系数均不随 \(p\) 改变。

## 从整数点到亚纯函数

记
\[
 D_r(z)=\sum_{\ell\ge r}\frac{(-z)^\ell}{\ell!}\binom{z-r}{\ell-r},\qquad
 F_j(z)=\sum_{r\ge j}\frac{zD_r(z)}{z-r}.
\]
在 \(r=0\) 时把商因子解释为 1。因 \(\binom{z-r}{\ell-r}=(-1)^{\ell-r}\binom{\ell-z-1}{\ell-r}\)，在任一固定紧集上，二项式绝对值至多 \(2^{O(\ell+1)}\)，故各 \(D_r\) 整，\(F_j\) 在极点外局部正规收敛。每个整数 \(b>\max(s,0)\) 处，\(\sum P_j F_j\) 的留数为
\[
 b S(b)D_b(b)=b S(b)(-b)^b/b!.
\]
它仅在有限个这样的 \(b\) 上为零。故该函数在零点的 Taylor 展开有有限首阶 \(d\)。

## 截断同余

取 \(C=(-1)^p p!/p^p\)。直接展开得
\[
 c_{p-r}/C=\sum_{\ell=r}^p\frac{(-p)^\ell}{\ell!}\binom{p-r}{\ell-r}.
\]
因此 \(pB_{p-j}/C\) 等于 \(pH_p/C\) 加上 \(F_j\) 在 \(z=p\) 的有限和，其中 \(j\le r<p,\ r\le\ell\le p\)。取 \(p>d+3\)。首项赋值为 \(p-1\)，且 \(\ell>d\) 的各项赋值至少为 \(d+1\)。余下的有限和模 \(p^{d+1}\) 等于 \(F_j\) 的 \(d\) 阶 Taylor 多项式在 \(p\) 处的值。对固定权重求和，避开首项系数分子分母的素因子，即得所述等式。
