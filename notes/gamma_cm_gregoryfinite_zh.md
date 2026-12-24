# 有限频率的共同控制

对任意固定正整数 \(H\)，若 \(\gamma\) 不是既约分母至多 \(2H\) 的有理数，则存在 \(\delta_H>0\)，使每个充分大的区间 \((X,2X]\) 中至少比例 \(\delta_H\) 的素数同时满足
\[
 \max_{0<\max(|h|,|j|)\le H}
 \left|\frac1{K_p}\sum_{k=1}^{K_p}
 e^{2\pi i(hx_{p,k}+jy_{p,k})}\right|\ll_H X^{-2}.
\]
这里使用[修正后的末项余数](gamma_cm_gregoryjoint_zh.md)。

**证明。** 只须考虑[坐标差方向](gamma_cm_gregoryoff_zh.md)上
\(\|jB_p\gamma\|<K_p^{-1/2}\) 的情形，\(1\le j\le H\)。在同一区间里发生的所有此类事件都给出同一既约分数 \(a/b\)。因为分母整除 \(jB_p\)，大小至多 \(\exp(o(X))\)，不同分数的距离不允许同时逼近到 \(\exp(-cX)\)。

若 \(\gamma\) 无理，出现这些事件时对应的 \(b\) 必须趋于无穷。假设有一列区间使几乎每个素数都发生此类事件。则
\[
 b\mid\operatorname{lcm}(1,\ldots,H)\gcd_{p\ {\rm 发生事件}} B_p .
\]
由[共同因子上界](gamma_cm_gregoryblock_zh.md)，右端至多为 \(2\operatorname{lcm}(1,\ldots,H)\)，矛盾。因此没有这类事件的素数比例有正下界。

若 \(\gamma=a_0/b_0\) 既约且 \(b_0>2H\)，则充分大时必须有 \(b=b_0\)。对 \(b_0\) 的所有素因子同时应用共同因子证明中最后一段。具体地，取
\[
 F=\operatorname{lcm}_{q\mid b_0,\ q\ {\rm prime}} ((q-1)q^A).
\]
取 \(A\) 足够大使每个相关 \(q\) 在 \(F\) 中的赋值恰为 \(A\)，并使各素数例外比例上界的和小于一半。在 \(p\equiv-1\bmod F\) 上仍得到正比例的 \(p\) 满足 \(\gcd(b_0,B_p)\mid2\)。因而 \(b_0\nmid jB_p\)。剩余的几何级数估计与前文相同。

由[已有整数证书](gamma_five_million_bound_zh.md)，可取 \(H=\lfloor10^{5000000}/2\rfloor\)。这里的起始区间和比例没有算成有效数值。若想把 \(H\) 取成任意大，仍须对任意固定有理分母给出排除依据。
