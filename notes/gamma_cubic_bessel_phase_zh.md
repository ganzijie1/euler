# 二进子空间估计排除三阶误差的异常抵消

取 \(x=2^\ell\)，\(\theta_x=3\sqrt3 x/2+\pi/3\)。由 [OpenAI 的整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 得
\[
 |\sin\theta_x|\ge x^{-o(1)} .
\]
这里表示每个固定 \(\epsilon>0\) 最终都有 \(|\sin\theta_x|>x^{-\epsilon}\)。

取最接近 \(\theta_x/\pi\) 的整数 \(k\)，令 \(y=3k-1\)。在无穷处取独立线性形式
\[
 X,\quad (9\sqrt3/2)X-\pi Y,
\]
在二进处取坐标型。系数属于曲线周期域，因为 \(\pi\) 可由单位圆上的 \(dz/z\) 积分得到。对 \((x,y)\)，绝对值乘积至多 \(3|\theta_x-k\pi|\)，因为 \(x|x|_2=1\)。若正弦沿子列小于 \(x^{-\epsilon}\)，则乘积小于高度的 \(-\epsilon/2\) 次幂。子空间定理迫使有一条固定有理直线包含无穷多个点，矛盾于 \(y/x\to9\sqrt3/(2\pi)\) 无理。

代入[三阶渐近式](gamma_cubic_bessel_zh.md)，其 \(O(1/x)\) 项被主项压住，得到每个充分大二幂上的界
\[
 \log|R(x)-\gamma-\log x|
 =-\tfrac92 x+o(\log x),\qquad
 \log|C(x)-\gamma|=-\tfrac92 x+o(\log x).
\]
后一式中 \(C(x)=(\ell+1)R(x)-\ell R(2x)\)，第二个尺度的误差指数更小。结合[张量系统的分母下界](gamma_cubic_bessel_tensor_zh.md)，可得
\[
 \log\left(\operatorname{den}(C(x))|C(x)-\gamma|\right)
 \ge(1/3-o(1))x\log x.
\]
所以这组具体有理逼近在全部充分大二幂上，清分母后的误差发散。这里的结论限制的是该逼近族，不决定 \(\gamma\) 是否有理。
