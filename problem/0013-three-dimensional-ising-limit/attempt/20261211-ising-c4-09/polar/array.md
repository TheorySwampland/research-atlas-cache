# 稀疏有号窗的最小虚部与磁荷梯度

这里讨论 [t13w 稀疏阵列](../../20261211-scale-rigidity/zero/array.md) 的同一张真实窗，但采用[任选实背景的管半径倒数](tube.md)。本页是使用所引候选输入的条件推导。关键改动是将实倾斜与远置反号镜像合并，翻号偶与翻号奇两份余项都小到可累加。以下允许全部 $n^3\le R$，不需要 t13w 式 (2) 的 $E_0\to0$。

## 结论与单位

取固定实际切线 $X$，允许固定正常数倍。$g(R)=\sqrt{K_X(Re_1)}$，$X^{(R)}=X(R\,\cdot)/g(R)$。采用 t13w 的[滑动幂 (1)](../../20261211-scale-rigidity/zero/array.md)，其中 $1/2<\alpha\le\beta<3/4$。在单位开立方取非零非负光滑紧支窗 $\rho$，令 $u_i$ 遍历均分的 $n^3=N$ 个子立方中心。固定非零光滑紧支实窗 $f$，可任意有号。沿 $R,n\to\infty$ 取 $N\le R$，置
$$
      H=\sum_i\rho(u_i)\tau_{R u_i}f,\qquad C=N g(R),
               \qquad S_X(f)=\sup_h |D Q_X(h)[f]| .
$$
$h$ 取全部光滑紧支实窗，$Q_X$ 是[远端磁荷 (1)、(3)](../../20261211-tangent-uniqueness/transport/charge.md)，$D Q_X(0)[f]=\int f$。则
$$
                 \boxed{\quad T_X(H)\asymp 1+C .\quad}             \tag{1}
$$
若 $C\to\infty$ 且 $X^{(R)}\Rightarrow X_*$，则
$$
 \boxed{\quad
 S_X(f) F_{X_*}(\rho)\le \liminf\frac{T_X(H)}{C}
 \le \limsup\frac{T_X(H)}{C}
 \le \max\left(\int f_+,\int f_-\right) F_{X_*}(\rho).
 \quad}                                                           \tag{2}
$$
这里 $f_\pm=(\pm f)_+$。系数 $S_X(f)>0$。下界具有一个精确的受限背景版本，见 (7)。

特别地，若 $Y$ 由 $X$ 作任意固定伸缩和固定正倍数得到，则同阵列 $T_X(H)/T_Y(H)$ 保持在正紧集内。因为 $g_X(R)/g_Y(R)$ 有此性质。故 [t13w 最近复根的幂分离 (1)](../../20261211-scale-rigidity/zero/gap.md) 在这种情况下不能移给任选实背景的最小虚部。这里的比较常数可依赖 $f,\rho$，没有得到全部有号窗上统一的常数。

## 任选背景可用反号镜像逼近

逐点 FKG 和实背景协方差比较，先送远标再传切线，给出 $0\le DQ_X(h)[v]\le\int v$ 对全部 $v\ge0$ 成立。因此 $S_X(f)\le\max(\int f_+,\int f_-)$。

若 $S_X(f)=0$，则在每一实背景上 $DQ_X(h)[f]=0$，对 $h$ 在原点再取两次导数可知 $D^3 Q_X(0)[f,v,v]=0$ 对任意 $v$ 成立。用 [t13v 逐阶稿 (3)](../../20261211-ising-kac-fold/extremal/point.md) 在重复两槽取磨光点再积分，得到 $K_X(f,b)=0$ 对一切光滑紧支 $b$ 成立。这与[有号读数非退化](../../20261211-tangent-uniqueness/field/density.md)矛盾。

固定 $h$，令 $\theta_D$ 为 $x_1=D$ 处的反射，$a_D=h-h\circ\theta_D$。则
$$
       Q_X(a_D)=0,\qquad DQ_X(a_D)[f]\longrightarrow DQ_X(h)[f]
                                           \quad(D\to\infty).       \tag{3}
$$
第一式由磁荷的反射不变与翻号奇性。第二式沿远端增量线段用[斜率稿 (2)](../slope.md)。对两个非负窗的混合导数有上盖 $2\sqrt{|v||w|K_X(v,w)}$，其中 $|v|=\int v$，由概率窗版本乘回质量。对有号窗先拆成两个固定光滑非负窗之差，远窗整体反射，得到 $O_{h,f}(g(D))$。因此取 $S_X$ 时可限于关于某张坐标镜为奇的实窗。镜面不必经过 $f$ 的中心。

## 对任意强度实倾斜的一致阵列式

以下假定 $C\to\infty$。固定 $B$ 足够大，使 $f$ 支于 $[-B,B]^3$。对每个 $i$ 任取实光滑窗 $a_i$ 支于同一盒，并关于某张 $x_1=d_i$ 为奇，$|d_i|\le B$。允许 $a_i=0$，允许每枚、每级单独改变强度和形状。写
$$
   w_i(t)=a_i+t\rho(u_i) f/C,\quad b_i=DQ_X(a_i)[f],\qquad
   W_i(t)=\frac{\exp X(\tau_{Ru_i}w_i(t))}
                       {E\exp X(w_i(t))} .
$$
若沿所取列有
$$
    \frac1N\sum_i\rho(u_i)b_i\delta_{u_i}\Rightarrow v(x)\,dx,
                \qquad X^{(R)}\Rightarrow X_* ,
$$
则在每个复紧集上一致有
$$
       \boxed{\qquad E\prod_i W_i(t)\longrightarrow
                             E e^{t X_*(v)} .\qquad}                \tag{4}
$$
必有 $|v|\le S_X(f)\rho$ 几乎处处，此处 $|v|$ 指逐点绝对值。对有界紧支可测窗取 $L^2$ 逼近，二点局部可积与 Wick 给出场读数及整函数的同一极限。

先证单盒的一致控制。对任一背景 $a=a_i$，按[管半径稿 (2)](tube.md) 在 $E_a$ 下先将 $X(f)$ 减去自己的实均值。所得读数有共同次高斯上盖。因此对 $t$ 在任一固定复紧集，各 $W_i$ 的分母不为零，且
$$
   E|W_i(t)-W_i(0)|=O(C^{-1}),\qquad
   Q_X(w_i(t))=t\rho(u_i)b_i/C+O_B(C^{-2}).                        \tag{5}
$$
这里第一式只对充分大的 $C$ 使用。第二式用 $Q_X(a_i)=0$ 及局部磁泛函 $|\mathcal L_X(V)|\le C_B E|V|$，对均值一的归一化权作一阶展开，其余项的一阶范数一致为 $O(C^{-2})$。这不要求原实配分或 $E_a X(f)$ 有界。

## 余项与子集和

对每一固定有限阵列先回到同一条实现 $X$ 的原格。反射面取最近站镜并按其两侧成对取格胞系数，可令镜奇性严格保留，再按固定阵列逐项传递。全部强度在这一步是有限的，所用上盖与这些强度无关。对非空子集 $I$，令
$$
     \delta_i=\min\left(1,\min_{j\in I\setminus\{i\}}|u_i-u_j|_\infty\right).
$$
如 [t13w (4)](../../20261211-scale-rigidity/zero/array.md) 在各中心半宽 $R\delta_i/5$ 的分隔面条件化。给定这些面后各内盒独立。$W_i(t)-1$ 的条件均值拆为两项。

* $W_i(0)-1$ 的翻号偶部分均值为零，由[偶图样混合 (4)](../../20261211-tangent-uniqueness/fk/even.md) 上盖为 $O_B(g(R\delta_i)^2)$。翻号奇部分同时关于该站镜奇，由[镜奇投影 (2) 第一行](../../20261211-tangent-uniqueness/defect/mirror-rank.md) 上盖为 $O_B(g(R\delta_i)/(R\delta_i))$。两项只用 $E|W_i(0)-1|\le2$。若镜面偏离中心，内盒可放大至以镜面上一点为心、半宽 $O(B)$ 的盒，分隔面距该点仍为 $\asymp R\delta_i$。因 $R\delta_i\ge R/n\to\infty$，后一个上盖亦至多 $O_B(g(R\delta_i)^2)$。
* $W_i(t)-W_i(0)$ 用[有号首项 (2)](../../20261211-tangent-uniqueness/higher/signed.md) 及 (5)。其主项为 $t\rho(u_i)b_i/C$ 乘中心磁站在所用分隔面上的预测，原格磁站取 $X$ 的单位。预测上盖为 $O(g(R\delta_i))$，余项至多 $O_B(g(R\delta_i)(C^{-2}+C^{-1}(R\delta_i)^{-\gamma}))$，另有固定阵列先取格极限时消失的量。

这里与 t13w 同样只能把无碰撞中心的乘积在最后读成连续点核。这两项上盖按滑动幂合并为
$$
 \begin{aligned}
      |\text{主项}|&\le (K_B/N)\delta_i^{-2\beta},\\
      |\text{余项}|&\le (K_B/N)\delta_i^{-2\beta}
              \left[N g(R)^2+C^{-1}+(R/n)^{-\gamma}\right].         \tag{6}
 \end{aligned}
$$
方括号趋零，因 $N\le R$ 且 $2\alpha>1$。在 [t13w 子集计数 (5)](../../20261211-scale-rigidity/zero/array.md) 中把 $\beta$ 换成 $2\beta$，仍有 $p>1$ 使 $4p\beta<3$。故乘积逐因子替换的误差求和后趋零，各阶主项有共同可和上盖。固定阶在远离对角处由加权经验测度和 $X^{(R)}$ 的分离点核收敛传递，近对角用同一 $p$ 次矩界，有限平均不要求 $b_i$ 随位置连续。给定分隔面时主项乘积可先退回中心磁站的乘积，再取格极限。因此得 (4)。

## 受限版本的精确常数

令 $T^B_X(H)$ 的定义如 $T_X(H)$，只是实背景必须为 $\sum_i\tau_{R u_i} a_i+sH/C$，$a_i$ 满足 (4) 前的支撑与镜奇约束，$s$ 为实数且 $|s|\le1$。允许最后这项是为了吸收趋于虚轴的复根的实部。令 $S^B_X(f)$ 将 $S_X(f)$ 中的 $h$ 限于同一类单盒 $a_i$。则
$$
     \boxed{\qquad \lim_{R\to\infty}\frac{T^B_X(H)}{C}
                     = S^B_X(f) F_{X_*}(\rho).\qquad}               \tag{7}
$$
上盖方面，若有强度 $u/C$ 的根且 $u$ 落在 $[0,1/(S^B_X(f)F_{X_*}(\rho)))$ 的固定紧集，抽取一列使 $s,u$ 和加权经验测度收敛，套 (4) 得 $E e^{(s+i u) X_*(v)}=0$。然而 $|v|\le S^B_X(f)\rho$，由[混号比较 (1)](../signed.md) 不可能。对可测 $v$，先写成 $S^B_X(f)\rho$ 乘绝对值至多一的可测比值，磨光该比值再取极限。$S^B_X(f)=0$ 时同理排除一切有限 $u$。

下盖取同一枚 $a_i=a$ 且 $b=DQ_X(a)[f]\ne0$，右侧 $E e^{t b X_*(\rho)}$ 在 $i/(|b|F_{X_*}(\rho))$ 有根。Rouché 给趋向它的复根，实部趋零，故最终允许上述附加项。取 $a$ 逼近上确界得到 (7)。因 (3)，送 $B\to\infty$ 给 (2) 的下盖。

## 全部实背景的上盖和有界强度

对 $f$ 先取光滑非负窗 $v_\pm$ 分别从上盖住 $f_\pm$，质量可任意接近相应积分。将 $H$ 的两份非负包络分别记为 $H_\pm$。由[差窗比较 (1)](../cosine/difference.md) 作用在正负两部，或在原格直接用逐点正负格胞权再以正窗单调性上盖，有
$$
             T_X(H)\le\max(F_X(H_+),F_X(H_-)).
$$
这里 $H_+-H_-$ 不必严格等于 $H$，因为可先在格胞上使用正负部，再分别放大。若 $C\to\infty$，在 (4) 取 $a_i=0$、$f=v_\pm$，正窗零点全在虚轴，局部一致收敛与分母无零给 $F_X(H_\pm)/C\to F_{X_*}(\rho)\int v_\pm$。逼近即得 (2) 上盖。

余下 $C$ 有界的列。取一枚固定非负光滑 $v\ge|f|$，按[三点直径能量 (1)](../limit.md) 上盖 $F_X(\sum_i\rho(u_i)\tau_{R u_i} v)$。对任一子窗，固定第一点，直径 $\le O(1)$ 的同盒部分按有界密度及 $2\beta<3$ 求和，只付常数。跨盒直径 $\asymp rR$ 时 $r\gtrsim 1/n$，其余两个点在相应球内的质量各至多 $K N r^3$。核上盖为 $K g(R)^2 r^{-2\beta}$。按二幂层相加，除以总质量后至多 $K(1+C^2)$。由[管半径稿 (1)](tube.md) 得 $T_X(H)\lesssim 1+C$。

反向只用零背景的一复参数根。写 $U=X(H)$。不同盒的绝对二点和至多 $K N^2g(R)^2=K C^2$，按刚才的球内计数只积分一个其余点即可。实倾斜下的跨盒协方差绝对值亦有同一逐对上盖。由单盒非退化及 $N g(R)^2\to0$，
$$
     \operatorname{Var}U\ge cN,\qquad
        \log E e^{t U}\le K N(1+|t|^{4/3})+K C^2 t^2 .
$$
第二式逐盒加入实源，对已有源与新增源沿两条直线作一次混合差分，代价是相应的协方差上盖积分。单盒用[次二次增长 (5)](../../20261211-tangent-uniqueness/field/rayleigh.md)，有号窗取非负上盖。若 $Ee^{z U}$ 在 $|z|<D$ 无零，取原点为零的解析对数，其实部上盖为 $K N(1+D^{4/3})+K C^2 D^2$。对圆周上实部取二阶 Fourier 系数，得
$$
        cN\le \operatorname{Var}U
           \le 4K N(D^{-2}+D^{-2/3})+4K C^2 .
$$
取固定充分大 $D$，由 $C^2=o(N)$ 得矛盾。故 $T_X(H)\ge1/D$。在 $C\to\infty$ 时任取轴距归一的外切线子列，(2) 下盖严格正。紧性和上述有界情形给出 (1)。

## 尚缺

(7) 允许各盒任意强度、任意细的局部背景。它还要求局部反射结构和盒间无额外背景。全管半径允许任意实源，尤其包括穿过所有中间尺度的序列。本文没有把 (7) 的上盖用于这种更大的上确界。
