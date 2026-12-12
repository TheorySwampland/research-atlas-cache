# 标记位置的半群配对和二阶位移

固定任一实际切线。用[入域 (1)](domain.md)接 07 端的[联合闭型 (1)–(2)][form]、[交织 (1)][transfer]及[全平面尾 (1)][tail]。磁谱计算直接用本端[位置余量 (1)–(7)](../generator/loss.md)，符号稍改以区分两个空间。以下仍为条件推导。

## 记号与结论

真实水平面律为 $\pi$，标量空间为 $L^2(\pi)$，$P_t=e^{-tA}$ 是物理时间传递。$D$ 为物理梯度，标记空间为 $\mathscr E=L^2(\pi M)$，$D^*D=A$。记 $S_t=e^{-tK}$ 为标记半群，所以 $S_tD=DP_t$。$K$ 的型记为 $\mathfrak h$。$\Pi$ 投到闭梯度空间 $\overline{\operatorname{Ran}D}$。$Y_i$ 为标记位置的第 $i$ 个坐标乘子，$i=1,2$。对光滑紧支实面窗 $f$ 及 $s>0$，取
$$
    u=u_s(f)=P_s\xi(f),\qquad
    b_u=Du,\qquad Z_i u=(1-\Pi)Y_i b_u .
$$
$c_u(y,z)$ 是用高度 $s$ 磁窗作端点、以固定 $H$ 为参考的[两点核 (1)][kernel]中的条件三点核。沿用位置余量稿中的谱变量 $p,m$，$a=(|p|^2+m^2)^{1/2}$，$d\nu=(2\pi)^{-2}d^2p\,d\rho(m)/(2a)$。写 $\hat u=e^{-sa}\widehat f(p)$，$v=u_t(g)$ 同理。

对任一 $h\ge0$，有
$$
 \boxed{\begin{split}
 \langle Y_i b_u,S_h Y_i b_v\rangle
   &=\int a\,e^{-ha}\,\overline{\partial_{p_i}\hat u}
                              \partial_{p_i}\hat v\,d\nu
                          +\langle Z_i u,S_h Z_i v\rangle,\\
 \mathfrak h(Z_i u,Z_i v)
   &=\tfrac12 E\iint (y_i-z_i)^2 c_u(y,z)c_v(y,z)\,M(dy)M(dz).
 \end{split}}                                                       \tag{1}
$$
所有式子可对磁窗作有限线性组合，复数时左槽共轭。故取同一窗同一高度时，第一行左边减去显式磁谱项，是 $h$ 上完全单调函数，零时刻右导数为第二行的负值。这里能量是闭型配对，不要求 $Z_i u$ 在 $K$ 的算子域。

## 位置乘子在型域内

有界光滑紧支实位置权 $\phi$ 满足
$$
    \mathfrak h(\phi b_u,\phi b_u)
      =\langle K b_u,\phi^2 b_u\rangle
          +E\iint k(y,z)(\phi(y)-\phi(z))^2 b_u(y)b_u(z) M(dy)M(dz).
                                                                    \tag{2}
$$
$b_u$ 有界且属于 $\operatorname{Dom} K$，$K b_u=D A u$ 也有界，因为有严格正的高度余量，按壳平移取导数。乘法的型域断言可用有界截断的型逼近和光滑位置乘子，跳项的额外费用只用 $\phi$ 本身的有限跳能。将 $\mathfrak h(\phi b_u,\phi b_u)$ 减去 $\mathfrak h(b_u,\phi^2 b_u)$ 展开，记录微分和势项消失，得 (2)。

用大圆盘上的截断坐标 $\phi_R(y)=y_i\chi(y/R)$。这些函数的 Lipschitz 常数一致。按[全平面尾][tail]有
$$
  E\int |y|^2 M(dy)<\infty,\qquad
  E\iint |y-z|^2\big(k(y,z)+|c_u(y,z)|^2\big)M(dy)M(dz)<\infty .
$$
首项用同稿的远处两段振幅平方上盖 $C(1+|y|)^{-6}$。第二项在两半径可比且间距小的一档，按 $R^{-6}|y-z|^{-3}$，余处按 $R^{-6}(1+\min(|y|,|z|))^{-3}$ 积分。对 $\phi_R-\phi_{R'}$ 用 (2) 和支配收敛，得 $Y_i b_u$ 在型域中。由于 $\Pi$ 约化 $S_h$，投影与补投影都保持型域。对 $A u$ 的同类位置乘积至少也在二次空间。

## 两部分的来源

标记型的另一表示为 $\|\delta w\|^2+\frac12\|d w\|^2$，这里 $\delta=D^*$，$d$ 为[闭型稿][form]的反对称微分。对任何在型域内的梯度分量，$d$ 为零。可以先对 $D u_F$ 用[入域 (1)](domain.md)的导数及 $c_F$ 对称性，再用 $K$ 在闭梯度空间与 $A$ 去常数后的酉等价作逼近。具体地用 $D A^{-1/2}$ 识别，先用谱截断再用正高度预测的算子核逼近。补空间上 $\delta$ 为零。于是
$$
        d(Z_i u)_{yz}=(y_i-z_i)c_u(y,z).
$$
确实先对有界截断位置用乘积法则，$D_z b_u(y)=c_u(y,z)-b_u(y)c_H(y,z)$ 中的基准项抵消；再传型极限。得到 (1) 第二行。

用 $B_i=L_{y_i}$ 表刚体一次法向通量，$L_\phi=D^*\phi D$。据[位置余量 (2)](../generator/loss.md)，$\Pi Y_i b_u=D A^{-1}B_i u$，且 $A^{-1} B_i u$ 在磁谱表示恰为 $\mathrm i\partial_{p_i}\hat u$。将半群插在两份分解中，交叉项为零，梯度项用 $S_h D=D P_h$，即得第一行。这里保留了补空间上的标记演化，单用刚体旋转只能计算第一行的积分部分。

## 跳跃二次矩

记
$$
 \begin{gathered}
  J_i(u,v)=E\iint k(y,z)(y_i-z_i)^2 b_u(y)b_v(z)\,M(dy)M(dz),\\
  C_i(u,v)=\langle Z_i u,Z_i v\rangle,\qquad
                   H_i(u,v)=\mathfrak h(Z_i u,Z_i v).
 \end{gathered}
$$
则
$$
 \boxed{\quad
 J_i(u,v)-H_i(u,v)
      =\tfrac12\int (1-p_i^2/a^2)\overline{\hat u}\hat v\,d\nu
                 -\tfrac12\big(C_i(Au,v)+C_i(u,Av)\big).
 \quad}                                                            \tag{3}
$$
用 (2) 极化，$J_i$ 等于
$$
 \mathfrak h(Y_i b_u,Y_i b_v)
     -\tfrac12\left(\langle Y_i b_{Au},Y_i b_v\rangle
                  +\langle Y_i b_u,Y_i b_{Av}\rangle\right) .
$$
第一项由 (1) 的负右导数给出。其余两项的磁谱部分用 $\partial_{p_i}(a\hat u)$ 及对应的 $v$ 项。二次导数积消去，只余
$$
     -\tfrac12 \int a\,(\partial_{p_i}a)
                     \partial_{p_i}(\overline{\hat u}\hat v)\,d\nu .
$$
按 $a\,d\nu$ 的水平 Lebesgue 测度分部，$a\partial_{p_i}^2 a=1-p_i^2/a^2$，得到 (3)。可先在正质量上逐个作，零质量时 $1/|p|$ 在二维可积，原点边项趋零。作用 $A$ 的谱式由正高度差商和同一固定壳的有界代表给出。

特别 $u=v=u_s(f)$ 时，记 $C_i(s)=C_i(u_s,u_s)$。则
$$
     C_i'(s)=2J_i(u_s,u_s)-2H_i(u_s,u_s)
                   -\int (1-p_i^2/a^2)e^{-2sa}|\widehat f|^2\,d\nu .
                                                                    \tag{4}
$$
这一步既不假设 $C_i$ 恒零，也不假设 $J_i-H_i$ 具有逐点符号。$f\ge0$ 时 $J_i\ge0$，$H_i$ 对任意实窗非负。二者分别出现与它们在 (4) 中相减是不同的估计问题。由[严格偏移](../generator/offset.md)及[位置余量 (4)](../generator/loss.md)，$C_1(s)+C_2(s)$ 的主项在尺度协变切线上也严格正，不能把它的出现单独当作异律见证。

[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[kernel]: ../../20261211-ising-c4-05/energy/kernel.md
