# 素数幂尺度上等差关系强制的二次赋值

设 \(p\) 为素数，\(w\) 为任意有限支撑整数权重。若
\[
 A_{p^e}(w)=a+e b,\qquad 0\le e\le L,\quad L\ge2 ,
\]
则
\[
 \min(v_p(a),v_p(b))\ge L(L-1)-\lfloor\log_p(2L-2)\rfloor .
\]
这里 \(A_j=\sum_n w_n(H_{jn}-1/(2jn))\)。结论不需要任何实端估计或矩条件。

## 互素调和和的偶次展开

取 \(F(x)=\sum_{1\le t\le px,\ p\nmid t}1/t\) 对非负整数 \(x\) 定义。由按 \(p\) 分块的几何级数，
\[
 F(x)=\sum_{\nu\ge0}(-p)^\nu
 \sum_{h=1}^{p-1}h^{-\nu-1}\ S_\nu(x),
 \qquad S_\nu(x)=\sum_{l=0}^{x-1}l^\nu .
\]
用第二类 Stirling 数展开得 \(S_\nu(x)=\sum_{i=0}^\nu
 \left\{\begin{smallmatrix}\nu\\i\end{smallmatrix}\right\}i!\binom{x}{i+1}\)，故每项系数赋值至少 \(-\lfloor\log_p(\nu+1)\rfloor\)。这给出闭单位圆盘上的收敛幂级数。因
\[
 F(x+1)-F(x)=\sum_{h=1}^{p-1}(px+h)^{-1},
\]
右端在 \(x\mapsto-1-x\) 下变号，故 \(F(-x)=F(x)\)，可先在非负整数上逐项递推再用连续性。于是
\[
 pF(x)=\sum_{j\ge1}c_j x^{2j},\qquad
 v_p(c_j)\ge 2j-\lfloor\log_p(2j)\rfloor ,
\]
因为仅 \(\nu\ge2j-1\) 贡献且 \(\nu+1-\lfloor\log_p(\nu+1)\rfloor\) 不减。

## 消去低阶幂

写 \(Y_e=A_{p^e}\)，分出 \(p\) 倍数有
\[
 C_e=pY_{e+1}-Y_e=\sum_{j\ge1} c_j p^{2je}\sum_n w_n n^{2j}.
\]
取移位 \(T C_e=C_{e+1}\)，令 \(D(X)=\prod_{i=1}^{L-2}(X-p^{2i})\)。对 \(j\ge L-1\)，\(v_p(D(p^{2j}))=(L-2)(L-1)\)。故 \(D(T)C_0,D(T)C_1\) 均被定理所述的 \(p\) 幂整除，此处只用到 \(Y_0,\ldots,Y_L\)。

[模素数幂验证](verify_gamma_bt_binetpower.py)检验 144 组过滤后的数值。

若 \(Y_e=a+eb\)，则 \(C_e=(p-1)a+pb+(p-1)eb\)。上述两项相减为 \(D(1)(p-1)b\)，其系数是单位，故 \(b\) 有所需赋值。代回第一式得 \(a\) 也有同样的赋值。

## 与实端的联系

若权重质量一、零对数和，且 \(Q A_{p^e}\in\mathbb Z\)，只要
\[
 Q\,\max_{0\le e\le L}|A_{p^e}-\gamma-e\log p|<1/4,
\]
则二阶差分精确为零。固定非零有理 \(A_1=a\) 后，足够长的序列排除这种精度。还需要能在该固定输出下实现此精度的独立构造。仅有误差小或仅有分母受限都不够。
