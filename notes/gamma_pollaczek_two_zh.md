# 两个偶数参数的最高分母位

沿用[相邻分数](gamma_pollaczek_adjacent_zh.md)的 \(T_{n,x},r_n,P_n\)。设 \(n,x\) 为正偶数，\(v=v_2\)，记
\[
 e_0=2v(x)+2v(n),\quad
 e_1=\lfloor\log_2(n-1)\rfloor,\quad
 e_2=\lfloor\log_2(x-1)\rfloor,\quad E=\max(e_0,e_1,e_2).
\]
则既约分母的二进指数至多为 \(E\)，且等于 \(E\) 当且仅当最大值出现奇数次。

令 \(R(z)=\sum r_nz^n,\ P(z)=\sum_{n\ge1}P_nz^n\)。递推给出
\[
 (1-z^2)P'-2xP=z,\qquad
 2xP(z)=-z+R(z)\int_0^z R(-w)\,dw .
\]
因而
\[
 \frac{P_n}{r_n}=\frac1{2xr_n}
 \sum_{k=1}^n\frac{(-1)^{k-1}r_{k-1}r_{n-k}}k .
\]
对 \(k=n\)，由[系数赋值](gamma_pollaczek_adjacent_zh.md)，该项赋值为 \(-e_0\)。对奇数 \(k\)，\(r_{n-k}\) 的赋值为 \(1+v(x)\)，所以整项赋值至少 \(-2v(x)-v(n)>-e_0\)。对偶数 \(k<n\)，整项赋值为
\[
 -v(n)-v(k)+v(n-k).
\]
若 \(v(k)\le v(n)\)，此值至少为 \(-v(n)\)。否则恰为 \(-v(k)\)。所以若 \(e_1\ge e_0\)，还有 \(k=2^{e_1}\) 唯一给出这一类中的最低赋值 \(-e_1\)。

在 \(T_{n,x}\) 的其余项中，\(1/(2x)\) 的赋值大于 \(-e_0\)，交错调和和的唯一最低项在 \(2^{e_2}\)，赋值为 \(-e_2\)。乘以 \(2^E\) 后逐项模 2 即得结论。

[精确检验](verify_gamma_pollaczek.py)核对 \(1\le n,x\le128\) 的 16384 对参数，包括交换公式、系数公式、相邻行列式，并在两个参数都为偶数时核对上述最高位。
