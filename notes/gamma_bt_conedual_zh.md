# 正权重同余的短对偶向量

取[四删列](gamma_bt_positive_zh.md)，列数 \(m=\binom{n+4}4\)，值向量记为 \(S\)。令
\[
 K=\{c\in\mathbb Z^m:S\cdot c\in\mathbb Z\},\qquad
 H=\{(\mathbf1\cdot c,S\cdot c):c\in K\}.
\]
星号表示通常内积下的对偶格。记 \(R_n=n^{O(1)}20^n\) 为保持两行取整的统一误差上界。则
\[
 \{y\in K^*:\|y\|_\infty<1/(2R_n)\}
 =
 \{u\mathbf1+vS:(u,v)\in H^*,\ \|u\mathbf1+vS\|_\infty<1/(2R_n)\}.
\]

事实上，任取两行公共实核中的 \(x\)，每个实倍数 \(tx\) 可在距离 \(R_n\) 内找到公共核中的整数向量，距离用一范数。于是 \(ty\cdot x\) 对所有实数 \(t\) 到最近整数的距离都严格小于 \(1/2\)，迫使 \(y\cdot x=0\)。因此 \(y\) 是两行的线性组合，且内积在 \(K\) 上为整数恰好等价于系数对属于 \(H^*\)。

## 一个精确的有限判据

写 \(S_-=\min S_I,\ S_+=\max S_I\)，则
\[
 \min_{0\ne y\in K^*}\|y\|_\infty=
 \min_{(u,v)\in H^*\setminus\{0\}}
 \max(|u+vS_-|,|u+vS_+|)
\]
只要右侧小于 \(1/(2R_n)\)。右侧是有理二维格问题。另有 \(K^*=\mathbb Z^m+\mathbb Z S\)，因为右边包含整数格并模整数格具有恰为最小公分母的阶，与 \(K\) 的指数一致。

若 \(H=\mathbb Z^2\)，一个满足上述严格短界的非零向量必给出整数 \(u,v\)，且
\[
 1\le |v|\le\frac{2\|y\|_\infty}{S_+-S_-},
 \qquad |u+v\gamma|\le
 \left(1+2\frac{\gamma-S_+}{S_+-S_-}\right)\|y\|_\infty .
\]
例如取 \(\|y\|_\infty\le e^{-3.01n}\)，则 \(|v|\le e^{(\lambda-3.01)n+o(n)}\)，误差至多 \(O(e^{-3.01n})\)。故若这些向量的斜率 \(-u/v\) 不断改变，就要求非常强的有理逼近。

若 \(y\) 所有坐标严格同号，每个正整数解都有 \(\sum c_I\ge1/\|y\|_\infty\)，因为内积是非零整数。有理假设 \(\gamma=a/b\) 恰给出这样的向量 \(a\mathbf1-bS\)，范数为 \(e^{-\lambda n+o(n)}\)。仍需独立排除这种短向量。
