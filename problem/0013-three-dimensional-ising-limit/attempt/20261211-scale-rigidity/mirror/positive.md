# 真实应力在双镜正锥中的方向

沿用[应力首项 (1)–(4)](stress.md)、[四颜色正性](quadrant.md)、[有向响应](shear.md)和 t16w [平移 Ward (5)][ward]及其候选前提。坐标沿三条正交轴。应力按 $\partial_i\langle T_{ij}(x)\prod X(y_k)\rangle=-\sum_k \delta(x-y_k)\partial_{y_k^j}\langle\prod X(y_k)\rangle$ 的单位。$Z_{ab}$ 取[四颜色稿](quadrant.md)的约定，特别 $Z_{11}$ 含额外负号。

## 结论

<!-- dag
id: mirror-positive-stress
claim: 在三维临界磁实际切线上，真实应力交叉分量 T12 及应力外响应 ℓ12 同时在双镜的四颜色正方向上。对任何非负开象限磁窗的颜色单项式，两者的配对非负。由此在非共线应力与双磁点几何中，按两条位置向量分解的两个对角系数非正，交叉系数非负，迹项不限。双磁点的外响应为负的两个坐标差的积乘正径向函数，在半径 r 处可比于 r K(r)。
use: [mirror-critical-rank, quadrant.md, shear.md#正性与双点检出, ../../20261211-conformal-locality/stress/contact.md#归一化改进与分布的符号]
-->

设 $P$ 是正开象限 $x_1,x_2>0$ 的非负光滑磁窗上任意 $Z$ 颜色的单项式，支撑避开原点。记 $\ell_{12}$ 为[应力首项 (1)](stress.md#结论)的 $\ell_X$ 预合成 $\xi$ 字符投影，内球中心取零。则候选
$$
        \boxed{\qquad
           \langle T_{12}(0) P\rangle\ge0,\qquad
                        \ell_{12}(P)\ge0 .
              \qquad}                                               \tag{1}
$$
允许分离点值。若磁点轨道间有碰撞，只在所需混合核于各展开项均分离时使用点值。关于第三镜和换轴的群平均只重排窗和颜色，前两镜与翻号只筛掉不合要求的整项。

## 先取得共同符号

先在原点内半径 $r$ 球选 $Z$ 单项式的 $\xi$ 投影 $F_r$，外半径 $R$ 外选同类 $G_R$，按各自尺度的磁单位，二次范数一致有界，并有
$$
       |\ell_{12}(F_r)|\ge c r^3,\qquad
                  |\langle T_{12}(0) G_R\rangle|\ge c R^{-3}.
                                                                     \tag{2}
$$
说明选取的一致性。对第二式，用[应力方向 (2)](stress.md#每层都有一条已知方向)，原点 $R/2$ 代表在 $4R$ 外的投影有对应下盖，使用中间固定宽报告壳及[有限磁测试](infinity.md)，再按[拆窗方法](shear.md#选准端点外端先固定为正单项式)。对第一式，$\ell_{12}$ 在 $B_r$ 内的二次对偶范数至多 $C r^3$，且在 $B_{r/4}$ 上至少 $c r^3$，由 $\ell_X(w_{r/8})=1$。在 $B_r$ 上取对偶代表。它可读自半径 $r/2$ 外的资料而仍代表在 $B_{r/3}$ 内的泛函，具体用 $\ell_X(F)=\ell_X(Q_{r/2}F)$ 后把原对偶代表条件到 $r/2$ 外即可，后式由[首项唯一性](stress.md#用已知应力控制第一项)。可将诸半径再隔开固定倍，反向同样用报告检出。这些论证也允许切线随序列变化。

由[四颜色正性](quadrant.md)，$\mathbb E[F_r P]\ge0$。取 $r\downarrow0$ 的一条子列，使 $\ell_{12}(F_r)$ 符号固定为 $\sigma$。用[应力首项 (1)](stress.md#结论)除以其模，余项消失，得 $\sigma\langle T_{12} P\rangle\ge0$。故 (2) 第二式中可取的 $G_R$ 也满足 $\sigma\langle T_{12} G_R\rangle>0$。再从 $\mathbb E[P G_R]\ge0$ 送 $R\to\infty$，得 $\sigma\ell_{12}(P)\ge0$。下节用平移 Ward 公式决定 $\sigma=+1$，不需预先假设首项符号。

## 平面读数和二点核

<!-- dag
id: mirror-plane-ward
claim: 在双镜坐标中，把磁对插在第一轴正侧，折叠成第一轴的差与和。在第一轴零平面的 T12 通量上作第二坐标差的有界奇测试，严格得到 K 的一维导数。再按第二轴折叠，K 的整条平行线密度恰为两份非负区间核的混合，质量由一维 K 积分固定。
use: [mirror-critical-rank, quadrant.md, ../../20261211-conformal-locality/stress/contact.md#归一化改进与分布的符号]
-->

取 $a,b>0$ 且 $a\ne b$，$L\in\mathbb R$。记
$$
 \begin{gathered}
 x=(0,0,t),\qquad Y=(a,u,0),\qquad Z=(b,v,L),\\
 P(u,v,t)=\langle T_{12}(x) Z_{10}(Y) Z_{01}(Z)\rangle,\quad
 Q(u,v,t)=\langle T_{12}(x) Z_{11}(Y) Z_{00}(Z)\rangle,\\
                 K_*(s)=K_X\!\left(\sqrt{(a+b)^2+L^2+s^2}\right).
 \end{gathered}
$$
颜色反射在 $x_1=x_2=0$ 两平面上取，$x$ 在交线上。此处 $P$ 专指这个核。对任意光滑有界奇函数 $\varphi$，$\varphi'$ 紧支，
$$
 \boxed{\begin{aligned}
  \int_{\mathbb R} K_*(s)\varphi'(s)\,ds
       =4\!\int_{\substack{u,v>0\\t\in\mathbb R}}\!
           \left[P(u,v,t)\!\int_{u-v}^{u+v}\varphi'(s)\,ds
                 +Q(u,v,t)\!\int_{v-u}^{v+u}\varphi'(s)\,ds\right]
                                                 du\,dv\,dt .
 \end{aligned}}                                                     \tag{3}
$$
两条区间分别以 $u$ 和 $v$ 为中心、半宽为 $v$ 和 $u$。由正偶测试，(3) 亦固定了符号。右边的 $P,Q$ 都满足乘 $\sigma$ 后非负，若取 $\varphi'\ge0$ 非零，左边严格为正，故 $\sigma=+1$。于是以两条区间和它们关于零的镜像分别作等权平均，所得非负混合正给 $K_*(s)\,ds$。用非负偶导数单调增至一，得
$$
             8\int_{u,v>0,\ t\in\mathbb R}(vP+uQ)\,du\,dv\,dt
                              =\int_{\mathbb R}K_*(s)\,ds<\infty .   \tag{4}
$$
末个有限性用 $2\alpha>1$。没有在折叠前就把无界的线性权当作绝对可积。

证明。$D_1=1-\theta_1$，$S_1=1+\theta_1$，作用于位置。置
$$
                 A(u,v,t)=\langle T_{12}(x)
                      D_1 X(Y)\, S_1 X(Z)\rangle .
$$
对固定 $s=v-u$ 先把第二坐标平移 $-u$，应力在零平面上的坐标变成 $(-u,t)$。对第一坐标正半空间用常速 $e_2$，跨零平面从零升到一，大半球外截断。两磁点在同侧时总平移导数为零，异侧时只留正侧那枚。两份异侧展开一正一负，因位置导数相反而相加。按[平移 Ward (5)][ward]，
$$
             \int_{\mathbb R^2} A(u,u+s,t)\,du\,dt=-2K_*'(s).
                                                                     \tag{5}
$$
半球远端应变积分消失，由远处应力壳的 $O(R^{-3})$、应变 $O(R^{-1})$ 及固定局部磁矩。零平面极限和去磁窗可用正距壳界。

对有界 $\varphi$ 可乘 $\varphi(s)$ 绝对积分。给出三变量尾的细节。固定 $a,b,L$ 时三个点互距有正下界，记三点直径在二幂尺度 $R$。若各距可比于 $R$，壳上界给 $C R^{-3}g(R)^2$，三变量体积 $O(R^3)$。若两磁点相距 $l\ll R$，壳界为 $C R^{-3}g(l)^2$，体积 $O(R^2 l)$。若应力与一枚磁点相距 $l\ll R$，先以 $l$ 尺度小壳组合成磁奇读数，再用[单磁混合][mag]到远端，得到 $C l^{-3} g(R)^2$，体积 $O(l^2 R)$。这里 $l$ 有固定正下界，近端付 $l^{-3}g(l)$、远端付 $g(R)$，奇传递省 $g(R)/g(l)$。这些二幂和因 $2\alpha>1$ 收敛，镜像展开不改变估计。

当 $u,v>0$，$A(\varepsilon u,\eta v,t)=4(\eta P-\varepsilon Q)$，$\varepsilon,\eta\in\{\pm1\}$，由两张镜的字符定义和 $T_{12}$ 镜奇。故 $\varphi(v-u) A$ 的四项和为
$$
          8 P[\varphi(v-u)+\varphi(v+u)]
          +8 Q[\varphi(u-v)+\varphi(u+v)] .
$$
与 (5) 比较并对 $s$ 分部即得 (3)，从而完成 (1) 的证明。

## 几何后果

第一，对任意不共线的 $0,y,z$，反射协变给唯一分解
$$
    \langle T_{ij}(0)X(y)X(z)\rangle
           =d\,\delta_{ij}-A y_i y_j-B z_i z_j
                                   +C(y_i z_j+z_i y_j).
$$
有 $A,B,C\ge0$。确实先令 $z$ 沿第三轴，$y_1,y_2>0$，用 $Z_{11} Z_{00}$，即给 $A\ge0$。交换得 $B\ge0$。再选 $y=(u,0,w), z=(0,v,w')$，$u,v>0$，总可实现任意非共线 Gram 数据。此时用 $Z_{10} Z_{01}$ 即给 $C\ge0$。坐标镜边界由分离连续性得到。这里还没有证明 $C^2\le AB$ 或任何迹约束。

第二，对双磁点的无穷远读数，
$$
          \ell_{12}(X(y)X(z))=-(y-z)_1(y-z)_2 f_X(|y-z|),\qquad
                c r K_X(r)\le f_X(r)\le C r K_X(r).                \tag{6}
$$
先由[有向稿平移与张量步骤](shear.md#平移与张量性质)，$\ell_{12}$ 有三次增长且相容，故平移不变、为极自旋二的一枚分量。分离点用局部小壳代换。由 (1) 及[同稿的正性与双点检出](shear.md#正性与双点检出)，有 (6) 的形式、严格正性及 $r f_X(r)$ 非减。该证明所需带同位模长插入的 Cauchy，可将 $G_R$ 的格面锥消息作外端，除以 $\langle T_{12}G_R\rangle$。固定内读数上由[应力首项](stress.md#结论)收敛至 $\ell_{12}$，二次项的界由内端一次绝对矩和独立轨道的二次上盖支付，如[有向稿 (6)](shear.md#正性与双点检出)。并未仅从单项式非负推断该 Cauchy 式。

上盖由 $r$ 单位的壳代表和 $\ell_{12}$ 对偶上盖直接得到。若下盖失败，换到 $r$ 单位并相应归一响应，即读 $F(X(r\,\cdot)/g(r))$ 后除 $r^3$。这些响应有共同三次上界和固定磁单项式的非零检出，后者见 (2) 的有限表。按[有向稿的响应紧化](shear.md#取得无穷远响应)再取极限，非零性、(1) 及其同位 Cauchy 保持。双磁核用固定小壳和分离导数上盖传递，亦可先测光滑窗。若归一后 $f_X(1)$ 趋零，则由 $r f_X(r)$ 非减，整个较小开区间的极限双磁核为零，矛盾于极限响应的同一双点检出。于是下盖一致。这个结论并没有断言 $f_X(r)/(rK_X(r))$ 是常数。

[ward]: ../../20261211-conformal-locality/stress/contact.md#归一化改进与分布的符号
[mag]: ../../20261211-tangent-uniqueness/higher/signed.md
