# 一枚正方形窗的单半面判据

**条件定理。** 采用[逐槽稿 (1)–(5)](velocity.md)、[单环上盖 (2)](annulus.md)、t13s [格片条件比较](../../20261211-tangent-uniqueness/fk/subplane.md)、[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)及下文所引候选输入。固定任意实际切线 $X$，$\xi$ 为面磁迹，$\mathcal H(E)=L^2(\xi_E)$ 表开片 $E$ 内磁迹的全部二次读数，$\mathcal M$ 表整面磁窗的闭线性张成。记
$$
                Q=(0,1)^2,\qquad H=\{x_1>0\},\qquad
                           Z=V({\bf1}_Q).
$$
则以下各项等价。

1. $X$ 有某维数的尺度律。
2. $Z\in\mathcal H(H)$。
3. $Z\in\mathcal H(H)+\mathcal M$，此处按代数和，不取闭包。
4. $Z$ 有[负半面多项式稿 (1)](outer.md)所给的有限次表示，系数可为任意正半面二次读数。

因此 $N({\bf1}_Q)=(I-\Pi_{\mathcal M})Z$ 的半面可测性亦与第一项等价。将其用于每条实际切线，再接 07 的[固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)，得到完整 C 的条件判据。单边可测性本身待证。

## 一个方向的平移已经足够

对有界紧支面窗允许直接使用逐槽稿。若在固定紧集上由有界窗逐点几乎处处逼近且有共同上盖，则 $V$ 的像在二次空间收敛。先只留有限枚二幂环，单环第一条上盖给出这一点，再用小环和大环的可和一致上盖。因此可将 $V$ 与方片窗的光滑平移平均交换，或按逐槽稿 (1) 与磁窗多项式配对验证。

假设第二项。令 $\phi$ 为支在原点半径一圆盘内的非负光滑径向概率窗，$\phi_h(x)=h^{-2}\phi(x/h)$，$0<h<1$，写 $T_i$ 为向 $e_i$ 平移面读数的酉算子。分布公式
$$
       \partial_1\partial_2{\bf1}_Q
             =(\delta_0-\delta_1)\otimes(\delta_0-\delta_1)
$$
给出
$$
         (1-T_1)(1-T_2)V(\phi_h)
              =\int \partial_1\partial_2\phi_h(z)\, T_z Z\,d^2z
                       \ \in\ \mathcal H(\{x_1>-h\}).               \tag{1}
$$
这里 $T_z$ 表任意向量平移。右端已是一个半面读数。该闭子空间对 $T_1,T_2$ 的所有非负整数次幂不变。若 $Y$ 均值零，$(1-T_i)Y$ 属于此子空间，则 $Y$ 也属于其中。事实上
$$
   \sum_{j=0}^{n-1}\left(1-\frac jn\right)T_i^j(1-T_i)Y
                    =Y-\frac1n\sum_{j=1}^n T_i^j Y\longrightarrow Y
$$
于二次空间，因单方向平移混合。混合对局部有界读数来自相对混合，随后用稠密性。应用两次得到 $V(\phi_h)\in\mathcal H(\{x_1>-h\})$。由径向窗和旋转协变性，它还分别属于另三个半面 $x_1<h,\ x_2>-h,\ x_2<h$ 的读数空间。

## 无界半面的交

证明此时
$$
                          V(\phi_h)\in\mathcal H((-2h,2h)^2).       \tag{2}
$$
不能无条件把两张重叠记录的公共信息换为它们交叠区的信息。下面用的是格片条件比较中的双向相对密度，以及给出任意共同区域后仍成立的远尾估计。

取三个内点互不交的面区 $A,B,C$，均为有限矩形组合，允许无界及边界相接。若 $A$ 有界，且 $A,B$ 间有正距，则
$$
               \mathcal H(A\cup C)\cap\mathcal H(B\cup C)
                      =\mathcal H(C).                              \tag{3}
$$
整页取并和差时均可忽略边界直线，因面磁二点局部可积，切掉其任意薄邻带后各紧支磁窗二次逼近不变。由[格片稿两项条件比较](../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)，给定 $C$ 后，$A,B$ 的条件联合律相对于条件边际乘积的密度有严格正下界。可将 $A$ 分成有限多个直径小于间距的片，给出前面各片后逐次使用。若一枚读数既写成 $A,C$ 的函数又写成 $B,C$ 的函数，二者几乎处处相等，于是按条件乘积也几乎处处相等，故条件于 $C$ 已经是常数。这就给 (3)。

现从保留区 $E=\mathbb R^2$ 开始。设一枚读数 $Y$ 既属于 $\mathcal H(E)$ 又属于 $\mathcal H(H')$，$H'$ 是上节四半面中的一枚。把 $E$ 中**有界、距 $H'$ 有正距**的一片 $A$ 去掉，取 $C=E\setminus A$，$B=H'\setminus E$，则 $H'\subset B\cup C$，由 (3) 仍有 $Y\in\mathcal H(C)$。在固定大方片 $Q_R=(-R,R)^2$ 中，依次去掉仍保留的 $x_1<-2h,\ x_1>2h,\ x_2<-2h,\ x_2>2h$ 部分，各自到相应半面至少为 $h$。所以 $Y=V(\phi_h)$ 满足
$$
               Y\in\mathcal H(C_0\cup Q_R^c),
                        \qquad C_0=(-2h,2h)^2 .
$$
给出 $C_0$ 后，任一有界的固定紧支面读数 $J$ 再给出 $Q_R^c$，预测的改变量的上确界至多 $C_J R^{-\alpha}$，仍由条件相对密度，已知部分作为共同记录保留。先对 $J$ 支在 $C_0$ 及其补域内的有限乘积使用，继而用二次收缩和稠密性。于是 $E[YJ]=E[Y E(J\mid\xi_{C_0})]$，得到 (2)。

用 (2) 代入[逐槽稿 (5)](velocity.md)，第二项推出第一项。反向由 $V=\Delta\xi$ 立刻得第二项。至此没有使用强源或动量解析。

## 全局线性窗不能补上缺失的一侧

证明第三项推出第二项。另用[面积压强 (2)–(4)](pressure.md)、[沿源稿 (3)](virial.md)、[正源稿 (4)](profile.md)和[磁面谱 (2)](spectrum.md)。设 $Z=G+\xi(u)$，$G\in\mathcal H(H)$，$u$ 为实际方差范数完备化的窗。下面证明 $\xi(u)\in\mathcal H(H)$。

先说明完备化中的支撑。$u$ 是温和分布，$\widehat u\in L^2(c(p)d^2p)$，$c(p)\asymp |p|^{-2}g(1/|p|)^2$。光滑紧支截断 $\chi_R(x)=\chi(x/R)$ 的乘法在此空间一致有界。事实上
$$
        \int R^2|\widehat\chi(R(p-q))|\,c(p)\,d^2p
                                      \ \le C_\chi c(q).
$$
对 $p$ 在 $q$ 周围的任意圆盘取平均，半径小于 $|q|/2$ 时直接用可比性，较大时把圆盘置于同阶原点圆盘，按滑动幂取径向积分。所用的原点奇性幂至多 $2-2\alpha<2$，且 $c$ 径向非增至常数倍。由 $\widehat\chi$ 迅降求和给上式，再用 Jensen 得乘法有界。若 $\chi$ 在原点附近恒一，则 $\chi_R u\to u$，先对光滑紧支窗，再由稠密性。若 $u$ 的分布支在闭正半面内，将其先向内平移 $2\epsilon$ 再作 $\epsilon$ 磨光，最后大圆盘截断，即可由完全支在 $H$ 内的光滑窗逼近。平移和磨光在方差空间的收敛由 Fourier 表示直接给出。

令 $\rho_\epsilon$ 为非负光滑概率窗，支在半径 $\epsilon$ 圆盘。平移平均给
$$
          V({\bf1}_Q*\rho_\epsilon)
                 =G_\epsilon+\xi(u*\rho_\epsilon),
               \qquad G_\epsilon\in\mathcal H(\{x_1>-\epsilon\}).
$$
固定任意非负光滑紧支 $h$ 支在 $x_1<-\epsilon$。在 $t h$ 强倾斜下，左边均值随 $t>0$ 一致有界，由[正源逐圈式 (4)](profile.md)求和，因两支撑有固定正距。$G_\epsilon$ 也如此，由两区的相对密度上盖。故 $\xi(u*\rho_\epsilon)$ 的倾斜均值有界。取一枚 $\chi\in C_c^\infty$ 在 $\operatorname{supp}h$ 邻域恒一。以 $u*\rho_\epsilon$ 的大圆盘截断逼近，再乘 $1-\chi$，由上段乘法有界性知这一部分的读数只用远离 $h$ 的面资料。它的倾斜均值也一致有界。于是
$$
                \sup_{t\ge0}
              |E_{th}\xi(\chi (u*\rho_\epsilon))|<\infty .
$$
按[沿源稿 (3)](virial.md)乘 $t/a_X(t)$ 取强度子列，得到 $\int (u*\rho_\epsilon)\varphi'(h)=0$。正轴上 $\varphi'>0$，而 $u*\rho_\epsilon$ 光滑，故其在 $x_1<-\epsilon$ 上恒零。由任意 $\epsilon\downarrow0$ 得 $u$ 的分布支在闭正半面内。以上逼近即给 $\xi(u)\in\mathcal H(H)$。第一项显然推出第三项。最后的第四项在[负半面稿](outer.md)证明。
