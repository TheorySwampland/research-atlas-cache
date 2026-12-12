# 镜面两侧的有号扰动排除热核零斜率

沿用[频带稿](band.md)和[径向热核稿](direction.md)的记号。原格热响应为 $A(x)=L(\sigma_0\sigma_x)$，$A(0)=0$，$A_*(R)=q_R/p_R$。取任一发散半径列，沿子列记

$$
         \frac{A(x)}{A_*(R)}\longrightarrow a(v)
               \qquad(x/R\to v\ne0).
$$

按[热矩传递](../comparison/angular-heat.md)和[复扇区](direction.md)，极限径向，作为半径函数实解析，且在各分离紧集上取极限一致。本文证明

$$
                 \boxed{\quad a'(r)>0 \qquad (0<r<\infty).\quad}     \tag{1}
$$

这指所有实际热核切线，不预设磁场已有尺度律。特别地，固定 $r=1$ 时下界在全部切线上统一。原格一步比较见[差分稿](step.md)。

## 镜面对和任意域场

用 $\theta$ 表过原点的坐标站镜，法向 $e=e_1$，取有限镜面对称自由宿主。开正半空间内写

$$
           S_z=(\sigma_z+\sigma_{\theta z})/2,\qquad
           T_z=(\sigma_z-\sigma_{\theta z})/2 .
$$

在镜面自身只用 $S=\sigma$。令 $D$ 为 $T$ 非零的站集。允许给权重乘上

$$
                   \exp\left(\sum_z j_z\sigma_z\sigma_{\theta z}\right)
                                                                    \tag{2}
$$

其中 $j_z$ 任意实数。因为 $\sigma_z\sigma_{\theta z}=1-2\mathbf1_{z\in D}$，这只是域标上的单站场。给定 $D$ 后两域分别为无场铁磁 Ising，条件独立。由[折叠稿](../../fold/vector.md)的配分超模性，$D$ 满足 FKG 格条件，(2) 不改变此条件。故给定任意 $j$，正侧任意 $x,y$ 与镜上任意 $b,c$ 都满足

$$
                    \operatorname{Cov}_j(T_xT_y,S_bS_c)\le0 .       \tag{3}
$$

确实，前者的条件均值为 $D$ 上的双倍耦合二点，在缺站时取零，因此随 $D$ 增加。后者为补域上的二点，随 $D$ 减少。这里的下标 $j$ 表示实际加入 (2) 而后归一，对原图加负的跨镜键也合法，因为论证只在折叠的两域内使用铁磁性。

令 $B$ 是任意有限实线性组合 $\sum c_z\sigma_z\sigma_{\theta z}$，令 $F$ 为 $T_xT_y$ 的任意正倍数。对 (3) 先自由耗尽，取 $j_z=t c_z$，任意固定 $t\in\mathbb R$。再取 $b=M e_2,\ c=-M e_2$，除以零场 $\operatorname{Cov}_0(\varepsilon_0,\sigma_b\sigma_c)$，乘 $E_0(e^{tB})^2$，令 $M\to\infty$ 得

$$
   L(F e^{tB}) E_0 e^{tB}-E_0(F e^{tB}) L(e^{tB})\le0 .             \tag{4}
$$

这里外端虽然是两枚站点，也能读出同一热系数。将 $\sigma_b\sigma_c$ 投影到两枚互不相交的固定比例 $M$ 缓冲面，范数至多 $C q_M$，由[热秩一 (1)](../../../20261211-tangent-uniqueness/thermal/rank.md)控制误差。分母由[热分离](../../../20261211-tangent-uniqueness/thermal/separation.md)至少为 $c q_M p_M$，故对任意固定内读数的比值趋于 $L$。式 (4) 只在未加场的原格使用热秩一。

在 $t=0$ 时 $L(T_xT_y)=(A(x-y)-A(x-\theta y))/2\le0$。也可用过半整数的坐标键镜，跨镜原键在两半图折合后只贡献域标单站场；外端改成距镜最近一层上的 $S_b S_c$，展开为四个正磁对，每一对有同一投影估计及分母下界。故沿任一非负坐标增加时原格 $A$ 非减。仅用站镜的两格步长已足以得到极限 $a$ 非减。

## 反设与固定尺度的读数

若某半径处导数为零，通过换用该半径乘 $R$ 的半径列，重新取子列，可设 $a'(1)=0$。非减及实解析性给 $a''(1)=0$，于是

$$
                      |a'(r)|\le C|r-1|^2\quad (|r-1|\le1/4).
                                                                    \tag{5}
$$

取 $R$ 为整数，允许将原列取整再选取 $A_*$ 单位的比例子列。事实上也可一直用原列的 $A_*(R)$，将格点坐标取整，(5) 不受固定比例影响。记 $U_z=\sigma_z/g_R$，$\mathsf T_z=(U_z-U_{\theta z})/2$，$\Lambda_R=p_R L$。对固定 $0<h<1/8$ 取 $x=\lfloor hR\rfloor e$，$y=R e$，令

$$
                       F_h=\mathsf T_x\mathsf T_y/h .
$$

沿本列有

$$
       \Lambda_R(F_h)\longrightarrow
           \frac{a(1-h)-a(1+h)}{2h},\qquad
                     c\le E_0 F_h\le C .                            \tag{6}
$$

后一项对于每个固定 $h$ 在充分大 $R$ 成立，常数不依赖 $h$。原二点的轴向序列 $q_n$ 非增且凸，$q_{K R}\le q_R/2$ 对充分大固定 $K$ 成立。比较区间 $[R-\lfloor hR\rfloor,R]$ 和 $[R,KR]$ 的割线得下界，反向用 $[R/2,3R/4]$ 上的斜率及固定比例比较。分母用 $2h q_R$。

固定小的 $\epsilon>0$，取非负光滑概率窗 $b$，支撑在 $\epsilon<|v-e|<2\epsilon$。置

$$
       B_R=R^{-3}\sum_z b(z/R)B_z,\qquad B_z=U_z U_{\theta z} .
$$

这里 $B_R$ 与正场谱函数无关。$B_R$ 是 (2) 允许的一种方向。由 $A(x)\asymp A_*(|x|)$、二点固定比例比较及 Riemann 和，

$$
              \Lambda_R(B_R)\ge c,\qquad |E_0 B_R|\le C              \tag{7}
$$

在充分大 $R$ 时成立，常数可与 $\epsilon$ 无关。以下凡 $b$ 固定，都先令 $R\to\infty$ 再令 $h\downarrow0$，最后才取 $\epsilon$ 很小。

## 有号方向上的一致二阶界

设

$$
      D_{R,h}(t)=
        \Lambda_R(F_h e^{tB_R}) E_0 e^{tB_R}
                            -E_0(F_h e^{tB_R}) \Lambda_R(e^{tB_R}).
$$

由 (4)，$D_{R,h}(t)\le0$ 在实轴两侧同时成立。在依赖 $b$ 的固定小区间内有

$$
                      |D_{R,h}''(t)|\le C_b,                        \tag{8}
$$

与充分大的 $R$ 及 $h$ 无关。为证，先把 $\mathsf T_x/h$ 投到以零为中心、半宽为 $R/4$ 的格面。由[镜像奇投影](../../fold/vector.md)中仅用镜像奇性的版本，需要先在靠近镜面的两个小盒上保留近点磁臂。令 $m=\lfloor h R\rfloor\ge1$。先把 $\sigma_x$ 与 $\sigma_{\theta x}$ 分别投到各自半宽 $m/4$ 的镜像小盒面上，得到的镜像奇读数只看半径 $2m$，上确界至多 $C g_m$。再向 $R/4$ 面作镜像奇传递，给 $C g_m (m/R)g_R/g_m\le C h g_R$。$m$ 有界时第一步直接用一。只须 $h$ 小于固定阈值，以下一直如此。故 $\mathsf T_x/h$ 的投影上确界至多常数。

$y,\theta y$ 也可分别投到半宽 $c\epsilon R$ 的小盒边界，投影后 $\mathsf T_y$ 的上确界至多 $C_\epsilon$。这些投影全部与 $B_R$ 支撑分开。给定诸小盒的外部，最近邻性给条件独立。故在期望和 $\Lambda_R$ 中均可把 $F_h$ 换成一枚上确界有界的读数，后者因为与任一足够远的标准磁对配对不变。$\Lambda_R$ 对半径 $O(R)$ 盒内的函数有统一的一阶绝对矩上盖，由热秩一稿 (2) 即得。

余下只要 $E_0 e^{c_b |B_R|}\le C_b$。两个支撑小球位于 $e,-e$ 附近，取 $\epsilon$ 充分小，由[相对混合](../../../20261211-tangent-uniqueness/fk/mixing.md)将其联合律上盖于独立边际乘积的固定倍。在独立边际下，用 $C$ 表每边的归一自旋二点矩阵，$W$ 为对角权 $R^{-3} b(z/R)$。有 $\operatorname{Tr}(W C W C)\le C_b$，因为 $4d<3$，这里 $d<3/4$ 为滑动幂上端。由两边分别用 Wick 上盖，第 $2m$ 阶矩至多为 $((2m-1)!!)^2 C_b^m$。确实，每对配对的并是偶圈，长度 $2l$ 的圈给 $\operatorname{Tr}((W^{1/2} C W^{1/2})^{2l})\le C_b^l$。这给所需指数矩以及 (8)。

由 $D_{R,h}(0)=\Lambda_R(F_h)$、(5)、(6)，其绝对值在两重极限下为零。取正负两个方向的割线，用 (8) 后将步长送零，得到

$$
        \lim_{h\downarrow0}\limsup_R |D_{R,h}'(0)|=0.
$$

展开导数并用 (6)、(7) 后得到

$$
     \liminf_{h\downarrow0}\liminf_R \Lambda_R(F_h B_R)\ge c_*>0.    \tag{9}
$$

$c_*$ 不依赖于 $\epsilon$，因为 (8) 的常数只需在固定 $b$ 下送两个极限，最终正下界来自 (6)、(7)。

## 两枚磁点融合

对 $b(z/R)\ne0$ 的每个 $z$ 记 $K_{yz}=E_0 U_yU_z\le C\epsilon^{-2d}$。有一致等式

$$
      \Lambda_R(F_h B_z)=
       -K_{yz}\Lambda_R(\mathsf T_x\mathsf T_z/h)
                                      +O(\epsilon^\gamma)            \tag{10}
$$

某个 $\gamma>0$，常数不依赖于 $\epsilon,h$。确实，

$$
 \mathsf T_y B_z=\tfrac12
      [(U_y U_z-K_{yz})U_{\theta z}
             -(U_{\theta y}U_{\theta z}-K_{yz})U_z]-K_{yz}\mathsf T_z .
$$

对第一项把 $U_yU_z-K_{yz}$ 投到以 $y$ 为心、半宽 $cR$ 的格面，$c$ 是小的固定数，$\epsilon\ll c$。先在两端各用半宽 $|y-z|_\infty/8$ 的分开缓冲，所得中心化偶函数有上确界 $C q_{|y-z|_\infty}/q_R$。再传到 $cR$ 面用[偶混合](../../../20261211-tangent-uniqueness/thermal/even.md)及[严格热臂上盖](../../../20261211-tangent-uniqueness/thermal/wedge.md)，投影有上盖

$$
          C(q_{|y-z|_\infty}/q_R)P(|y-z|_\infty,R)
                                  \le C\epsilon^\gamma .
$$

另两项 $\mathsf T_x/h$ 与 $U_{\theta z}$ 在各自固定比例 $R$ 的分开缓冲后均有统一上界。条件独立及局部 $\Lambda_R$ 的一阶绝对矩上盖给出 (10) 的第一份费用。第二份在镜像下相同。这里全部外缓冲都是固定比例 $R$，故不产生额外的 $\epsilon$ 损失。

对 (10) 主项，固定 $h,\epsilon$ 先取极限，在 $z/R$ 的整个候选闭环内一致地有

$$
 \Lambda_R(\mathsf T_x\mathsf T_z/h)
   =\frac{a(|z/R-h e|)-a(|z/R+h e|)}{2h}+o(1).
$$

令 $h\downarrow0$，按 (5) 其绝对值的上极限至多 $C\epsilon^2$。故以 $R^{-3} b(z/R)$ 求和后

$$
          \limsup_{h\downarrow0}\limsup_R|\Lambda_R(F_h B_R)|
                  \le C(\epsilon^{2-2d}+\epsilon^\gamma).
$$

这与 (9) 矛盾，证明 (1)。由[共同复扇区上盖](direction.md)，任意热核切线序列有在正紧区间上连同导数收敛的子列。其极限仍为一条实际热核切线，由原格对角选取。因而 $a'(1)$ 在全部切线上有共同严格正下界。
