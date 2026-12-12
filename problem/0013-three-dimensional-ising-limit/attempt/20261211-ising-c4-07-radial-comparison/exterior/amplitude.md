# 无穷远振幅的解析性与面动量零端

Lacia，ising-07。采用[幂误差 (1)–(3)](power.md)和[复半径 (2)](../ground/power.md)及其所引候选输入。固定任一实际切线 $Y$，长度换元为 $X=Y_{[R]}$，真面二次空间按同一份记录等距识别，$\xi_X(f)=\xi_Y(f_R)/g_Y(R)$，$f_R(x)=R^{-2}f(x/R)$。取
$$
   T_R(f)u=\frac{1}{g_Y(R)}\int f(x)\tau_{Rx} u\,d^2x,\qquad
   b_Y(s)=\frac{\ell(Y_{[s]})}{g_Y(s)},\qquad
   v_s=v_{Y,s} .
$$
$v_s$ 是单位正向首态。点表示以 $\log s$ 微分。常数对实际切线一致。

## 解析展开

存在固定 $\rho,\theta>0$，$b_Y(e^z)$ 延拓为 $|\Im z|<\rho$ 中无零点的全纯函数，且
$$
 \boxed{\begin{aligned}
       &|b_Y(e^z)|\asymp b_Y(e^{\Re z}),\\
       &\|T_R(f)v_{e^z}-b_Y(e^z)\xi_X(f)\|
                    \le C_f b_Y(e^{\Re z}) (e^{\Re z}/R)^\theta,
                      \qquad R\ge e^{\Re z}.
 \end{aligned}}                                                     \tag{1}
$$
此处 $v_{e^z}$ 为正取向解析延拓。允许施加任意固定阶 $z$ 导数，常数另乘 $C^{n+1}n!$。$f$ 可为 Schwartz 窗，$C_f$ 至多是
$$
                    C\sum_{k\in\mathbb Z^2}\|f\|_{C^1(k+[0,1]^2)}
$$
的固定倍。特别，取实 $z=\log s$，有
$$
       T_R(f)\big(\dot v_s-\dot{\log b_Y(s)}\,v_s\big)
                    = O_f\big(b_Y(s)(s/R)^\theta\big).               \tag{2}
$$

先取 $s$ 在 $[1/2,2]$ 内，$R\ge2$。在 $X$ 中应用[同一振幅 (1)–(2)](power.md)，取半径 $s/R$。因为 $X_{[s/R]}=Y_{[s]}$，得到 (1) 实轴上对应的幂误差。平移后在每枚单位窗上的常数相同，光滑分割后求和即允许所述窗范数。取一枚固定正概率窗 $\psi$，令
$$
     B_R(z)=
     \frac{\langle\xi_X(\psi),T_R(\psi)v_{e^z}\rangle}
                                  {\|\xi_X(\psi)\|^2}.
$$
抽象内积在右槽线性。由[解析谱投影](../ground/power.md)，在零的固定小复盘中，$|B_R|\le C R^\beta$，$\beta<3/4$ 为磁滑动幂上端。实直径上 $B_R-b_Y(e^z)=O(R^{-\zeta})$。故 $B_{2R}-B_R$ 在小盘上界 $C R^\beta$，实直径上界 $C R^{-\zeta}$。

取同心更小盘，使上下半盘中原半圆弧的调和测度小于 $\zeta/(2(\zeta+\beta))$，由半盘在直径中段的边界连续性可取。对模的对数用两常数定理，得更小盘上一致 $C R^{-\zeta/2}$。二幂求和给出 $b_Y(e^z)$ 的全纯延拓，复盘上有一致界。缩盘后由实中心一致正下盖可使模也有一致正下盖。再对 (1) 的差作相同两常数论证，先配任意二次单位向量，常数对该向量一致。因实轴值相同，延拓与二幂起点无关。缩盘一次再用 Cauchy 即得各阶导数。

任给 $s_0>0$，在 $Y_{[s_0]}$ 中应用零中心的结论，利用
$$
   b_Y(s_0s)=\frac{b_{Y_{[s_0]}}(s)}{g_Y(s_0)},\qquad
   T^Y_R(f)=\frac{T^{Y_{[s_0]}}_{R/s_0}(f)}{g_Y(s_0)} .
$$
实轴取向一致，复邻域在重叠处相同。$R/s_0$ 在有界正紧段时仅用二次上盖。这证明 (1)，(2) 随即得出。无须先取到轨道上的固定点。

## 对二次位置型域的低频估计

用 $B=B_{Y,1}$，$A=A_Y$，$\partial_i$ 表示平移导数。对任一 $u\in\operatorname{Dom}\sqrt B$、$R\ge2$，
$$
 \boxed{\quad
       \|T_R(f) A^{1/2}u\|
          \le \frac{C_f\sqrt{\log R}}{R g_Y(R)}\,\|B^{1/2}u\| .
       \quad}                                                       \tag{3}
$$
这里 $C_f$ 可取 $C(\|f\|_1+\|f\|_2)$。把 $D u$ 移入[单点能量表示](../review-heat/gap.md#二次权的真面单位)，所得 $L^2_y(\mathcal H_0)$ 向量为 $F$。有 $\int(1+|y|^2)\|F(y)\|^2d^2y=\|B^{1/2}u\|^2$。因 $D$ 交织平移，左端是 $g_Y(R)^{-1}\|f_R*F\|_2$，平移约定反向时反射卷积窗。在 $|y|\le R$ 的 $F$ 一次范数至多 $C\sqrt{\log R}\|B^{1/2}u\|$，外部二次范数至多 $R^{-1}\|B^{1/2}u\|$。以 $\|f_R\|_2=R^{-1}\|f\|_2$ 及 $\|f_R\|_1=\|f\|_1$ 分别作 Young 上盖。

由[半阶以上 (1)](../ground/half.md)，$A v_1\in\operatorname{Dom}\sqrt B$。对 $v_1,A v_1$ 各用一次 (3)，再按物理能量插值，可得
$$
           \|T_R(f) A v_1\|\le C_f\sqrt{\log R}/(R g_Y(R)).
$$
t16v [法向二阶图 (1)](../../20261211-tangent-uniqueness/shell/stationary/normal.md) 另由标记分割对有界紧支面窗去掉这份根号对数。因此以 $a_s=\langle v_s,s A v_s\rangle$、$k_s=(s A-a_s)v_s$ 记，有
$$
 \boxed{\quad
       T_R(f)(\dot v_s+k_s)
          =\big(\dot b_Y(s)-a_s b_Y(s)\big)\xi_X(f)
                        + O_f(b_Y(s)(s/R)^\theta).
       \quad}                                                       \tag{4}
$$
必要时缩小 $\theta<1-\beta$，长度按 $s$ 换元。含 $A v_s$ 的低频上盖也能在各阶半径导数下保留任一小幂损失。方法是用 [共同图解析性](../../20261211-scale-rigidity/lacunary/frequency.md#共同图与变分式) 给粗复盘界，再在半盘中把弧的调和测度取得任意小。

## 与射线判据的关系

$\dot v_s+k_s$ 正是单位取向物理射线的一阶误差。在每条射线上它应当为零，从而
$$
          \dot{\log b_Y(s)}=a_s=\tfrac12(\lambda_s+\dot\lambda_s).
                                                                    \tag{5}
$$
这给出不含 $A v_s$ 极限的标量必要条件。反向 (5) 只消除了该向量在零动量首项上的投影。它并不直接给零向量或单频性。
