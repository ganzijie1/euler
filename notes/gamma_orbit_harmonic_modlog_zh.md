# 用模素数的截断对数限制整数值 Padé 对

设 \(f\) 为[联合行列式](gamma_orbit_harmonic_block_zh.md)中的标量形式级数，\(Q,P\) 均为整数值多项式，\(\deg Q=n\ge1\)，且
\[
 Qf-P=O(T^{-h-1}),\qquad 0\le h\le n .
\]
记 \(r_n=n![T^n]Q\)。当最大基素数 \(p_r\le2\sqrt n\) 时，有
\[
 \log |r_n|\ge \frac{n+h}{4}\log n-O(n).
\]
这里没有施加额外的导数整性条件。

## 模素数的级数

取 \(2\sqrt n<p\le n\)，以下只考虑充分大的 \(n\)。记 \(e=p-1\)。在直至 \(T^{-n-h}\) 的范围，\(pf\) 的系数在 \(p\) 处整，且
\[
 pf\equiv F(T)=\sum_{1\le l<p}\frac{T^{-le}}l\pmod p .
\]
事实上对 \(e\mid k,\ 1\le k\le n+h<pe\)，有 \(pB_k\equiv-1\pmod p\) 且 \(p\nmid k\)，由 Bernoulli 数分母公式及 Fermat 小定理得到所示系数。若 \(e\nmid k,\ k\ge2\)，取正整数 \(q\) 使 \(q^k-1\) 为 \(p\) 单位且 \(p\nmid q\)。此时
\[
 \frac{q e^{qz}}{e^{qz}-1}-\frac{e^z}{e^z-1}-\frac{q-1}2
\]
是 \(e^z-1\) 的 \(p\) 整幂级数，因为简单极点抵消。故其 \(z^{k-1}/(k-1)!\) 系数 \((q^k-1)B_k/k\) 在 \(p\) 处整。这一步包括 \(p\mid k\) 的情形。

## 消去公共因子

令 \(s\) 为使 \(p^s Q\) 的普通系数均在 \(p\) 处整的最小非负整数。若 \(s=0\) 则 \(v_p(r_n)\ge\lfloor n/p\rfloor\)。设 \(s>0\)，由多项式部分关系 \(p^{s+1}P\) 也在 \(p\) 处整。记二者约化为 \(U,V\)，其中 \(U\ne0\)。有
\[
 (T^p-T)^s\mid U,\qquad (T^p-T)^{s+1}\mid V.
\]
确实，在下降阶乘基下系数同样在 \(p\) 处整。由整数值性，\(p^sQ\) 的第 \(j\) 个下降阶乘系数为 \(p^s\) 乘整数再除以 \(j!\)。当 \(j<sp\) 时它模 \(p\) 为零，因为 \(n<p^2\)。其余下降阶乘均含所需因子。对 \(P\) 同理。

同时除以 \((T^p-T)^s\)，得 \(U_0\ne0,V_0\) 且
\[
 U_0F-V_0=O(T^{-h-sp-1}),\qquad \deg U_0\le n-sp.
\]

## 截断对数的消失阶

置 \(D=\deg U_0,\ H=h+sp\)。在 \(\mathbb F_p(T)\) 中
\[
 F'=-\frac{e}{T(T^e-1)}+O(T^{-pe-1}).
\]
故
\[
 -eU_0^2-T(T^e-1)(V_0'U_0-V_0U_0')
 =O(T^{D+e-H-1})+O(T^{2D+e-pe}).
\]
第二项指数为负。左边多项式不为零，否则有理函数 \(V_0/U_0\) 的导数在 \(T=1\) 的留数为 \(-1\)，而任意有理函数导数的留数为零，在正特征下亦然。故 \(H\le D+e-1\)，推出
\[
 s\le\frac{n-h+p-2}{2p},\qquad
 v_p(r_n)\ge\lfloor n/p\rfloor-s\ge\frac{n+h}{2p}-2 .
\]
由 \(\sum_{2\sqrt n<p\le n}(\log p)/p=\tfrac12\log n+O(1)\) 即得结论。

该界约束同时在全部整数点取整数值的 \(Q,P\)。如果只在一个指定点要求整性，公共因子的论证不能直接使用。
