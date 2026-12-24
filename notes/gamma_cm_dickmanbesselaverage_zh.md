# 合数分母和消去素数对数

对正整数 q 取有理阶有限部的平均
\[
 T_q=2\log2+\frac1{\varphi(q)}
 \sum_{1\le a\le q,\ (a,q)=1}C_{a/q-1/2}.
\]
直接由[有理阶公式](gamma_cm_dickmanbesselorders_zh.md)，
\[
 T_q=\gamma+\sum_{p\mid q}(v_p(q)+1/(p-1))\log p .
\]
事实上对所有 \(1\le a\le q\) 取和得
\(-\sum\psi(a/q)=q(\gamma+\log q)\)，再作 Möbius 反演。系数 \(1/(p-1)\) 来自只取与 q 互素的分子。对单个分子的值模掉[代数单位对数域](gamma_cm_dickmanbesselprime_zh.md)后也有同一表达式。因为 \(1-\zeta_d\) 在 d 有至少两个不同素因子时为单位，在 \(d=p^j\) 时其对数模单位部分等于 \(\log p/\varphi(d)\)。有理参数公式中相应系数和为 \(\mu(d)\)，故只有 \(d=p\) 贡献。

## 三点消元

若 \((m,n)=1\)，则
\[
 T_m+T_n-T_{mn}=\gamma .
\]
例如 \(T_3+T_5-T_{15}=\gamma\)。对不同正整数 q，系数向量互异，故 \(T_q-T_{q'}\) 是某非单位正有理数的对数的非零有理倍数，其中非单位指不等于 1。于是不同平均值的差均超越。

## Schanuel 结论能给出的判别

取有限素数集合 S。由上式，
\[
 \overline{\mathbb Q}(T_1,T_p:p\in S)=
 \overline{\mathbb Q}(\gamma,\log p:p\in S).
\]
若 S 至少含两个元素，也可用任意两个不同素数的乘积所对应的 \(T_{pq}\) 取代 \(T_1\)。采用[素数对数独立性](gamma_cm_dickmanbesselprime_zh.md)，右端的超越次数至少为 \(|S|\)。证明它达到 \(|S|+1\) 将推出 \(\gamma\) 超越。

更弱的、恰与无理性等价的要求是不存在有理系数仿射关系
\[
 A+B(T_p+T_q-T_{pq})=0,\qquad B\ne0.
\]
这里所有对数的系数都已精确消失，故已有对数独立性不能给出限制。对任何有理数 c，把全部 \(T_n\) 同时平移 \(c-\gamma\) 会保留每一个两点差值，并使这个关系在 \(A=-c,B=1\) 时成立。
