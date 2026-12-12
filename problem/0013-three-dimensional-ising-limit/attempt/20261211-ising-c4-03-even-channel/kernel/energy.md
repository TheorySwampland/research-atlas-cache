# 后验协方差的精度能量与线性预测的平方误差

对象、记号及条件前提见[跳核](jump.md)与[线性估计](projection.md)。另用 ising-c4-06 的[后验鞅和协方差核][kernel]及[同移差分稿](block.md)所引的条件矩上盖。本页的能量先配有号外响应 $H$，再撤去短距截断。普通的未中心化随机能量可能无穷。

查重时见 ising-c4-06 的同期[分数阶能量](../../20261211-c4-06-exterior-response/filter/energy.md)也给齐次等式及线性估计的比较。两稿重叠部分只计一次。这里另给无尺度律时带任意有界径向权的协方差能量原函数，用强度高阶差分取得 (5)。另一份[轨道积分](../../20261211-c4-06-exterior-response/filter/orbit.md)计算的是平均后验协方差对数行列式的响应。

## 结论

令 $C_{t,L}$ 为强度 $t$、域 $D_L=(-L,L)^3$ 上的真后验协方差，$Q$ 为体积一的立方。定义
$$
 \begin{split}
 B_t(v)&=\lim_{L\to\infty}
   H\int_Q dx\int_{D_L} C_{t,L}(x,z) C_{t,L}(x+v,z)\,dz,\\
 \mathcal A_{X,H}(t)&=\int \mathcal J(v)[B_t(0)-B_t(v)]\,dv.
 \end{split}                                                       \tag{1}
$$
第一行的极限存在，第二行绝对可积。由平移不变，方括号也是
$$
   \frac12\lim_{L\to\infty}
      H\int_Q dx\int_{D_L}
                   [C_{t,L}(x,z)-C_{t,L}(x+v,z)]^2\,dz .
$$
这是**同一份报告**下两行之差的平方。尽管内部为非负量，$\mathcal A_{X,H}$ 没有预设符号。

取 $0<t_1<t_2$，$t_i T(a_i)=1$，$A=A(H)$ 为三次常数。无尺度律时有
$$
 \boxed{\quad
    \int_{t_1}^{t_2}\mathcal A_{X,H}(t)\,dt
    =-\int_{a_2}^{a_1}4\pi r^2\mathcal J(r)h(r)\,dr+O(A)
    =\int_{t_1}^{t_2}e_{\rm lin}(t)\,dt+O(A).
 \quad}                                                            \tag{2}
$$
误差常数与强度区间无关。可在第一等式两侧的跳核同时乘以任意可测的 $|w(r)|\le1$，保持同样误差。加权时不声称保留与 $e_{\rm lin}$ 的比较。

若 $K(r)=r^{p-3}$ 且 $H$ 恰为三次，记 $h(r)=c_H r^p$，$\mathcal J(r)=j_p r^{-3-p}$，则对任意 $t,\lambda>0$，
$$
 \begin{split}
 \int_{|v|>\lambda}\mathcal J(v)[B_t(0)-B_t(v)]\,dv
       &=-\frac{4\pi j_p}{p t}\,
              \frac{V_t(\lambda)-V_t(0)}{\lambda^p},\\
 \boxed{\quad\mathcal A_{X,H}(t)
       =-\frac{4\pi j_p c_H}{p t}=e_{\rm lin}(t).\quad}             \tag{3}
 \end{split}
$$
因此二点响应系数等于一个**固定强度**下可积的协方差能量响应乘明确常数。未证明该量消失。

## 交叉项的强度微分

沿[跳核 (2)](jump.md)记 $D_t(v)$ 为后验均值乘积的有号单位体积极限，$V_t=h-D_t$。有
$$
               \partial_t D_t(v)=B_t(v),\qquad
        B_t(0)-B_t(v)=\partial_t[V_t(v)-V_t(0)].                  \tag{4}
$$
以下给出精度积分所需的正则性细节。所有局部常数允许依赖固定紧正强度区间。对 $v$ 在固定紧集，第一行 (1) 的收敛与连续性用[后验核 (3)–(4)][kernel]。两项中靠近磁点的支配函数 $1+K$ 在固定大小区域平方可积。相邻倍宽盒变化在 $z$ 距中心小于 $L/4$ 处用核 (4) 的任意幂小量，余部用核 (3)，$H$ 最多付 $CA L^3$。对 $|v|\gg1$，先取 $L\asymp |v|$ 充分大倍，每一 $z$ 到两点之一的距离至少 $|v|/2$。故 $B_t(v)$ 在无穷远有任意负幂衰减，后续倍宽上的误差同样可和。对固定盒，空间位移的连续性用 $L^2(dx\,dz)$ 平移连续性，强度连续性用[共同白噪的条件矩展开][base]和真报告矩上盖。

取一枚距 $D_L$ 至少 $L$ 的有界外代表 $h_L$，$\|h_L\|_\infty\le C A L^3$。在[后验鞅 (5)][kernel]将均值平方改为 $M(x)M(x+v)$。第一项改成交叉核，另外两项各含一枚
$$
                     U(z)=P_t(h_L X(z))-P_t h_L\, M(z),
$$
其中 $P_t$ 表给定 $D_L$ 报告。在 $D_{L/2}$ 内用[完整壳][input]上盖 $U$，其余处用 $C(x,z)$ 或 $C(x+v,z)$ 的任意幂尾界。先按 $t$ 积分再送 $L$ 至无穷，得 (4)。

## 在零位移处保持严格高于 $p_+$ 的幂

需要的是对 (4) 的**导数**有上盖，单凭[跳核 (2)](jump.md)的函数值界不足以直接微分。现证对任意 $0<\eta<2-p_+$，
$$
              |B_t(0)-B_t(v)|\le C_\eta A |v|^{2-\eta}
                         \qquad (0<|v|\le1).                       \tag{5}
$$

先说明对每个固定整数 $N$，固定盒上的
$$
       d_L(t,v)=E\left[h_L\int_Q M(x)M(x+v)dx\right]
$$
具有至多 $C_N A L^{3N+3}$ 的 $N$ 阶强度导数上盖，$L\ge8$，$|v|\le1$。可用弱导数。对任意有限组待预测的信号读数 $A_i$，真报告鞅的乘积式为
$$
 \partial_t E\prod_i P_t A_i
   =\sum_{i<j}\int_{D_L}
       E\left[\operatorname{Cov}_t(A_i,X(z))
         \operatorname{Cov}_t(A_j,X(z))\prod_{\ell\ne i,j}P_t A_\ell\right]dz .
                                                                    \tag{6}
$$
先在有限格上使用，起始三个槽为 $h_L,X(x),X(x+v)$。对每个协方差展开两项，迭代 $N$ 次。每个新积分变量恰出现两次，分别位于**不同的条件矩因子**；原有标签既不复制也不合并，两个固定磁点及外代表始终各在不同因子内。即使 $v=0$，也不会要求一个条件矩中同时含两个重合磁点。

一个普通因子中有 $q$ 枚积分腿、至多一枚固定磁点时，对 $D_L^q$ 取二次范数，再对真报告取任意固定有限阶范数，结果为 $O_N(L^{3q/2})$。用[条件磁矩 (1)、(7)][collision]。每个标签用条件磁化的固定阶界加最近距离截于一的 $-\beta$ 次幂支付，$4\beta<3$。允许一枚固定点的原因是，将其余坐标全改为相对固定点的坐标，再将整组同移，使该点在单位盒内积分。确定性最近距离上盖不变，其余点都在 $O(L)$ 的盒内。对固定点以外各积分标签先分到单位盒，只有在同一或相邻盒才有奇性，每一组固定盒的积分按同一最近距离估计有常数上界，总盒数为 $O_N(L^{3q})$。带 $h_L$ 的因子没有固定磁点，按[同移差分 (5) 后的伴随估计](block.md)，二次范数至多 $\|h_L\|_\infty$ 乘 $2q$ 腿普通条件矩核二次范数的平方根，故只多 $C A L^3$。

对每个新变量，其所在两因子用 Cauchy 积分掉该变量，再逐变量重复，各因子最后均取全部自变量的二次范数。对外报告用 Hölder，$\sum q=2N$ 即得导数上盖。格上先用有界柱外代表，固定 $L$ 时按[报告展开][base]传递函数本身，导数上盖由测试强度变量传递。不必逐阶传递右侧等式。外代表可保持共同上界作柱逼近。固定磁点若用磨光，在空间积分的乘积里先磨光再撤去，因上述上盖不依赖两个点的位置，且后验均值是局部二次可积场，这一步同样保持导数上盖。

在略宽的强度区间内，$d_{2L}-d_L$ 的函数值是任意负幂小，见[跳核稿](jump.md)。结合高阶导数的多项式上盖，其任意固定阶导数在较小紧区间也为任意负幂小。具体对 $j$ 次导数用步长 $L^{-M}$ 的 $j$ 阶差分除以步长的 $j$ 次幂，误差由 $j+1$ 阶上盖乘 $O_j(L^{-M})$ 控制，先定 $M$ 再用函数值精度即可。因此 $D_t(v)$ 对强度的任意固定阶导数有与 $|v|\le1$ 无关的上盖 $C_N A$。

取 $d(t)=D_t(v)-D_t(0)$。由[跳核 (2)](jump.md)，$|d(t)|\le C_\eta A|v|^{2-\eta/2}$。对它用 $N$ 点一阶差分，步长 $s=|v|^{\eta/2}$，即用 $0,s,\dots,(N-1)s$ 的插值多项式在零处的导数。误差 $O_N(A s^{N-1})$，主项至多 $C_N\sup |d|/s$。取 $(N-1)\eta/2\ge2$，得 (5)。当 $s$ 不够小时直接用导数上盖。

## 精度积分

由 (5)、$\mathcal J(v)\asymp |v|^{-3}/T(|v|)$ 及无穷远上盖，可在固定强度区间交换 (1) 的两积分。略写 $W_t(v)=V_t(v)-V_t(0)$，则
$$
 \int_{t_1}^{t_2}\mathcal A_{X,H}(t)\,dt
                  =\int\mathcal J(v)[W_{t_2}(v)-W_{t_1}(v)]\,dv .
$$
对任意 $a$ 满足 $tT(a)=1$，有
$$
     \int\mathcal J(v)\left|W_t(v)-{\bf1}_{|v|<a}h(v)\right|\,dv
                                 \le C A.                          \tag{7}
$$
确实先换到 $a$ 单位。$W_t(a u)=T(a) W_1^{[a]}(u)$，$h(a u)=T(a) h^{[a]}(u)$，$\mathcal J^{[a]}(u)=a^3T(a)\mathcal J(a u)$，故可只看 $t=a=1$。在单位球内用[跳核 (2)](jump.md)的严格余量，球外用 $V_1$ 衰减、$V_1(0)$ 有界和 $\mathcal J$ 尾可积。由 (7) 的两端差即得 (2)，也允许有界权。最后一式比较用[线性估计 (3)](projection.md)。

齐次时，$W_t(r)=t^{-1}W_1(t^{1/p}r)$，于是
$$
   \int_{|v|>\lambda}\mathcal J(v) W_t(v)\,dv
          =4\pi j_p\int_{\lambda t^{1/p}}^\infty W_1(u)u^{-1-p}du.
$$
对强度求导，按 (4) 得 (3) 首式。用[跳核 (2)](jump.md)撤去 $\lambda$。依[线性估计稿](projection.md)的 Fourier 约定，$\int (1-\cos(k\cdot v))\mathcal J(v)\,dv=|k|^p/\kappa_p$，这是[逆核表示][walk]在 $p<2$ 时无二阶局部项的情形。故 $j_p=(I_p\kappa_p)^{-1}$，最后用[线性估计 (4)](projection.md)得到等号。

## 缺口

[后验核 (2)][kernel]在齐次下给 $B_t(0)=0$，只是一种无权平方积分。这里要消去的是对空间差分再按 $\mathcal J$ 加权后的积分。若该积分在一个正强度下为零，即可推出齐次二点响应为零。一般切线的带号积分、二点不可见的高阶响应仍须另行处理。

[kernel]: ../../20261211-c4-06-exterior-response/information/kernel.md
[input]: ../../20261211-c4-06-exterior-response/information/input.md
[base]: ../../20261211-conformal-locality/field/base.md
[collision]: ../../20261211-conformal-locality/field/collision.md
[walk]: ../../20261211-tangent-uniqueness/rigidity/walk.md
