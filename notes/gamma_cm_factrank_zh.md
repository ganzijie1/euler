# 双积分的秩与平移

取[正参数双积分](gamma_cm_factpositive_zh.md)所提取的 \(Y_p=\gamma\log p\)。令 \(X_p=\log p\)。对任意两个不同素数 \(p,q\) 有无条件等价
\[
 \gamma\notin\mathbb Q\iff
 \dim_\mathbb Q\langle X_p,X_q,Y_p,Y_q\rangle\ge3.
\]
事实上 \(X_q/X_p\) 无理，由 Gelfond–Schneider 定理它还超越，否则 \(p^{X_q/X_p}=q\) 不可能。若维数为二，则用有理数写
\(Y_p=aX_p+bX_q,\ Y_q=cX_p+dX_q\)。由 \(X_qY_p=X_pY_q\) 得到
\(b(X_q/X_p)^2+(a-d)(X_q/X_p)-c=0\)，所以 \(b=c=0,\gamma=a=d\)。反向显然。

## 普通平移能检测的方向

先在形式多项式环中把 \(Y_p\) 写成 \(ZX_p\)，暂不代入数值。普通对数平移替换 \(X_p\mapsto X_p+u_p\)，固定 \(Z\)。对任意有理数 \(c\)，由 \(Y_p-cX_p\) 和 \(Y_q-cX_q\) 及它们的所有平移生成的理想恰好为 \((Z-c)\)。一侧由整除性得到，另一侧取 \(u_p=1\) 作差即可。因而即使拥有全部普通平移，仍允许整个纤维 \(Z=c\)。

若能将[形式周期的额外平移](gamma_cm_formal_zh.md) \(Z\mapsto Z+uL\) 也作用在实际数值关系上，则对 \(Z-c\) 取差会得到可逆周期 \(L\)，可立即排除等式。这里的多项式环计算没有提供这种作用。双积分的求值公式也没有自动提供[固定直线判据](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)所需的算术比较。
