# 多项式代入下两组阶乘分母的交

对首一整数多项式 f，次数 D 大于零，定义
\[
 \Lambda_f(N)=\sum_{jD+r\le N,\ 0\le r<D}\mathbb Z\, x^r f(x)^j/j!.
\]
这是把[单位根处的比较](gamma_cm_dickmanpairmixedcollision_zh.md)推广到多项式代入时使用的格。对 \(q\in\Lambda_f(N)\)，展开
\[
 q\sum_{l\ge0}(-1)^l l!f^{-l}
\]
得到的负幂 \(f^{-k}\) 的系数是次数小于 D 的多项式，系数被 \(k!\) 整除。此处按 f 作为变量分组。

令 \(h=\operatorname{lcm}(f,g)\) 取首一，\(L=\deg h\)。有
\[
 \Lambda_h(N)\subseteq\Lambda_f(N)\cap\Lambda_g(N),
\]
且对所有满足模 p 后最小公倍式次数不降的素数，张量到 \(\mathbb Z_p\) 后等号成立。特别是 f 和 g 去掉最大公因式后结式为 \(\pm1\) 时，整体等号成立。

## 证明

因 \(h^j\) 为 \(f^j\) 的整数多项式倍数，按 f 除法展开后只出现次数至少 j 的项，故包含性成立。

固定好素数 p。对交中的非整 q，设最小 \(t>0\) 使 \(p^t q\) 整，令 m 为使 \(v_p(m!)\ge t\) 的最小下标。首一三角基 \(x^r f^j\) 的换基在整数上可逆。故 \(p^t q\) 模 p 后是 \(f^m\) 的倍数，同理也是 \(g^m\) 的倍数。于是可写为 \(h^m R\bmod p\)，其中 R 可提升为 p 进整多项式且 \(\deg R\le N-mL\)。减去 \(p^{-t}h^mR\) 属于减去 \(\Lambda_h(N)\) 中的一项，令 t 严格下降。归纳到整多项式即证。

## 分母主项

由三角基行列式，
\[
 \log[\Lambda_h(N):\mathbb Z[x]_{\le N}]
 =\sum_{j=0}^N\log(\lfloor j/L\rfloor!)
 =\frac{N^2\log N}{2L}+O_h(N^2).
\]
有限个坏素数至多改变 \(O_{f,g}(N^2)\)，因为每个方向只涉及 \(N!\) 的分母。故交格的主项相同。

例如 \(f=x^D,\ g=x^{D-1}(x+1)\) 在零点分别消失 D 和 \(D-1\) 阶。两者的最小公倍式次数 \(D+1\)，公共分母的对数体积比单独使用 f 少 \(N^2\log N/(2D(D+1))+O_D(N^2)\)。同次多项式仍需计入这笔损失。
## 每个素数处的精确公式

对任一 p，取 \(h_p\) 为 \(\operatorname{lcm}(\bar f,\bar g)\) 的任一首一同次提升，令 \(L_p=\deg h_p\)。则
\[
 (\Lambda_f\cap\Lambda_g)\otimes\mathbb Z_p=\Lambda_{h_p}\otimes\mathbb Z_p.
\]
包含性只需写 \(h_p=fA+pB\)，把 \(h_p^j/j!\) 展开为 \(f^i/i!\) 乘整系数多项式之和，因为 \(p^k/k!\) 是 p 进整数。可取 A 为多项式商，B 的次数低于 f，故次数上界不变。反向使用前述逐层下降法，把 h 换成 \(h_p\)。同理适用于任意有限族。因而相对于 \(\Lambda_h\) 的指数在 p 处的赋值为
\[
 \sum_{j=0}^N\left[v_p(\lfloor j/L_p\rfloor!)-v_p(\lfloor j/L\rfloor!)\right].
\]

