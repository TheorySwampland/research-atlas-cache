# 对数积分核在两种剂量分离时的极限

固定题定的三维临界最近邻自由态，$X$ 为任意一枚实际磁切线。以[有号测度稿 (1)–(8)](../cube/measure.md)、[Markov 核 (1)–(5)](../cube/kernel.md)、[双曲线比较 (1)](../wedge/hyperbola.md)及其上游输入为前提。这里证明强度趋零的一整块的极限算子，包括它向原块流失的质量。后者与 09 端[硬钉梯度 (2)](../../../20261211-ising-c4-09/polar/recover.md)一致。

## 结论

记 $Q=Q_X$ 为远端磁荷，$E=E_X$ 为[对数积分](window.md)。令 $f,g$ 是同一固定物理盒内的非零正测度，$f$ 在支撑 $A$ 上有两侧 $r^d$ 质量界，$g$ 只要求 $Cr^{d'}$ 上盖，$d,d'>b$，其中 $b<3/4$ 为滑动幂上端。令
$$
   C(A)=\lim_{T\to\infty}Q(Tf),\qquad
   P_A(w)=\lim_{T\to\infty}Q(Tf+w),\qquad
   B_A(v)=\lim_{T\to\infty}DQ(Tf)[v g] .
$$
先取 $w\ge0$ 满足同类上盖，$v$ 为有界实标记。前两行读数中的极限由单调有界得出，第三个由 GHS，$0\le B_A(\cdot)\le g(\cdot)$ 按测度理解。$C(A)$ 是硬荷。$P_A(w)$ 对 $f$ 的依赖也只经 $A$。例如若 $f'$ 有同一支撑及相同类型的双侧质量界，按包含 $A$ 的细格胞外逼近钉正后再加 $w$，与 $Tf$ 加 $w$ 的差由 GHS 上盖于未加 $w$ 时的差，用[测度稿 (7)–(8)](../cube/measure.md#一类平衡的实源)即得。相同论证可先在原格作比较。$B_A(v)$ 是 $P_A$ 在零点沿 $vg$ 的导数，非负方向取右导数，再线性延拓。

令 $\Pi_\epsilon$ 为 $f+\epsilon g$ 的对数积分核测度。即使支撑交叠，也把两份作为不交并上的两个标签 $F,G$，微分时按标签取方向。用 $u_G$ 表只在 $G$ 上取值 $u$ 的函数。则有 $\eta>0$，当 $0<\epsilon\le1$ 时，
$$
 \boxed{\quad
  \frac{\Pi_\epsilon(u_G,v_G)}{\epsilon}
     =T^A_g(u,v)+O(\epsilon^\eta)\|u\|_\infty\|v\|_\infty,\qquad
  T^A_g(u,v)=\int_0^\infty -D^2 P_A(sg)[u g,v g]\,ds .
       \quad}                                                       \tag{1}
$$
$T^A_g$ 对应半正定、逐槽非负的对称核，两份边际均为 $B_A$。因此
$$
 \begin{aligned}
 \epsilon^{-1}\Pi_\epsilon(\mathbf1_F,v_G)
      &= \int v\,dg-B_A(v)+O(\epsilon^\eta)\|v\|_\infty,\\
 E(f+\epsilon g)-E(f)-E(\epsilon g)
      &= \epsilon\log(1/\epsilon)(|g|-B_A(1))
                     +c_X(f,g)\epsilon+O(\epsilon^{1+\eta}) .
 \end{aligned}                                                      \tag{2}
$$
这里 $|g|$ 是质量，$c_X(f,g)$ 有限。常数可对方差一实际切线、固定的几何和质量界统一。$d,d'$ 不必相同。没有把原场在直线上的线性积分当作平方可积。

## 证明

实非负背景 $w$ 上，GHS 和[硬荷收敛速度](../cube/measure.md#一类平衡的实源)给某个 $\delta>0$，
$$
  0\le P_A(w)-Q(Tf+w)\le C(A)-Q(Tf)\le C T^{-\delta}
                         \qquad(T>0).                              \tag{3}
$$
在任意非负背景下，
$$
   |D^2Q(\cdot)[u g,v g]|\le C\|u\|_\infty\|v\|_\infty
$$
按原格[梯度界与二幂和](../cube/kernel.md#格上正核)及格胞传递得到。这里在正方向边界可以只用相应的一阶导数 Lipschitz 界。由此对 $v\ge0$ 先做差商，再送 $T$ 到无穷，得到 $B_A(v)$ 的导数说明。对 $s>0$，在 $s g$ 上有双向相对微扰，允许用普通解析导数。

需要 (3) 在 $s g$ 处求导，不能只对实轴上界直接微分。若 $|u|,|v|\le1$，取 $w=s(1+z_1u+z_2v)g$，其中 $|z_i|\le1/8$。则 $w$ 落在逐点 $\pi/4$ 内，且对 $T'>T$，
$$
  |Q(T'f+w)-Q(Tf+w)|\le Q(T'f)-Q(Tf).                              \tag{4}
$$
在有限图上对 $T$ 方向的积分，用[双曲线比较 (1)](../wedge/hyperbola.md)上盖远标截断二点的模。场 $\tau f+w$ 的实参考场逐站至少为 $\tau f$，再用 GHS 即可。先对实参数取耗尽、远标与格距极限，在相对小复扰动盘上用[正实部正规族](../cube/kernel.md#传递到测度)传递全纯函数及 (4)。于是 $P_A$ 也有相同局部全纯延拓。Cauchy 估计给
$$
 \left|D^2(P_A-Q(Tf+\cdot))(s g)[u g,v g]\right|
                           \le C s^{-2} T^{-\delta}.                \tag{5}
$$

在 $\Pi_\epsilon$ 的积分中换 $s=\epsilon t$，左侧 (1) 成为
$$
           \int_0^\infty -D^2Q((s/\epsilon)f+s g)[u g,v g]\,ds .
$$
$0<s<l$ 用实 Hessian 上盖，两边各付 $Cl$，因为固定 $s>0$ 的极限也有此上盖。$s\ge l$ 用 (5)，积分误差至多 $C\epsilon^\delta l^{-1-\delta}$。取 $l=\epsilon^{\delta/(2+\delta)}$ 得 (1)。在 $P_A$ 的 Hessian 上保留逐槽非负和半正定，取第二项为常数一可沿 $s$ 积分。下端梯度正是 $B_A$。上端的梯度趋零，因为它沿非负 $g$ 单调，且 $P_A(sg)$ 有界，任意受支配方向亦同。故极限核有指定边际，给出积分收敛。核测度也可直接对 (1) 中的左侧取弱极限，先用连续方向识别，再用两份边际受 $g$ 支配传到有界可测方向。由 $\Pi_\epsilon$ 的边际得 (2) 首式。

最后置 $H(\epsilon)=E(f+\epsilon g)$，则 $\epsilon H''(\epsilon)=\Pi_\epsilon(\mathbf1_G,\mathbf1_G)/\epsilon$。函数在零点连续，低剂量用梯度 Lipschitz 界消掉一次项，高剂量用固定盒磁荷上盖。因此 $H(\epsilon)-B_A(1)\epsilon\log\epsilon$ 有有限右导数，减掉一次项的余项为 $O(\epsilon^{1+\eta})$。由 $E(\epsilon g)=\epsilon E(g)+\epsilon\log\epsilon\,|g|$ 得 (2) 次式。

## 用于比较

若两条切线在所有不交的 $f,g$ 上都满足 $T_{X,f+\epsilon g}(\mathbf1_G,\mathbf1_G)\le T_{Y,f+\epsilon g}(\mathbf1_G,\mathbf1_G)$，即使只沿每对源自选的趋零 $\epsilon$ 列，也得到 $B^X_A(1)\le B^Y_A(1)$。实测度 $f$ 只取等大分离立方并的体均匀质量，$g$ 只取外侧光滑正窗就足够接到 09 端[硬钉梯度序 (1)、(4)](../../../20261211-ising-c4-09/polar/order.md)。若 $Y$ 分别是 $X$ 的二、三倍伸缩且对全部切线同向，按该稿及其固定点依赖得到 C。尚缺原格上的此类次序。
