# 在每枚钉的固定最近邻再钉一站

Lacia，ising-05。固定题定原格。采用[加倍稿 (1)–(4)](double.md)、[钉点稿 (2)–(5)](pin.md)及其输入。另用 t13s [任意删图相对混合 (2)、(4)](../../20261211-tangent-uniqueness/fk/mixing.md)、[偶图样比较 (4)](../../20261211-tangent-uniqueness/fk/even.md)、[镜奇磁偶极 (1)–(2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)和[条件一格梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)。以下均为候选前提下的推导。本页将[同格距加伙伴](copy.md#同格距加伙伴)的发散位移换成**固定一格**。

## 判据

$g=g_R$，$g_R^2=E\sigma_0\sigma_{R e_1}$，$N_R=\lfloor1/g\rfloor$，$T_a=(\sigma_{a+e_3}-\sigma_{a-e_3})/2$。记 $P$ 是 $N_R$ 枚格面钉点，$P/R$ 落在[两个相向的任意小开锥](double.md#条件) $U_c$ 的某个固定紧子集内。互距至少 $\epsilon R\sqrt g$，$\epsilon>0$ 与紧集允许依赖序列。设
$$
 \begin{gathered}
    u=e_2,\qquad Q=P\cup(P+u),\\
    J_{P,A}(x,y)=\sum_{q\in P}|x-q|^2
                      E[T_xT_q\sigma_y\mid\sigma_A=+],\\
    D_R(P,A)=g^{-2}\big[J_{P,A}(0,R e_1)-J_{P,A}(R e_1,0)\big].
 \end{gathered}
$$
两次求和读**同一批根、同一批站、同一权重**，只把全正条件从 $P$ 加厚至 $Q$。在所列前提下，完整 Comparator C 等价于
$$
       \boxed{\quad
             \liminf_{R\to\infty}D_R(P,P)D_R(P,Q)\ge0
                          \quad\text{对每列上述 } P .
           \quad}                                                   \tag{1}
$$
第二项也可用 $D_R(Q,Q)$。未知 (1) 的符号。以下证明其充要性。

## 传递目标

取任意实际切线及经验测度收敛子列 $X,\ g\sum_{p\in P}\delta_{p/R}\Rightarrow f\,d^2z$，$f$ 是有界概率密度。令
$$
              c_0=1+G(u), \qquad \lambda=2/c_0>1,
                    \qquad G(p)=E\sigma_0\sigma_p .
$$
最近邻两站不全同号，故倍率严格大于一。将证明存在与原格局部图样有关的常数 $1/c_0\le\kappa\le1$，使
$$
                \boxed{\quad
  D_R(P,P)\to D_X(f),\qquad D_R(P,Q)\to(\kappa/\lambda)D_X(\lambda f).
                      \quad}                                        \tag{2}
$$
$D_X$ 是[加倍稿](double.md)两端的 $H$ 之差。首式由[分离钉点传递](pin.md#分离的全正钉点给正源)。第二式的两个系数来源不同。$\lambda$ 读普通成对的源，$\kappa$ 读本身被观测的那一对。

## 其它钉对的删图误差

固定两端 $x=0,y=R e_1$ 或交换后的位置，固定 $q\in P$。记 $\mathcal M_{xq}$ 为[镜根删除](../../20261211-conformal-locality/choice/magnetic/delete.md)的非负权，作用于自由删图 $D$ 的量，满足
$$
   \mathcal M_{xq}(E_D B)=E[T_x T_q B],
                   \qquad \mathcal M_{xq}(1)=E T_xT_q\le Cg^2/R^2
$$
对任意面上读数 $B$ 成立。可始终在逐个固定 $R$ 的有限对称盒上用恒等式，再取自由耗尽。格差上盖与下文的投影按耗尽后读取。给任一 $p\in P$ 置
$$
                   b_p(D)=G(u)-E_D\sigma_p\sigma_{p+u}\ge0 .
$$
删图不动格面站。对 $p\ne q$ 的误差有
$$
           \boxed{\quad
    \sum_{p\in P\setminus\{q\}}\mathcal M_{xq}(b_p)
                   \le C(g^2/R^2)g^{3(1-\beta)/2}=o(g^2/R^2)
                  \quad}                                           \tag{3}
$$
对根一致，$\beta<1$ 为滑动幂上端。

确实左边每项是
$$
            -\operatorname{Cov}(T_x T_q,\sigma_p\sigma_{p+u}).
$$
写 $r=\min(R,|p-q|)$。给 $x,q$ 分别留半径 $\delta R,\delta r$ 的盒，$\delta>0$ 小且固定，使二盒不交且各自离 $p$ 有至少 $\delta r$。由[条件一格梯度](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)，两枚反号腿可换成盒壁代表，上盖分别为 $Cg/R,Cg_r/r$。用[偶图样比较](../../20261211-tangent-uniqueness/fk/even.md)把 $\sigma_p\sigma_{p+u}$ 与这些代表分开，得到
$$
             \mathcal M_{xq}(b_p)\le
               C \frac gR\frac{g_r}r g_r^2
               \le C\frac{g^2}{R^2}g^2(R/r)^{1+3\beta}.
$$
$r/R\asymp a$ 的每档有至多 $Ca^2/g$ 枚点。对 $a\gtrsim\sqrt g$ 的二幂档求和，$g\sum_a a^{1-3\beta}\le Cg^{3(1-\beta)/2}$，用 $\beta>1/2$，证 (3)。没有要求给定的每个删图都与全格局部二点相近。

## 条件到分离小盒外

记
$$
 \begin{aligned}
      W_p&=(1+\sigma_p)(1+\sigma_{p+u})/c_0,\qquad
      L_p=1+(\sigma_p+\sigma_{p+u})/c_0,\\
      B_p&=(1+\sigma_p\sigma_{p+u})/c_0 .
 \end{aligned}
$$
$W=\prod_{p\in P} W_p$ 正比于全正条件指标。取 $h=\lfloor\delta R\sqrt g\rfloor$，$\delta$ 充分小，使 $P$ 的 $h$ 盒互隔，再给 $y$ 留一枚半径为固定小比例 $R$ 的盒。任一自由删图 $D$ 上给定这些盒的全部外部自旋，各盒内部独立。用横线记此条件均值。由任意删图的接线比较及偶图样上盖，
$$
 \begin{aligned}
   |\overline{\sigma_y}|&\le Cg,\qquad
   |\overline L_p-1|\le C g_h,\qquad
   |\overline W_q-\overline B_q|\le C g_h,\\
   \overline W_p-\overline L_p
             &=-b_p(D)/c_0+O(g_h^2).
 \end{aligned}                                                       \tag{4}
$$
这里给定外面的任意固定符号，偶函数的条件误差相对于 $D$ 自身的均值为 $O(g_h^2)$，因为两处小站与外壁的接线二点由完整图的 $Cg_h$ 上盖。$g_h\le C g^{1-\beta/2}$，故 $N_Rg_h^2=O(g^{1-\beta})=o(1)$。

$\overline L_p$ 一致接近一，尽管 $L_p$ 本身可以为负。由 (4)，$0\le\overline W_p/\overline L_p\le1+Cg_h^2$。将这些比值的乘积逐次换成一，得到
$$
 \left|\prod_{p\ne q}\overline W_p-\prod_{p\ne q}\overline L_p\right|
       \le C\left(N_R g_h^2+\sum_{p\ne q}b_p(D)\right)
                                           \prod_{p\ne q}\overline L_p .
$$
末项的 $D$ 均值为 $E_D\prod_{p\ne q} L_p\le C$。展开时每对里面至多取一枚磁点，单项式系数非负，按 GKS 上盖到完整图，[钉点行和 (3)](pin.md#分离的全正钉点给正源)和 Wick 的一致指数和仍适用，因为不同对间的距离只移动一格。

先在完整图做此操作，保留所有 $p$，此时 $b_p=0$。于是
$$
              E W=E\prod_{p\in P}L_p+o(1)
                                   \longrightarrow M_X(\lambda f).
                                                                    \tag{5}
$$
最后一项由[分离钉点展开](pin.md#分离的全正钉点给正源)，每枚入选的普通标签有两种位置、系数各 $1/c_0$。再在 $D$ 上保留一枚根对 $q$，用 (4) 将 $\overline W_q$ 换成 $\overline B_q$。$y$ 的条件磁化支付 $Cg$，于是
$$
 \left|E_D[\sigma_y W]-E_D\left[\sigma_y B_q\prod_{p\ne q} L_p\right]\right|
       \le Cg\left(g_h+N_Rg_h^2+\sum_{p\ne q}b_p(D)\right).
$$
应用 $\mathcal M_{xq}$ 及 (3) 得一致估计
$$
       E[T_x T_q\sigma_y W]
         = E\left[T_x T_q B_q\sigma_y\prod_{p\ne q}L_p\right]
                           +o(g^3/R^2).                             \tag{6}
$$
至此所有 $p\ne q$ 的成对磁化已改为单腿和。根自己的局部偶贡献没有丢弃。

## 根对的磁偶极

写 $F_q=T_q B_q$。它支撑半径固定，关于格面镜奇且整体翻号奇。以 $T_q$ 的偶极单位为一，按[镜奇磁首项 (1)–(2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)定义
$$
             \kappa=\lim_{n\to\infty}
                  \frac{E[F_0\sigma_{n e_3}]}{E[T_0\sigma_{n e_3}]} .
$$
分子分母的远端腿均可换成它与镜像的半差。由[反号根删除](../../20261211-conformal-locality/choice/magnetic/delete.md)，该商是 $E_D B_0=(1+E_D\sigma_0\sigma_u)/c_0$ 的正权平均，故 $1/c_0\le\kappa\le1$。

对 (6) 右边按 $L_p$ 展开。在任意固定阶的分离紧构形上，可以将 $F_q$ 换成 $\kappa T_q$，误差在通常磁腿各付 $g$、反号腿各付 $g/R$ 后为 $o(1)$。具体将 $T_x$ 与每枚普通点先投到各自的互隔小比例 $R$ 壳上，上盖分别为 $Cg/R,Cg$，再在 $q$ 处用镜奇首项的严格余项 $O(g/R^{1+\gamma})$。这些壳避开 $q$ 且相互分离。离开分离紧集时，逐边形式的删图上盖仍然有效，因 $B_q$ 是常数及偶磁积的非负和。对含 $\sigma_q\sigma_{q+u}$ 的项，可先在删图用 GKS 上盖到完整图，再用 Wick。两枚附加磁腿若互配付常数，若各与别的腿配则按如下方式控制。

更直接地，对于任意其余普通标签的乘积 $Z$，在删图上
$$
        E_D[B_q Z]\le c_0^{-1}
                \big(E Z+E[\sigma_q\sigma_{q+u}Z]\big)
$$
由 GKS。固定根 $q$ 后，对 $Z$ 的全部普通钉点求和，$y$ 仍须配到一个其余标签。若两枚根钉没有互配，且都配到其它普通钉点，各付 $O(g)$，再由 $y$ 支付 $O(g)$。若其中一枚配到 $y$，该对付 $O(g^2)$，另一枚仍付 $O(g)$。余下配对和一致有界。因此所有不互配的总费用至多 $C g^3 E T_x T_q$，比 (6) 的主尺度再小 $g^2$。余下互配及常数项的近带和指数尾均与[单钉传递](pin.md#分离的全正钉点给正源)相同。这给出了先固定阶和分离带、再去掉二者时所需的一致上盖。

于是 (6) 右边可在归一化求和后以 $\kappa T_q$ 替换 $F_q$。显式根 $q$ 仍按密度 $f$ 积分，其余各标签按 $\lambda f$ 积分。结合 (5)，
$$
          J_{P,Q}(x,y)/g^2\longrightarrow
                         (\kappa/\lambda) H_{\lambda f}(x/R,y/R) .
$$
$N_R=O(1/g)$ 和位置平方的 $O(R^2)$ 正好使 (6) 的总误差为 $o(g^2)$。证 (2)。若也读取所有新增站的根，交换两枚伙伴并将 $u$ 反射，$\kappa$ 不变，故 $D_R(Q,Q)$ 的极限乘二。

## 逻辑收尾

若 (1) 成立，[实现任一光滑概率密度](pin.md#每个光滑概率密度都能实现)及 (2) 使 $D_X(f)D_X(\lambda f)\ge0$。用[消失小盘 (5)](pin.md#将剩余质量集中在一枚小窗)在同一个位置补质量，原强度及 $\lambda$ 倍强度的补量都可消去，故总质量小于一的模板也成立。按[加倍稿 (2)–(4)](double.md#单盘的有界解析响应)，任何无尺度律切线都会违反这项符号。因而得 C。若 C 已成立，则 (2) 的两份极限对所有有界概率密度均为零，按紧性得 (1)。

**缺口。** (3) 估计的是其余钉对在该镜根删图下的局部二点损失总和。它没有决定两站间加权保留量的相对次序。每枚原钉旁只加一枚真实最近邻的 (1) 仍未证明。
