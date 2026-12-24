# 绝对 Shtuka 能否补上 \(M(\gamma)\) 的全球比较

## 当前可以确认的范围

标准 \(p\)-进 Shtuka 或 Fargues--Fontaine 曲线上的对象，主要编码 \(p\)-进局部系统、\(F\)-isocrystal、Hodge--Tate 过滤和 Frobenius 修改。Li--Zhang 的 Dwork 晶体比较可以把指数扭曲 de Rham 实现接到刚性 \(p\)-进上同调。

这条链条仍然只给出
\[
\text{指数 de Rham}\longleftrightarrow\text{Dwork 刚性实现}.
\]
它没有自动给出复端快速衰减周期与 \(p\)-进 Shtuka 的同一全局轨道。

## “绝对 Shtuka”的状态

目前公开资料中出现的 absolute shtuka 多数仍是候选定义、研究计划或非正式构造。尚未有一个已经建立的定理，能够对 Fresán--Jossen 的指数动机 \(M(\gamma)\) 同时提供

1. 复端快速衰减 Betti 实现；
2. 所有素数处的 Dwork 或刚性实现；
3. 一个带 \(\mathbb G_a\rtimes\mathbb G_m\) 作用的统一周期比较矩阵；
4. 代数关系在该统一轨道上的不变性。

所以不能把“绝对 Shtuka”这个名称本身当成全球比较已经完成的证据。

## 对 \(M(\gamma)\) 的最小绝对对象

若要让绝对 Shtuka 直接服务于 Euler 常数，只需构造一个两维对象 \(\mathscr M_\gamma\)，满足
\[
\mathscr M_{\gamma,\mathrm{dR}}=H^2_{\mathrm{dR}}(X,Y,d-df),
\qquad f=xy,
\]
其复端比较矩阵含有 \(\gamma\) 和 \(2\pi i\)，并且在每个好素数 \(p\) 处有 Frobenius 斜率
\[
a_p=\frac{2p}{p-1}\Gamma'_p(0).
\]
还需证明所有实现共享同一个代数轨道。只要这一步成立，二维轨道计算便推出
\[
\gamma,\ 2\pi i\quad\text{代数独立}.
\]

## 结论

绝对 Shtuka 提供了合适的语言方向，但目前没有已证的现成定理把它应用到 \(M(\gamma)\) 并完成全球比较。它把缺口重新表述为统一实现的构造问题，尚未消除该缺口。

参考：

- [Li--Zhang, Exponentially twisted de Rham cohomology and rigid cohomology](https://link.springer.com/article/10.1007/s00208-023-02772-x)
- [OpenAI, Monodromy and algebraic relations among periods](https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026)
- [Fresán--Jossen, Exponential motives](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf)
- [Scholze 关于 shtuka over \(\operatorname{Spec}\mathbb Z\) 的公开说明](https://mathoverflow.net/questions/518553/would-a-shtuka-over-operatornamespec-bbb-z-prove-effective-results-in-numbe)

