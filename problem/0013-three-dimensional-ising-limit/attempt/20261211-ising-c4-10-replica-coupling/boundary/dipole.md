# 法向与切向偶极的比较

沿用[远端标记](remote.md)、[两层配对](replica.md)的记号。对差场柱多项式 $G$ 置 $p=\mathcal L_-G/2$，$b=B(G)/2$。这是[主端复合式](../plane/compose.md)的约定。另用 t13s [镜奇磁偶极 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)。各输入为候选。

## 远端角导数

对面上单层柱多项式 $F=F(X)$，令
$$
            \mathcal D_a F=\eta\big(y_a\nabla_yF(X)\big),
                                  \qquad a=1,2 .
$$
有 $\mathcal D_a X(f)=\int y_a f(y)\,d^2y$。以 $\tau_t$ 表将读数内每枚窗的支撑沿 $e_a$ 平移 $t$，由标记的平移不变性得
$$
             \mathcal D_a(\tau_t F)=\mathcal D_a F+t\mathcal L_X F.
                                                                    \tag{1}
$$
这是面上远端磁荷的一阶矩。它还可以用一枚确实作用在体场上的远端角导数表示。

具体地，采用[远端标记稿](remote.md)中绕竖直轴对称的远窗 $\varphi_L$，底高 $\ge cL$。记
$$
    V_a(z)=z_3 e_a-z_a e_3,\qquad
    J_{a,L}=X\big(-V_a\cdot\nabla\varphi_L\big).
$$
有
$$
 \boxed{\quad \mathcal D_a F=\lim_{L\to\infty}
                        E[J_{a,L}F]/p_L(0).\quad}                   \tag{2}
$$
证明时先取互异面窗。由欧氏旋转不变性，微分 $F_L=X(\varphi_L)$ 所在的槽等于对其余槽微分取负。在面上 $V_a(y,0)=-y_a e_3$，所以[法向式 (5)](normal.md)给出
$$
            E[J_{a,L}F]
                         =E\int y_a\nabla_yF(X)N^{F_L}(dy).
$$
同稿的去碰撞证明适用，固定 $L$ 时左端有二次配对，右端多出的 $y_a$ 在固定支撑上有界。除以 $p_L(0)$，按[局部相对极限 (1)](remote.md)得 (2)。

$J_{a,L}$ 关于 $a$ 轴的坐标镜为奇，其一次范数至多 $C g(L)$，$p_L(0)\asymp g(L)^2/L$。故 $J_{a,L}/p_L(0)$ 对固定球内**任意体资料**的条件预测有统一上确界。证明是把内读数先取镜奇、翻号奇部，应用 t13s [镜奇磁偶极 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)首行再传到切线。具体地，对半径 $r$ 球内的读数，这给 $C r/g(r)$ 的上确界。体窗、面窗和体壳的联合有界连续柱函数先传格极限，按单调类延伸到全部可积读数。此处只用一致上界，未要求 (2) 对整个体资料先有唯一极限。

## 同一平面的三种方向

设 $H_z(D)=\sum_j f_j(z)H_j(D)$，$f_j$ 是面上光滑紧支窗，$H_j$ 是偶柱多项式。记 $\partial_a H_z$ 为对显式位置 $z$ 求导。设
$$
 \begin{aligned}
      T_a(H)&=-\mathcal D_a E_Y[S_z(\partial_a H_z)]
                        +\mathcal L_X E_Y[S_z(H_z+z_a\partial_a H_z)],\\
      T(H)&=T_1(H)+T_2(H),\qquad N(H)=\eta\pi(H_z(D)).
 \end{aligned}                                                      \tag{3}
$$
这里 $S_z$ 是 $S$ 对该位置的配对，$D=X-Y$。$T_a$ 是先给远端偶极减去 $z_a$ 倍的磁荷，再与 $\partial_a S(z)$ 配对的分布写法。乘 $z_a$ 时的乘积求导给了第二项中的 $H_z$。

法向也能用同一写法。取单层远端为 $F_L/p_L(0)$，用法向对称差 $(g(h)/h)(A_h^z-\theta A_h^z)$ 作为 $X$ 的导数，用独立副本作 $Y$ 的导数。保持 $H_z$ 只读真面。这时 $Y$ 的法向导数由独立性与反射消去，$X$ 的导数给出 (1) 中的标记积分所需的反号差，具体为
$$
  \lim_{L\to\infty}\lim_{h\downarrow0}
       \int \frac{g(h)}{h\,p_L(0)}
             E\big[(A_h^z-\theta A_h^z) F_L H_z(D)\big]\,d^2z
                    =N(H).                                        \tag{4}
$$
(4) 用[一次导数 (1)](normal.md)，$F_L$ 的上半空间条件协方差由固定壳替换。对所有非负 $H_z$，$N(H)$ 非负。

取奇柱多项式 $G$ 及其梯度 $H_z=\nabla_zG$。此时
$$
                    \boxed{\quad N(H)=p,\qquad T(H)=2p-b .\quad}    \tag{5}
$$
首式见[两层配对 (3)](replica.md)。对 (3) 第一项，$\partial_a$ 从密度转到 $X$ 时就是将差场中全部 $X$ 支撑平移的导数。$Y$ 的对应导数为零，因先对 $Y$ 求期望且它的面律平移不变。故由 (1) 此项即 $\mathcal L_X E_Y G=p$。第二项对 $a$ 求和是相反伸缩导数取负，即 $-b$。这里能将 $\mathcal L_+/2$ 换成 $\mathcal L_XE_Y$，因为 $S_z((2+z\cdot\partial_z)H_z)$ 在交换副本下不变。

所以[单向比值判据](../plane/ratio.md)中的充分估计就是在 $\mathcal V$ 的精确梯度上证明
$$
                 T(H)\ge -C_X N(H)\qquad(N(H)>0).                  \tag{6}
$$
该估计尚缺。若把 $\mathcal V$ 的精确梯度放宽成任意非负的 $H_z$，则 (6) 失效，见[分离反例](failure.md)。
