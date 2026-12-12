# 同一齐次场读取相隔任意倍率的局部输运速度

继续用[临界热方向](thermal.md)的符号与候选前提。另用 t13s [任意实场交叉比 (3)](../../20261211-tangent-uniqueness/box/posterior.md)、[零场内外混合](../../20261211-tangent-uniqueness/fk/mixing.md)、[热秩一 (2)](../../20261211-tangent-uniqueness/thermal/rank.md)。本页比较原格上固定短键的速度，目标是把转换两种磁单位时需要的热单位单独列出。所有原格观测都在题定临界自由态上作有限支撑实指数倾斜或取其单调极限。

## 两个尺度的局部性

令 $e=\{0,e_1\}$，$\varepsilon=\sigma_0\sigma_{e_1}$，$g_r=\sqrt{G(0,\lfloor r\rfloor e_1)}$，$p_r=P(1,r)$，$d_r=(r^3g_r)^{-1}$。这里用 $B_r$ 表以零为心的最大范数格盒。若两份有限实场 $h,h'$ 在 $B_R$ 上相等，且共同的实场在 $B_r$ 上逐站绝对值不超过 $C_0d_r$，$R\ge C r\ge C^2$，则
$$
 \boxed{\begin{aligned}
     |E_h\sigma_0-E_{h'}\sigma_0|&\lesssim g_R,\\
     |E_h\varepsilon-E_{h'}\varepsilon|
                            &\lesssim_{C_0} p_r\,g_R/g_r .
 \end{aligned}}                                                     \tag{1}
$$
两份场可有任意符号，不要求中间环带 $B_R\setminus B_r$ 上的共同场小。仅在后面代入齐次场时用正号。

第一式由固定 $B_R$ 外壳时全正与全负的有序夹逼及 DSS 即得。为证第二式，先对任意给定 $B_r$ 外记录证明
$$
          |E_h[\varepsilon\mid\partial B_r]-G(0,e_1)|
                                   \le C_{C_0} p_r .                \tag{2}
$$
可令最外层固定，盒内从外至内按二幂壳补场。零场且只给定外层记录时由热秩一 (2) 的外端上盖成立。对半径 $l$ 量级的一壳，设补入该壳前的实概率相对零场的密度为 $F$，它只读该壳之外，$F\ge0,EF=1$。可包括外层的归一指标。令 $Y$ 为该壳磁场读数。补场前后密度差为
$$
           W=F\left(e^Y/E[F e^Y]-1\right).
$$
有 $E|W|\lesssim_{C_0} d_r l^3g_l$。关键是 $E|W|$ 只需沿补场参数求一次导，右端即为该壳的中心化线性读数一阶范数。其方差由 DSS 逐项上盖和二点行和给出
$$
                 E|W|\le\int_0^1
                    \sqrt{\operatorname{Var}_{F,tY}Y}\,dt
                           \lesssim C_0 d_r l^3g_l .               \tag{3}
$$
此式对**所有壳**直接成立，包括紧邻外边界的壳。这里用给定外壳后的自由内图加实场，零场协方差由 GKS 上盖到全格。这一证明无需把相邻记录当成有缓冲的外部记录。

$W$ 只读 $B_l$ 以外，热秩一的第二个上盖给
$$
              |E[(\varepsilon-G(0,e_1)) W]|
                           \lesssim p_l C_0d_r l^3g_l .
$$
最内固定大小盒按 $p_l\asymp1$ 处理。由 $p_l/p_r\lesssim (r/l)^D$、$g_l/g_r\lesssim (r/l)^\beta$ 且 $D+\beta<3$，各壳总和为 $O_{C_0}(p_r)$。这证明 (2)。

由任意实场交叉比，给定 $\partial B_R$ 的各种外记录时，$\partial B_r$ 的边际相对同一基准的对数密度绝对值至多 $C g_R/g_r$。两份场给该边际的总变差因此同阶或更小。由最近邻 Markov 性，给定 $\partial B_r$ 后，两份场对 $\varepsilon$ 的预测是同一个函数，减去 $G(0,e_1)$ 后由 (2) 一致上盖。相乘得到 (1) 第二式。

## 平台源与齐次仪表

记 $m(H)=E_H\sigma_0$、$e(H)=E_H\varepsilon-G(0,e_1)$ 为齐次正场下的真实原格读数，令
$$
           A(H)=e(H)/m(H),\qquad s=s(H)=(H m(H))^{-1/3}.
$$
按齐次正场与热首项的上游输入，
$$
           H\asymp d_s,\qquad m(H)\asymp g_s,\qquad
           e(H)\asymp p_s,\qquad A(H)\asymp p_s/g_s .
$$
令 $h$ 在 $B_R$ 上恒等于 $H$，其余站取任意非负实值。若 $H$ 足够小且 $R\ge C s(H)$，则由 (1)
$$
    \boxed{\quad
       \frac{E_h\varepsilon-G(0,e_1)}{E_h\sigma_0}
                  = A(H)\,[1+O(g_R/g_s)] .\quad}                  \tag{4}
$$
若 $0\le h\le H$ 在全体站成立，则由[实流单调 (1)](real.md)，误差只能非正。无限齐次场以非负场单调耗尽，因 $m,e$ 都单调有界，(1) 可以传入。把两份场都取成任意有限平台或者其非负耗尽，也能直接用相同的误差比较。这里的 $H$ 取同一真实强度，允许不同平台半径之比无界。

## 两种实际格距的速度换算

取紧支非负光滑平台 $v$，在 $B_2$ 等于一，且 $0\le v\le1$。用[热方向](thermal.md)的 $w_R,u_R,\lambda_R$，定义
$$
       c_R=u_R/R^3,\qquad
       D_R(t)=\frac{\lambda_R}{u_R}
                   B_{e_1,0}(t w_R),\qquad t>0 .
$$
下标顺序表示用零站磁化作除数。对任何两份正实宽度 $r,R$ 和同一 $H>0$，若 $H$ 足够小且 $C s(H)\le\min(r,R)$，则
$$
 \boxed{\qquad
   \frac{D_R(H/c_R)}{D_r(H/c_r)}
           =\frac{\lambda_R/u_R}{\lambda_r/u_r}
             \left[1+O\left(\frac{g_R+g_r}{g_{s(H)}}\right)\right].
       \qquad}                                                      \tag{5}
$$
直接由 (4) 取比值。可令 $s(H)$ 取 $\min(r,R)$ 的任一固定小于一的正幂量级，于是误差在全部倍率上为严格幂小量。该式把**两份真实格距**的局部高强度速度都移到同一原格齐次读数。它不允许把两边的 $H/c$ 同时换为同一个固定有限强度。

在每条实际切线上，沿固定 $t>0$ 得到的 $D_R(t)$ 极限可用该切线的热插入和磁化读出。分子由单键连续插入传递。分母 $u_R E_{tW}\sigma_0$ 可用矩展开逐阶传到点。具体地，各阶首先把磁标与点及彼此分离，给定分离紧集时使用分离核收敛。其余近碰撞带由零场 Wick 上盖和严格滑动幂控制，含指定点的磁对积分在半径 $l$ 内至多 $C l^{3-2\beta}$。所有阶的总展开在复紧集一致可和，因含指定点的一对先付 $u_R E_0[\sigma_0 X_R(v)]\lesssim1$，其它各对由 $E X_R(v)^2\lesssim1$ 控制。实轴分母的正下盖见热方向稿 (4) 之后。因此 (5) 也说明了强度和格距两重极限中还需补的部分。
