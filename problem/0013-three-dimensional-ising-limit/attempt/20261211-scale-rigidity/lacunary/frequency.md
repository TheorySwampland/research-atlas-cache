# 径向向量只须一枚频率

沿用[单条射线 (1)–(6)](ray.md)的记号及候选输入。另用 t16v [共同图 (1)][domain]、[统一隙 (3)][count]和 07 [首态及斜率 (3)][slope]。本页处理 07 在讨论中提出的首态径向导数条件。与 t16v 的[水平比例判据][ratio]相比，测试向量为物理时间的中心化导数，不使用横向比例假设。

## 单频判据

固定任一实际磁切线，取 $B_r=r A+Q/r$，$Q=D^*|y|^2D$，$A$ 为物理法向生成元。保留最大型域，$\lambda_r,v_r$ 分别为非真空首谱点和递增取向的单位首态。写
$$
      a_r=\langle v_r,A v_r\rangle,\qquad
      k_r=(A-a_r)v_r,\qquad
      H_r=(B_r-\lambda_r)|_{\{1,v_r\}^\perp}.
$$
有 $H_r\ge c>0$，$k_r\ne0$。设对正轴中有**正的有限聚点**的一组半径，$k_r$ 的 $H_r$ 谱测度集中在某一个点。允许其位置随半径改变。则
$$
 \boxed{\qquad
     H_r k_r=2k_r,\qquad
          v_r=u_r^0/\|u_r^0\|\quad(r>0),\qquad
                   X\text{ 有尺度律}.
           \qquad}                                                 \tag{1}
$$
反之该切线有尺度律时，在每个半径均有 (1)。对全部实际切线，只须在每条上查 $r=1$ 处的单频，即可由换长度单位得到全部半径。再按[首态射线](ray.md)的上游选择链得完整 C。**单频仍为待证条件。**

## 不预设 $k_r$ 的二次位置能量

在固定 $r$ 记 $k=k_r,H=H_r$，令 $Y(s)=\langle k,(H+s)^{-1} k\rangle$，$s\ge0$。单频等价于以下任一单边条件，实际无条件的不等号均反向，
$$
 \boxed{\begin{aligned}
    \|k\|^2\,\|H^{-1}k\|^2&\le Y(0)^2 ,\\
    Y(s)&\ge \frac{Y(0)\,\|k\|^2}{\|k\|^2+sY(0)}
                                        &&(\text{任一指定 } s>0).
 \end{aligned}}                                                     \tag{2}
$$
第一式为 Cauchy 的取等条件，第二式对 $H^{-1}$ 的归一谱测度和严格凹函数 $t/(1+st)$ 用 Jensen 即得。设点表示按 $\log r$ 微分，另有
$$
     \ddot\lambda_r=\lambda_r-8r^2Y(0),\qquad
      \|k\|\,\|\partial_r v_r\|\ge-\tfrac12 \partial_r a_r
                                    =2 Y(0).
                                                                    \tag{3}
$$
所以单频亦等价于后一个不等式取等。若希望直接把频率钉在二，可检验
$$
         4Y(2)\ \ge\ Y(0)+\tfrac12\|k\|^2 .
                                                                    \tag{4}
$$
右减左在谱值 $x$ 上的乘子为 $(x-2)^2/(2x(x+2))$。这一检验用带质量二的逆型上确界作下盖，无须 $\langle k,Hk\rangle$ 有限。

## 共同图与变分式

按[共同图 (1)][domain]，$B_r$ 的算子域包含于 $A$ 的算子域。对固定 $s>0$，在 $\operatorname{Dom} B_s$ 上有
$$
             B_r=(s/r) B_s+(r-s^2/r)A .
$$
先按型配对即给一边包含，交换参数可知算子域相同，图范数在局部等价。故 $B_r$ 作为共同图域到二次空间的算子实解析。围绕孤立单根的预解式可在一条固定小圆上用 Neumann 级数延拓，谱投影与单位向量在共同图中实解析。取向连续由[首态强连续][strong]，也可用正参考配对保持正号。$H_r^{-1}$ 延到两维补空间为零，同样实解析，可给 $B_r-\lambda_r$ 在 $v_r$ 的方向加一再取逆，最后消去常数及首态投影。

若 $k_r=0$，则 $v_r$ 是 $A$ 的正能本征向量。按[推进协变 (2)][boost]，$J_i P_t v_r=P_t(J_i+t\partial_i)v_r$。与 $\partial_i v_r$ 配对，该向量也在 $A$ 的同一谱点，得 $t e^{-ta_r}\|\partial_i v_r\|^2=0$。两轴均为零则水平平移不变，按磁场的混合性只能为常数，矛盾。

以 $r$ 直接求导，$\partial_r B_r=2 A-B_r/r$，故
$$
             \partial_r v_r=-2H_r^{-1} k_r,\quad
      \dot\lambda_r=2r a_r-\lambda_r,\quad
                         \partial_r a_r=-4Y(0).
                                                                    \tag{5}
$$
再求一次得 (3)。对 $s>0$，
$$
       Y(s)=\sup_f\{2\Re\langle k,f\rangle-
                           \langle f,(H+s) f\rangle\}
$$
在去常数与首态的型域上取。严格凹性给唯一极大元 $(H+s)^{-1}k$。单频时它在 $H^{-1}k$ 的直线上；若在这一直线上，同样必是单频。单独在该直线上优化只给
$Y(0)^2/(Y(0)+s\|H^{-1}k\|^2)$，它本身无条件不大于 (2) 第二行的右侧。

## 时钟的消去

由实解析性，(2) 首行的差在有内聚点的集合为零，便在整个正轴为零。写
$$
     c(r)=2Y(0)/\|k_r\|^2,\qquad
          \tau(r)=\int_0^r c(s)\,ds .
$$
$c(r)>0$，且 $c(r)\le 2/c$ 由统一隙。取等给 $v_r'=-c(r)(A-a_r)v_r$。令 $w_r=\exp(-\int_1^r c(s)a_s ds)v_r$。则
$$
             w_r=P_{\tau(r)-\tau(s)} w_s\qquad(0<s<r).
                                                                    \tag{6}
$$
在物理能量有限谱带上解一阶方程即可。现在只知 $\tau$ 严格上升、$\tau(0+)=0$，不要求它在无穷端无界。

取正磁参考 $h_*$ 如[射线稿 (5)](ray.md)。由于对任意固定 $b>0$，$P_b w_s$ 在 $s\downarrow0$ 时有共同二次上盖，沿用该稿的一次矩估计得到
$$
             J_i w_r=\tau(r)\partial_i w_r .
$$
具体取 $\tau(r_1)<b/2$ 的小固定 $r_1$，则 $P_b w_s=P_{b-\tau(r_1)+\tau(s)}w_{r_1}$。本征方程中的位置二次矩仍为 $O(s)$，因为其上盖用 $s\lambda_s\langle h_*,w_s\rangle$。推进差 $J_i w_s-\tau(s)\partial_i w_s$ 经 (6) 传到 $r$，配有界紧支面柱，再令 $s\downarrow0$，误差为 $O(\sqrt s+\tau(s))$。

令 $u_t^x$ 为磁点预测。由 (6)，$\langle w_r,u_t^x\rangle$ 只依赖 $\tau(r)+t,x$，对任意正的时间和可取 $r$ 充分小实现。再用 $J_i u_t^x=x_i A u_t^x+t\partial_i u_t^x$ 和两槽推进关系，得此配对等于 $G(R)$，其中 $R=\sqrt{(\tau(r)+t)^2+|x|^2}$，$G$ 严格正。严格性由非负梯度和 $D u_t^0>0$，同[射线稿 (4)](ray.md)。

固定 $r$，取 $t\downarrow0$。按[射线稿末节](ray.md#一列低半径的条件)的相同计算，$Q_x u_t^x$ 的范数为 $O(t g_X(t))$，一次位置项用推进关系后，得到
$$
 \boxed{\qquad
     -\frac{G'(R)}{G(R)}
       =\frac{r\lambda_r}{\tau(r)}
                         \frac{R}{R^2+r^2-\tau(r)^2}
                     \qquad(R>\tau(r)).
       \qquad}                                                     \tag{7}
$$
具体在 $Q=Q_x+2x\cdot J-|x|^2 A$ 中先传 $t\downarrow0$，两项给
$-(r^2-|x|^2)\tau(r)G'(R)/R-2\tau(r)|x|^2G'(R)/R$。比较任意两枚半径的共同开区间，两个有理函数恒等，故 $r^2-\tau(r)^2$ 必为常数。零端取极限知其为零。于是 $\tau(r)=r$，$c(r)=1$，该频率只能是二。(6) 恰成为[单条物理射线 (1)](ray.md)，证 (1)。

反之有尺度律时，按[尺度律下的磁点等式](pole.md#有尺度律时的正高度等式)，正高度磁点满足本征条件。由严格正梯度，它必在单重首态方向，故 $v_r=u_r^0/\|u_r^0\|$。求导给 $\partial_r v_r=-k_r$，与 (5) 比较得指定频率。此处没有从单重性本身推定 $A v_r$ 的频率。

[domain]: ../../20261211-tangent-uniqueness/harnack/rotation/radial.md
[count]: ../../20261211-tangent-uniqueness/harnack/rotation/count.md
[slope]: ../../20261211-ising-c4-07-radial-comparison/ground/slope.md
[strong]: ../../20261211-ising-c4-07-radial-comparison/ground/strong.md
[boost]: ../../20261211-tangent-uniqueness/shell/ground/boost.md
[ratio]: ../../20261211-tangent-uniqueness/shell/ground/ratio.md
