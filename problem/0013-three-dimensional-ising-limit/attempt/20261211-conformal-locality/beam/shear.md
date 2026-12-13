# 远端剪切的变化迫使半阶自旋图发散

Lacia。三维最近邻、单位耦合、精确临界、零场无限体积自由态的一枚实际磁切线 $X$，磁单位取 $K_X(1)=1$。采用[远端反演 (1)–(3)](../escape/far/analytic.md)、[剪切谱与上盖](../escape/shear/projection.md)、10 [转动检测 (1)][turn]、02 [联合图 (1)][joint]、[大窗 (1)][ring]、[任意横窗 (1) 主证][profile]和[磁源消项 (2)][variance]及各自候选输入。不需要位置谱无原子。这里不处理带其它位置读数的有号流。

## 单个参数

以 $k_X(t)=k_{2,X}(t)$ 记单位无迹切向剪切的平面积分二点，$t>0$，$a_X(t)=t^4 k_X(t)$，故 $c\le a_X\le C$，对数导数各阶有界。$H_X(p)$ 表[七维变换](../escape/far/seven.md)的正轴密度，即远端反演中的 $h_X(p)$。它在正轴实解析，非负，不恒为零。下文 $p>0$ 是单个常数，设
$$
   U=J_X[(m^2+p^2)^{-1}],\qquad D=(M^2+p^2)^{1/2},\qquad
   \mathcal J=MS,\qquad L=\mathcal J/D^2,\qquad v=D\Lambda^2 U .
$$
$M,S$ 在正质量内部空间强对易，$S$ 是有号静止自旋，$\Lambda^2=\mu(x^2)$ 是内部位置方差。$L$ 的分母含质量平方。对 $H_X(p)>0$，若存在 $s>1/2$ 使得
$$
                 v\in\operatorname{Dom}|L|^s
        \quad\text{或}\quad
                 \Lambda^2 U\in\operatorname{Dom}|\mathcal J|^s ,
$$
则存在 $a_\infty>0,\gamma>0$ 使
$$
 \boxed{\qquad
           a_X(t)=a_\infty+O(t^{-\gamma})\qquad(t\to+\infty).
     \qquad}                                                       \tag{1}
$$
第二种条件蕴含第一种，因 $D^{1-2s}$ 有界。若 $P_{S\ne0}\Lambda^2 U=0$，可免除 $H_X(p)>0$ 的条件。若 $X$ 对正向伸缩回归，上述情形都有 $k_X(t)=a_\infty t^{-4}$ 于整个正轴。此时单一剪切谱是 $(a_\infty/6)\,dm$。这里不由剪切谱单独推出迹为零。

反过来，若沿 $R_i\to\infty$ 换长度单位有 $\sigma_{\log R_i}X\to Y$，且 $a_Y$ 非常数，则对每个 $H_X(p)>0$，任意 $0<\epsilon<1$ 及 $\eta>0$，
$$
  \boxed{\qquad
   \lim_{i\to\infty} R_i^{1+\eta}
       \left\|\mathbf1_{\{R_i^{1-\epsilon}\le |L|\le R_i^{1+\epsilon}\}}v
                 \right\|^2=\infty .
         \qquad}                                                   \tag{2}
$$
尤其 $\||\mathcal J|^s\Lambda^2 U\|$ 的有限阶上确界恰为 $1/2$，下侧由 02 联合图 (1)。这里未断定临界阶本身。若 $X$ 回归且 $a_X$ 非常数，可直接取自身的回归列。

## 远环两种范数

固定 $g\in C_c^\infty(0,\infty)$ 实，令 $g_R(x)=R^2g(x/R)$，$w_R=D\mu(g_R)U$。对任意 $\xi>0$ 有
$$
 \boxed{\qquad
      \|w_R\|\lesssim R^{-1/2},\qquad
      \|Lw_R\|\lesssim_\xi R^{1/2+\xi}.
      \qquad}                                                       \tag{3}
$$
第一式由 $g_R(0)=0$ 及磁源消项，
$$
       \|w_R\|^2=\langle U,(\mu((g_R')^2)-\mu(g_R')^2)U\rangle
                   \le C R^2\langle U,\mu(\mathbf1_{x\gtrsim R})U\rangle .
$$
远端反演给三次尾。第二式把 $g_R$ 在原变量中作一枚零附近为一、支撑充分小的固定光滑频率截断。去掉的部分在每个固定 Schwartz 半范数中任意次快降，故由任意横窗稿的主证处理。保留部分等于 $R^2$ 乘 $g^{(R)}(x/R)$，其中 $g^{(R)}$ 在 Schwartz 空间有界，满足大窗稿 (1) 的频率限制。取 $r<1$ 充分接近一和充分小的上盖损失，该稿给
$$
    \|D^{-1}\mathcal J \mu(g_R)U\|
                   \lesssim_\xi R^{2-1-r/2+\xi/2}
                   \lesssim_\xi R^{1/2+\xi}.
$$
所用参数 $z=p^2$ 固定，故两份质量负权可比较。

## 剪切导数的谱配对

由 10 转动检测 (1) 取线性的长度平方窗，再用远端反演，得到某个 $\gamma_0>0$ 使
$$
 \boxed{\quad
  2\Re\langle v,Lw_R\rangle
      = H_X(p)\!\int_0^\infty
            (t^2g'(t)-2tg(t))t^{-4}a_X(Rt)\,dt
                     +O(R^{-\gamma_0}).
      \quad}                                                       \tag{4}
$$
确实左边等于
$\langle U,\{\mu(x^2g'_R-2xg_R)+\Lambda^2\mu(g'_R)\}U\rangle$。
第一项是 $R^3$ 乘固定环测试，故有 (4) 的主项。第二项由 Cauchy 和概率的 Jensen 至多
$$
        \|\Lambda^2 U\|\,\|\mu(g'_R)U\|
             \lesssim R\langle U,\mu(\mathbf1_{x\gtrsim R})U\rangle^{1/2}
             \lesssim R^{-1/2}.
$$
以上误差常数和 (3) 的常数在固定紧环上只依赖有限阶测试半范数。

若 $P_{S\ne0}\Lambda^2 U=0$，则 $H_X(p)>0$。否则远端反演给环内质量 $O(R^{-3-\gamma_0})$，这与 10 [线性窗的单次采样 (3)–(4)][cubic]的严格正三次系数矛盾。此处只用无附加权的纯标量检验。

## 半阶的两面

先取 $1/2<s<1$ 的额外正则性，若给定阶更高可先降阶。则
$$
 |\langle v,Lw_R\rangle|
    \le\||L|^s v\|\cdot\|w_R\|^s\|Lw_R\|^{1-s}
    \lesssim_\xi R^{1/2-s+(1-s)\xi}.
$$
取 $\xi$ 小，代入 (4)。乘 $t^{-4}$ 后的系数为 $(t^{-2}g)'$，故 $a_X(Rt)$ 的 $t$ 导数在 $(1/2,2)$ 内有负幂小的分布界，只付固定阶数 $m$。设衰减幂为 $\gamma_1$，用宽度 $R^{-\gamma_1/(m+2)}$ 的光滑概率窗读 $t=1$，$a_X$ 的二阶对数导数有界，故 $|R a_X'(R)|\lesssim R^{-\gamma_1/(m+2)}$。沿对数轴积分即得 (1)。换单位时 $a_{\sigma_{\log R}X}(t)=a_X(Rt)$，其逐点连续性可用 10 [倾斜稿 (2) 后][tilt]的同一平面积分。回归时沿回归列代入，再以 Laplace 唯一性恢复谱。

证 (2)。选 $g$ 使 (4) 中 $a_X(R_i t)$ 的极限给出非零值。对 $0<b<1/2$，02 联合图 (1) 给 $v\in\operatorname{Dom}|L|^b$，其中质量幂 $1-2b$ 满足该稿两项严格限制。低于 $R^{1-\epsilon}$ 及高于 $R^{1+\epsilon}$ 的两段贡献分别至多
$$
 C_b R^{(1-\epsilon)(1-b)-1/2},\qquad
 C_{b,\xi} R^{1/2+\xi-(1+\epsilon)b}.
$$
先取 $b$ 充分接近 $1/2$，再取 $\xi$ 充分小，两项均趋零。故剩余频段与 $Lw_{R_i}$ 的配对有共同正下盖。由 (3) 并使 $2\xi<\eta$ 得 (2)。

[turn]: ../../20261211-ising-c4-10-replica-coupling/orbit/rotation.md
[joint]: ../../20261211-ising-c4-02-entropy/pencil/joint.md
[ring]: ../../20261211-ising-c4-02-entropy/isolate/ring.md
[profile]: ../../20261211-ising-c4-02-entropy/pencil/profile.md
[variance]: ../../20261211-ising-c4-02-entropy/front/variance.md
[cubic]: ../../20261211-ising-c4-10-replica-coupling/orbit/cubic.md
[tilt]: ../../20261211-ising-c4-10-replica-coupling/turn/tilt.md
