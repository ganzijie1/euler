# 全部尺度的公分母至少按二次幂增长

令 \(w\) 为任意有限支撑整数权重，质量一、对数和为零，且 \(E=\|K_w\|_*\le1/8\)。设 \(Q\) 为 \(A_1,\ldots,A_M\) 的任一正公分母，\(r=\lfloor M/2\rfloor\ge1\)。则
\[
 \log Q\ge M\log2-O(\log(M+1)).
\]
实际只需 \(Q(2A_{2n}-A_n)\in\mathbb Z\) 对 \(1\le n\le r\) 成立。不需要任何倒数矩或高度限制。

## 有理数的二进赋值

令 \(Y(n)=2A_{2n}-A_n\)，延拓为偶函数并取 \(Y(0)=0\)。由[偶次展开](gamma_bt_binetpower_zh.md)有
\[
 Y(n)=\sum_{j\ge1}c_j n^{2j},\qquad
 v_2(c_j)\ge 2j-\lfloor\log_2(2j)\rfloor .
\]
令 \(C_r=\binom{2r}r\)，\(b_n=\binom{2r}{r+n}/C_r\)。取
\[
 S_r=2\sum_{n=1}^r(-1)^{n-1}b_n Y(n).
\]
则 \(C_r S_r\) 为整体带符号的 \(2r\) 阶中心差分。低于 \(2r\) 次的幂被消去，其余各整数幂的差分均为 \((2r)!\) 的倍数，由下降阶乘基展开即得。故
\[
 v_2(C_r S_r)\ge 2r-\lfloor\log_2(2r)\rfloor+v_2((2r)!).
\]

## 实端不为零

有 \(Y(n)=\gamma+2\log2+\log n-2E_{2n}+E_n\)，其中
\[
 E_n=\int_0^\infty K_w(t)\frac{2\,dt}{t(e^{2\pi nt}-1)}.
\]
因 \(b_n\) 随 \(n\) 递减，交错和对 \(E_n\) 的贡献绝对值至多 \(2E\)，对 \(2E_{2n}\) 的贡献至多 \(2E\)，后者使用 \((e^{4\pi t}-1)^{-1}\le(2(e^{2\pi t}-1))^{-1}\)。

由二项式公式 \(2\sum_{n=1}^r(-1)^{n-1}b_n=1\)。设
\[
 W(t)=2\sum_{n=1}^r(-1)^{n-1}b_n e^{-nt}.
\]
取单位圆上的概率密度 \(|1-e^{i\theta}|^{2r}/(2\pi C_r)\)。以 \(x=e^{-t}\) 代入 Poisson 核，其在该概率下的平均为 \(1-W(t)\)，因密度的第 \(n\) 个 Fourier 系数为 \((-1)^n b_n\)。核的最小值为 \((1-x)/(1+x)\)，所以
\[
 W(t)\le 2x/(1+x).
\]
由 \(\log n=\int_0^\infty(e^{-t}-e^{-nt})\,dt/t\)，
\[
 2\sum_{n=1}^r(-1)^{n-1}b_n\log n
 \ge-\int_0^\infty e^{-t}\tanh(t/2)\frac{dt}{t}\ge-1/2 .
\]
故 \(S_r\ge \gamma+2\log2-1/2-4E>0\)。由逐项绝对值上界 \(S_r=O(r\log(2r))\)。

## 合并

非零整数 \(QC_r S_r\) 的绝对值至少为 \(2^{2r-\lfloor\log_2(2r)\rfloor+v_2((2r)!)}\)。用 \(C_r\le 2^{2r}\) 及 \(v_2((2r)!)=2r-O(\log(2r))\) 即得。若 \(Q\) 为偶数，可从整数中再除以 \(Q\) 的二次幂部分，得同一下界对 \(Q\) 的奇部也成立，因为各 \(Y(n)\) 本身在 2 处整。
