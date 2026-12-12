# 逆向伸缩中均场与同位作用各自的二阶项

ising-04，Lacia。沿用 [单层磁单位 (1)–(4)](native.md)、[压强曲率 (1)](../relative/curvature.md)、[正相消跳 (1)](../order/jump.md)、[严格性 (2)](../relative/affine.md#结论) 及各自的候选输入。只对题定同一实际切线 $X$ 的两份副本计算。取 $F'_X(1)=1$，辅助剂量取一。以下 $z$ 是**体积倍率的对数**，对应单轴共同长度倍率 $e^{z/3}$。省略两层下标写
$$
    P(t)=P_{XX}(1,1;t),\quad M(t)=M_{XX}(1,1;t),\qquad
    E=t\partial_t P,\quad V=(t\partial_t)^2P,\quad W=E-e-4p/3.
$$
无自变量时均在剂量一处取值，$e,p$ 为 [纵横谱](../relative/spectrum.md) 的质量。$E_*,V_*$ 为对应的均场剂量导数。

## 均场没有额外的二阶差

令 $\eta=F_X''(1)$，$\rho=(1-\eta)/(1+\eta)$。由 [正源全纯性](periodic.md#增长域中的截断二点) 得 $F_X$ 在正轴实解析，具体沿长方体取极限时，每体积对数配分在正实点小圆盘内共同有界，全纯极限唯一。由 [磁源两个极大点](well.md#饱和的二次上盖) 得 $\eta<1$，由 [局部正下盖](well.md#有号场的方向损失) 得 $\eta>0$。因此 $0<\rho<1$。有
$$
 \boxed{\qquad
    E_*=1,\qquad V_*=1/\rho,\qquad
    \left.\frac{d^2}{dz^2}M_{XX}(e^z,e^{-z};1)\right|_{0}
               = M-\rho=M-E_*^2/V_* .
                      \qquad}                                       \tag{1}
$$
确实正最大点的方程在原点有可逆 Jacobi 矩阵
$\left(\begin{smallmatrix}1&-\eta\\-\eta&1\end{smallmatrix}\right)$。
故正解解析，压强直接用最大点微分。共同剂量的对数导数在对称解 $m=n=1$ 处使两枚均值各增 $\eta/(1-\eta)$。因 $t\partial_t M=t m n$，得到前两式。逆向变化 $z$ 时两枚均值的导数依次为 $-\eta/(1+\eta),\eta/(1+\eta)$。上确界的一阶导数为
$$
                   -e^z I_X(m)+e^{-z}I_X(n).
$$
再求一次导数，用 $I_X(1)=1-F_X(1)$、$I'_X(1)=1$ 及 $M=2F_X(1)-1$，得 (1)。

对照实际压强的二阶项 $P-W$，所需符号 $W\le P$ 在均场若照抄同一目标，仅相当于 $2F_X(1)-1\ge\rho$。这只是单层压强对数斜率在一处非减，因为
$$
  \left.\frac{d^2}{du^2}\log F_X(e^u)\right|_0
                  =\frac{F_X(1)(1+\eta)-1}{F_X(1)^2}.
$$
该单层符号没有由 GHS 凹性给出。且 (1) 恰是用均场替代全作用时 Cauchy 二次比较的等号值。

## 同位余量的两份单位

令
$$
   U_z=X_{e^{z/3}},\quad N(z)=\log n_X(e^{z/3}),\qquad
   \mathcal R(U,V)=P_{UV}(1,1;1)-F_U(1)-F_V(1)+1
$$
用 [单层单位](native.md#先约定一个单层单位)，$\mathcal R$ 始终只在 $F'_U(1)=F'_V(1)=1$ 时计算。于是
$$
                c\le\mathcal R(U,V)\le C .
$$
考虑这个**余量自身**的差
$$
       L(z)=\tfrac12\big(\mathcal R(U_z,U_z)
                  +\mathcal R(U_{-z},U_{-z})\big)
                                    -\mathcal R(U_z,U_{-z}) .
$$
它等于实际压强的 Cauchy 差，因为两份均场恰是可分离的和，固定 $z$ 时也精确消去。由 [严格夹角](../gradient/angle.md)，$L(z)\ge0$，且取零当且仅当 $U_z,U_{-z}$ 同律。原点二次项为
$$
   \boxed{\qquad
           L''(0)=W-2\rho E+\rho^2 V
                   =W-E^2/V+\frac{\dot E^2}{V} .
                 \qquad}                                           \tag{2}
$$
这里 $\dot E$ 是 $E(U_z)$ 在固定剂量一处沿 $z$ 的导数。$L''(0)$ 按对称二次展开理解。对无尺度律的切线，(2) 严格大于 $\dot E^2/V$，按 [严格曲率](../relative/affine.md) 的额外前提。

具体地，由 (1) 所用最大点或 $H_X(r)F'_X(H_X(r))=r^{-3}$ 得
$$
      N'(0)=-\eta/(1+\eta),\qquad
      1+2N'(0)=\rho,\qquad
      P(U_z)=e^z P(e^{-z-2N(z)}),\quad E(U_z)=e^z E(e^{-z-2N(z)}).
$$
故 $\dot E=E-\rho V$。第一份自压强在原点的二次导数为
$$
                 P-2\rho E+\rho^2 V-2N''(0)E.
$$
交叉压强为 $P_{XX}(e^z,e^{-z};\exp(-N(z)-N(-z)))$。剂量只变 $-N''(0)z^2+o(z^2)$，按剂量凸性、联合连续与原点可微性，其二次导数为 $P-W-2N''(0)E$，相减即得 (2)。

因此在允许两层体积与磁源联动时，均场消去确实是精确的。仍需控制的是常数量级余量的**跨单位差**。在同一时刻还可写成
$$
               W-P=L''(0)-\dot P+\rho\dot E ,
                         \qquad \dot P=P-\rho E .                  \tag{3}
$$
[统一同阶式](native.md#任意倍率剂量与场单位的一致比较) 在相似伸缩上只给 $\mathcal R$ 有界且正，未给出 (3) 中三项之和的上盖。未取得完整 C。
