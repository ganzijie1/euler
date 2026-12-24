# 保留非零总质量时几乎全部小于 n 的素数对数必须出现

考虑[经典积分](gamma_sondow_classicalrank_zh.md)在 \([n,n+r]\) 的整数线性组合，\(r=o(n)\)。设权重的一范数 \(H\le e^{o(n)}\)，总质量 \(C=\sum v_m\binom{2m}m\ne0\)，第 \(p\) 个对数系数为 \(b_p=\sum v_m a_p(m)\)。则
\[
 \#\{p\le n:b_p=0\}=o(n/\log n),\qquad
 \log |C|\sim n\log 4.
\]
以下为待复核推导。

## 公因数

令 \(g=\gcd_{n\le m\le n+r}\binom{2m}m\)。若 \(p>\epsilon n\)，固定 \(\epsilon>0\)，则 \(p^2>2(n+r)\)。除非某个 \(jp\) 处在 \([n,n+r]\) 或 \([2n,2n+2r]\)，赋值
\[
 \lfloor 2m/p\rfloor-2\lfloor m/p\rfloor
\]
在窗口内恒定。例外素数只有 \(o_\epsilon(n/\log n)\) 个，因为 \(j\) 只能取固定有限个值，由素数定理可对各缩小区间分别估计。小素数对单个中心二项式系数的对数贡献至多
\(\pi(\epsilon n)\log(2n)=O(\epsilon n)\)。因此令 \(\epsilon\to0\)，
\[
 \log g=n\log4-o(n).
\]
由 \(g\mid C\) 和绝对值上界，得 \(\log|C/g|=o(n)\)。

## 对数消失产生的额外因子

固定 \(\epsilon>0\)，对 \(\epsilon n<p\le n\) 的素数有 \(p^2>2(n+r)\)。由[逐剩余类留数](gamma_sondow_residueclass_zh.md)，
\[
 C-pb_p\equiv0\pmod {p^{2\lfloor n/p\rfloor+1}}.
\]
而 \(v_p(g)\le1\)。因此若 \(b_p=0\)，则 \(p^2\mid C/g\)。故这样的素数只有 \(o_\epsilon(n/\log n)\) 个。让 \(\epsilon\to0\) 得结论。

进一步，除了 \(o(n/\log n)\) 个素数以外，\(\sqrt{2(n+r)}<p\le n\) 上都有
\(v_p(b_p)=v_p(g)-1\)，因为 \(v_p(C)=v_p(g)\) 且同余右侧阶数至少为三。由此
\[
 \log\operatorname{lcm}_{p}\operatorname{den}(b_p)
 \ge (2-\log4-o(1))n .
\]
事实上 \(g\) 的大于 \(n\) 的素因子对数贡献为 \(n+o(n)\)，因为所有 \(n+r<p\le 2n\) 都出现一次。于是 \(p\le n\) 上未进入 \(g\) 的素数的对数和为 \((2-\log4+o(1))n\)。这些素数除去前述例外均须进入相应 \(b_p\) 的分母。

