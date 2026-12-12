# 在原格一个固定站传递双法向差分

Lacia，`ising-c4-09/bias`。固定题定的三维立方最近邻临界自由态。以 [10 端原格四系数稿 (4)](../../20261211-ising-c4-10-replica-coupling/boundary/lattice.md)、[单端法向稿 (1)–(7)](../../20261211-ising-c4-10-replica-coupling/energy/normal.md)、t13s [镜奇首项 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)、[有号磁首项 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[远磁荷 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)、[面迹](../../20261211-tangent-uniqueness/fk/trace.md)及 t13t [反号单流删除 (1)](../../20261211-conformal-locality/choice/magnetic/delete.md)为候选输入。所需都是原格估计或磁迹固定窗的传递。这里的三角公式以**相乘**连接内外圈，读数只用原面格点，导数在法向各取一格。与 10 端的切向中心差分复合公式所用读数不同。

## 原格的四个泛函

$\sigma,\tau$ 为独立同律原格自旋，$D=\sigma-\tau,\ S=\sigma+\tau$，面站为 $x\in\mathbb Z^2\times\{0\}$。令
$$
   T_{x,k}^\sigma=\frac{\sigma_{x+k e_3}-\sigma_{x-k e_3}}2,
      \qquad T_x^\sigma=T_{x,1}^\sigma .
$$
$\ell$ 是普通磁荷，$\mathcal D$ 为法向镜奇磁首项的系数，按 $\ell\sigma_0=\mathcal D T_0^\sigma=1$ 标定。记 $\ell_1=\ell_\sigma E_\tau,\ \ell_2=\ell_\tau E_\sigma,\ \ell_+=\ell_1+\ell_2$。只在格点差表上取偶、实、有限支撑的光滑函数 $F$，$\partial_x$ 是对声明的实坐标求导。定义
$$
 \boxed{\begin{aligned}
   O(F)&=E F(D),&
   M(F)&=\ell_1[S_0 F(D)],\\
   N(F)&=\mathcal D_\sigma E_\tau[T_0^\sigma F(D)],&
   B(F)&=-\tfrac12\ell_+\left[
       \sum_x |x|^2 T_0^\sigma T_x^\sigma\,\partial_x F(D)\right].
 \end{aligned}}                                                     \tag{1}
$$
$O,M,N$ 都是正概率泛函。$M$ 用 $\ell_1=\ell_+/2$ 于交换偶读数，再用给出差表后和场二点非负。$N$ 的有限远端可用另一枚反号腿及单流删除。$B$ 只依赖所取的一阶导数表，可正可负。本文不在相同的格点值之间任意改导数。

取一列趋于实际磁切线 $X$ 的整数半径 $R\to\infty$，场单位为 $1/c_R$，其中 $c_R\asymp g_R=\sqrt{G(0,R e_1)}$。取支在固定开环 $r<|z|<L$ 内的若干实光滑紧支面窗 $h$，$0<r<L<\infty$。用余弦、偶多项式的实线性组合及乘积构成偶柱函数 $H$。更一般可用有限个复指数与多项式之积，再取实偶部。用
$$
              D_R(h)=\frac1{R^2 c_R}\sum_x h(x/R)D_x
$$
代换每一枚窗得 $H_R$。写 $X,Y$ 为独立同律真面迹，$D_X=X-Y,\ S_X=X+Y$。下标 $X$ 的 $O_X,M_X,N_X,B_X$ 对应于[逐腿稿](mark.md)的普通均值、贴面和场标记、单端法向删图标记和 $B^*$，此处都把位置标记固定在原点。具体地，
$$
 \begin{aligned}
     M_X(H)&=\tfrac12\mathcal L_+[S_X(0)H(D_X)],\\
     N_X(H)&=E_{M_0\otimes\pi}H(\Sigma-Y),\\
     B_X(H)&=-\tfrac12\int |z|^2\,\mathcal L_+\!
        \left[(\partial_n X)(0)(\partial_n X)(z)
                              \nabla_z H(D_X)\right]\,d^2z .
 \end{aligned}                                                       \tag{2}
$$
这里法向腿只表示分离点的导数，按删图公式取极限。$M_0$ 是上引单端法向稿的删图标记。各有限窗可用 Wick 及整级数计算，远腿必与一枚局部标记配对，除远二点后只多固定次数因子。

## 三角公式

对任一固定的 $F$，不要求它与 $H$ 有同一形式，有
$$
 \boxed{\begin{aligned}
        O(H_R F)&\to O_X(H)O(F),\\
        M(H_R F)&\to M_X(H)M(F),\\
        N(H_R F)&\to N_X(H)N(F),\\
        B(H_R F)&\to B_X(H)N(F)+M_X(H)B(F).
 \end{aligned}}                                                       \tag{3}
$$
$F=1$ 给单圈传递。下面核对两端在一格高度下的标定，尤其是 $x$ 接近某个面窗槽时的上盖。

### 单格法向差分

有 $\mathcal D T_{x,k}^\sigma=k$。先取 $x=0$，对 $H=(\sigma_{(k-1)e_3}+\sigma_{-(k-1)e_3})/2$ 用[格上平移 (4)](../../20261211-ising-c4-10-replica-coupling/boundary/lattice.md#原格的一阶偶极)，得
$$
                   \mathcal D(T_{0,k}^\sigma-T_{0,k-2}^\sigma)=2
                      \qquad(k\ge2).
$$
初值为零、一。水平平移不改变系数，可从远端方向无关的镜奇首项核对。更直接地，以下在 $x$ 处取以 $x$ 为中心的局部镜奇系数，局部标定即上述原点式，无需比较两个中心的系数。

设 $d=\lfloor\delta R\rfloor$，$\delta$ 固定正，$1\le k\le d/C_0$，$C_0$ 足够大。把 $T_x^\sigma,T_{x,k}^\sigma/k$ 投到距 $x$ 约 $d$ 的立方壳上，两投影分别有上确界 $C g_d/d$，且
$$
       \left\|E\left[T_x^\sigma-\tfrac1k T_{x,k}^\sigma
                          \mid\text{该壳}\right]\right\|_\infty
             \le C(k/d)^\gamma g_d/d .                              \tag{4}
$$
确实分别在半宽为常数和 $Ck$ 的内壳上先投影，第二个未除 $k$ 的上界为 $C g_k$，由原格接线臂。两内壳保留各自的镜奇首项，故用镜奇首项余差分别传到外壳，两份主项严格相同，得到 (4)。特别对 $|x|\asymp R$，
$$
              0\le E T_0^\sigma T_x^\sigma\le C c_R^2/R^2 .          \tag{5}
$$
这是在两个不交壳上投影相乘的结果，适用于两端独立换成 $T_{\cdot,k}/k$ 的情形。

### 远端与内圈

若读数支撑在半宽 $C_1 R$ 内，$c_R\ell_1,c_R\ell_2,(c_R/R)\mathcal D_\sigma E_\tau$ 均可用一圈更大的固定倍径外壳上的一致有界权表示。证明见[原格四系数稿](../../20261211-ising-c4-10-replica-coupling/boundary/lattice.md#原格的投影与逐圈估计)，以最近邻分隔先把远腿投到壳，再用两个首项的一阶范数上盖。若将无穷远换为距离 $A R$ 的一枚站，普通磁荷按真实二点标定，镜奇按 $\langle T_0^\sigma\sigma_{\lfloor AR\rfloor e_3}\rangle$ 标定，则三份权与原权的上确界差均为 $O_{C_1}(A^{-\gamma'})$，$\gamma'>0$。普通磁荷用上述远磁荷稿 (2)，镜奇则把远点在其半径约 $AR/8$ 的壳上投影成 $O(g_{\lfloor AR\rfloor})$，用镜奇首项 (2) 第三式及分母 $\asymp g_{\lfloor AR\rfloor}^2/(AR)$ 即得。普通磁荷可取远点在原面内。

给定固定的内圈读数，以下均可在半宽 $\delta R$ 外按上确界误差替代，含义为给定壳的条件期望之差满足所列上盖。
$$
 \begin{aligned}
       F(D)&= O(F)+o(1),\\
       A(\sigma,\tau)&=(\ell_1 A) S_0+o(c_R)
                      &&\text{若 }A\text{ 交换偶、同时翻号奇},\\
       T_0^\sigma F(D)&=N(F)T_0^\sigma+o(c_R/R) .
 \end{aligned}                                                        \tag{6}
$$
首两行是独立两层磁首项。对末行，把有限表按两层各自的翻号奇偶展开成乘积和。$F$ 偶，故两层同为偶或同为奇。第一类在 $\sigma$ 层保留磁镜奇首项，在 $\tau$ 层保留均值。第二类在 $\sigma$ 层成了翻号偶的镜奇读数，用镜奇首项热行或[镜奇偶上盖](../../20261211-conformal-locality/fold/vector.md)得 $O_F(c_R^2/R)$，足以放入余项。这里仅对固定支撑使用原格估计，常数可依赖 $F$。

### 去掉双腿碰撞

$B(H_R F)$ 的外微分项在 $\partial_x H_R$ 中有因子 $(R^2 c_R)^{-1}$。先把其余面窗槽中落在 $|y-x|\le \delta R$ 的部分删去，仅改变已经写出的导数的值，不对删去的位置再求导。对 $F$ 固定，此操作在 $B$ 中的总误差为
$$
                       O_{F,H}((\delta+R^{-1})^{2-2\beta}),
                \qquad 1/2<\beta<3/4 .                              \tag{7}
$$
可取上游滑动幂的上端。下面说明远磁荷也在此上界内。

先将两层的 $F$ 在实际有限表上写成有限个自旋单项式的线性组合，在 $\ell_+$ 的原格远端定义中取一枚面站 $o$。将 $\partial_x H_R$ 的其余因子展开成单项式。由单流删除，$T_0^\sigma T_x^\sigma$ 重权后 $\sigma$ 的其它面读数在一张随机删图下，$\tau$ 未动。两层各自用完整图 Wick 上盖，取绝对确定系数。除 $G(0,o)$ 并取远端后，远腿配到一枚固定内圈站付常数，配到一枚宏观窗槽付 $C/c_R$。其余每对宏观窗槽的上盖为常数，因为
$$
      R^{-2}\!\!\!\sum_{|y-x|\le\delta R}
        G(y,v)/c_R^2 \le C(\delta+R^{-1})^{2-2\beta}
$$
一致于 $v$，对全窗取常数上盖。宏观槽与固定内站相配也至多常数，因相距正比于 $R$。至少一枚宏观槽限制在小圆盘内给上述正幂，若正好配远腿则由该圆盘的面积支付。对每项乘回 (5)、$|x|^2$、导数因子及 $O(R^2)$ 项求和，合计系数至多
$$
                  C R^2 \frac{R^2 c_R^2}{R^2}
                                 \frac1{R^2 c_R}\frac1{c_R}=C .
$$
指数展开的 $m$ 阶上盖至多 $C_{F,H}^{m+1}(1+m)^{m/2+C_{F,H}}/m!$，故能绝对求和，得 (7)。这步没有将远磁荷作用到一个随 $R$ 变化的无界点标后再估计绝对值。对固定正高度取完网格极限后的同类碰撞也有相同估计，由 (5) 及删图上盖直接传递。

### 传递四行

先证 $F=1$。$O$ 由面迹传递。$M$ 把原点投到不碰环的固定倍径壳，$S_0$ 投影的上确界为 $O(c_R)$，故可把远磁荷换成固定大 $A$ 的远站并留 $O(A^{-\gamma'})$ 误差。投影只用于估计，实际配对仍用原站。分离的原点和远点先按有限阶磁核传递，面窗槽之间的撞点由 Wick 去掉。送 $A\to\infty$ 得 (2) 的 $M_X$。$N$ 同理，用 (4) 将 $T_0$ 换成高度 $k=\lfloor tR\rfloor$ 的反号腿除 $k$，付 $O_r(t^\gamma)$，与 $\mathcal D$ 外壳权的单位相消。固定 $t,A$ 传分离核后送 $t\downarrow0,A\to\infty$，由单端法向稿 (1) 得 $N_X$。镜奇远站的分母也由同一 (4) 代换，或直接用原格轴上凸二点的差商收敛到分离导数。后一个说法取固定 $A$，再送 $A$ 至无穷。

对 $B$ 保留固定 $\delta$ 的截断，使两枚法向腿附近各有半径 $\asymp\delta R$ 的空域。由 (4)、外壳权及绝对窗高矩，两腿改为高度 $k$ 的反号腿除 $k$ 只付 $O_{\delta,H}((t/\delta)^\gamma)$，远端改成固定大 $A$ 另付 $O_{\delta,H}(A^{-\gamma'})$。固定 $t,\delta,A$ 传递时，$T_{x,k}/k$ 的单位是 $c_R/R$，远端的单位是 $1/c_R$，导数单位为 $1/(R^2 c_R)$，$|x|^2$ 乘 $R^2$，余下就是 $R^{-2}$ 面积和。按分离核，先取网格极限，再送 $A\to\infty,t\downarrow0$，得 (2) 的截断式。可按 $x/R$ 的任何收敛列取极限，截断边界零面积，面窗碰撞仍由 Wick 上盖控制。最后由 (7) 去掉 $\delta$。

一般 $F$ 用 (6)。前两行直接传。第三行在 $T_0^\sigma F$ 上用末式，外壳权大小 $O(R/c_R)$，付 $o(1)$。末行对落在 $H_R$ 上的导数先做 (7)，再在 $T_0^\sigma F$ 上用末式。另一枚 $T_x^\sigma$ 在自己的空壳上还有 $O_\delta(c_R/R)$ 上盖，故同样只付 $o(1)$。留下 $N(F)B_X(H)$。若导数作用在 $F$ 上，则有固定内圈读数
$$
 A_F=-\tfrac12\sum_x |x|^2
             (T_0^\sigma T_x^\sigma-T_0^\tau T_x^\tau)
                                                   \partial_x F(D).
$$
它交换偶、同时翻号奇，$\ell_1 A_F=B(F)$。由交换，待算项恰为 $\ell_1[A_F H_R]$。用 (6) 第二行传递，给 $B(F)M_X(H)$。至此 (3) 得证。

本页只在内圈固定后送外半径到无穷。没有使用内外同时变化时的相对误差，也没有证明 $B$ 在非负函数上的符号。
