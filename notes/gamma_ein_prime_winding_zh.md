# 单个零绕数与素数端点

采用 [OpenAI 预印本陈述的 Schanuel 命题](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)。设 \(X=e,\ Y_a=e^a\operatorname{Ein}(a),\ G_a=e^a E_1(a)\)，记 \(G=G_1\)。则存在至多一个例外素数，删去它后记其余素数的集合为 \(S\)。对任意代数数域 \(K\subseteq\overline{\mathbb Q}\)，在
\[
 K[X,Y_1,(Y_p)_{p\in S}]
\]
中，零绕数变换下的常值元素恰好为
\[
 \begin{cases}K,&\gamma\notin K,\\ K[G],&\gamma\in K.\end{cases}
\]
此处多项式都只使用有限个端点。对 \(\gamma\) 是否有理的两种情况，采用同一证明框架。

## 取最高加权次数

由[端点的绕数公式](gamma_ein_double_winding_zh.md)，\(\Phi_0\) 将 \(X\) 变成 \(t=e^z\)，将 \(Y_a\) 变成 \(G_a+(\gamma+\log a)t^a\)。若 \(\gamma\) 超越，先使 \(\gamma,(\log p)_{p\in S}\) 在代数数上代数独立。事实上 \((\log p)_p\) 的独立性可由 Schanuel 直接得到，因为指数均为代数数。加入一个超越数时，至多删去一个原有成员就能恢复独立性。若该数在对数域上代数，取与之构成代数关系的极小有限子集，删去其中任何一项，余下各项与新数即独立。这是代数闭包的交换性质。

此时 \(\gamma,(\gamma+\log p)_{p\in S}\) 也代数独立。给 \(X,Y_1\) 赋权 1，给 \(Y_p\) 赋权 \(p\)。任意正加权次数的非零多项式在变换后仍保留其最高次，因为同一权重下 \(X\) 的次数由其他次数唯一确定，最高系数是上述独立数的非零多项式。故没有非常数多项式的像为常值。

若 \(\gamma\) 代数，先把系数域扩大到 \(\overline{\mathbb Q}\)。此时 \(G=Y_1-\gamma X\) 为常值且超越。由同样的交换性质可使 \(G,(\log p)_{p\in S}\) 代数独立。把 \(Y_1\) 换成 \(G\)，将其视为系数，前面的加权次数论证说明常值元素正好是 \(\overline{\mathbb Q}[G]\)。回到原系数域，若 \(\sum_{i=0}^d c_i(Y_1-\gamma X)^i\) 的所有系数均在 \(K\)，且 \(d>0,\ c_d\ne0\)，比较 \(Y_1^d\) 和 \(XY_1^{d-1}\) 两项得 \(c_d,-d c_d\gamma\in K\)，所以 \(\gamma\in K\)。用到的形式坐标独立性由[有限端点证明](gamma_ein_value_orbit_zh.md)给出。

## 连续删去不同端点

如果 \(\gamma\) 代数且 \(G\) 在所有素数对数生成的域上超越，无须删去素数。若必须在独立性步骤删去素数，则在最小相关集合中可任选其一。若 \(\gamma\) 超越，类似结论用 \(\gamma\) 代替 \(G\)。

因此，加入这些端点后的问题仍然集中在 \(Y_1\) 的斜率 \(\gamma\)。零绕数下 \(\mathbb Q[X,Y_1]\) 的常值判据见[单个端点](gamma_ein_fixedfield_zh.md)。
