# 共用分母的对数步长与无偏舍入

在[三次量级构造](gamma_dwork_logisticladder_zh.md)中可取
\[
 d\ll N^{5/2}(\log N)^6,\qquad
 \max\{p:v_p(Z^d)\ne0\}\ll N^2(\log N)^7.
\]
保持 \(|\log Z-s|\le e^{-N\log N},\ h(Z)=O_s(\log N)\)。以下记 \(l=\log N,\ M=\lceil 4Nl\rceil,\ R=\lceil10M^2\log(M+2)\rceil\)。取前篇消去 0 至 M 阶矩的 \(c_j,\ j\le R\)，其余补零。仍记 \(F(x)=\sum c_j\log(x+j)\)。

## 小值不能过早出现并一直维持

令 \(u_0=1/(100l)\)。用 \(F(2u_0)-F(u_0)=\log2+O(u_0(1+\log R))\)，可取 \(x_0\in\{u_0,2u_0\}\) 使 \(|F(x_0)|>1/4\)。若 \(x\ge x_0,\ |F(t)|\le Y\le1/4\) 对全部 \(t\ge x\) 成立，则
\[
 \log(1/Y)\ll \sqrt{xl}\, l .
\]

证明取 \(\delta=\sqrt{u_0}/2,\ f(w)=F(w^2)\)，用主值对数。它在 \(\Re w\ge\delta\) 上解析，且 \(|f|\le N^{O(1)}=:B\)。这是由于 \(|w^2+j|=|w+i\sqrt j||w-i\sqrt j|\ge\delta^2\)，在 \(|w|^2>2R\) 时可消去共同对数。在右半平面 \(\Re w>\delta\) 中删去 \(I=[\sqrt x,\sqrt{2x}]\)。对该域取
\[
 g(w)=\frac1{\sqrt x}\int_I \log\left|\frac{w+t-2\delta}{w-t}\right|\,dt .
\]
它调和且非负，在左边界及无穷远为零，在 I 上不超过绝对常数 \(C_0\)，由缩放后的对数奇性可积可见。对 \(w_0=\sqrt{x_0}\)，有 \(g(w_0)\gg\sqrt{u_0/x}\)，由 \(\log((1+y)/(1-y))\ge2y\) 即得。最大值原理给出
\[
 \log|f(w_0)|\le \log B-C_0^{-1}g(w_0)\log(B/Y),
\]
从而得证。若 \(w_0\in I\) 则已与 \(Y\le1/4\) 矛盾。

## 统一网格

取 \(Q=\lceil l^4\rceil\)。对每个 \(e^{-N l}/4\le Y\le1/4\)，取最后一个满足 \(|F(x)|=Y\) 的 x，由 \(x\ge4R\) 时的 Taylor 估计可知 \(x<4R\)。在 \(1\le u\le2\) 上用前篇方法将 \(F(xu)\) 截到 \(k=\lceil C(l+\log(1/Y))\rceil\) 次，误差至多 \(Y/100\)。前节给出 \(k^2\ll xl^3\)，因此 Markov 导数估计允许把 x 向上舍入到 \(m/Q\)，相对函数误差小于 \(1/10\)。

依次取 \(Y_i=2^{-i-2},\ 0\le i\le J\)，到首次 \(Y_J\le e^{-Nl}/2\) 为止。改变符号后取得正步长
\[
 \lambda_i=\sum_{n\le 6QR}v_{i,n}\log n,\qquad
 0.9Y_i\le\lambda_i\le1.1Y_i .
\]
每个 \(v_i\) 是 \(c_j\) 在 \(m+Qj\) 上的平移或其负向量，故 \(\|v_i\|_2\le\sqrt{R+1}\)。

## 相关的舍入项

用 \(\log(3/2)\) 的整数倍先将 ds 缩至余差 \(e_{-1}\)，绝对值不超过 \(1/4\)。在第 i 步以条件均值 \(e_{i-1}/\lambda_i\) 随机取相邻整数 \(q_i\)，令 \(e_i=e_{i-1}-q_i\lambda_i=\lambda_i\epsilon_i\)。则 \(|\epsilon_i|\le1\)，各 \(\epsilon_i\) 两两正交，且
\[
 \sum_{i=0}^J q_iv_i=
 \frac{e_{-1}}{\lambda_0}v_0+
 \sum_{i=0}^{J-1}\epsilon_i\left(\frac{\lambda_i}{\lambda_{i+1}}v_{i+1}-v_i\right)
 -\epsilon_J v_J.
\]
相邻比有界，故总向量平方范数的期望为 \(O((J+1)R)\)。存在一次选择使其绝对值和
\[
 \ll\sqrt{QR}\sqrt{(J+1)R}\ll N^{5/2}l^{11/2}.
\]
取 \(d\asymp N^{5/2}l^6\) 整除 D，例如取 2 和 3 的最大可用幂再乘适当的 5 的幂。由前篇的高度计算及 \(|e_J|\le e^{-Nl}\) 即得结论。
