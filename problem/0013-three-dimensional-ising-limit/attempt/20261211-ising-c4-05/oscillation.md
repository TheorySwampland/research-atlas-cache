# 任意固定底面下的全记录相对影响

**条件推导，ising-c4-05。** 在[半环收缩](annulus.md)的固定底面模型中，不要求底面第一层场 $h$ 同号。用 $\Sigma_r=H\cap\partial Q_r(0)$，$z_r=(0,0,r)$。记 $\Gamma_h$ 为给定场的截断二点。若 $R\ge C_0 r$，定义
$$
     b_h(r,R)=\Gamma_h(z_r,z_R)/(g_r g_R).
$$
对只读 $H\setminus Q_{M R}$ 的任意可积 $F$（$M$ 取充分大固定整数），
$$
 \boxed{\quad
  \operatorname{osc}_{u} E_h[F\mid\Sigma_r=u]
                 \le C E_h|F|\, b_h(r,R) .\quad}                    \tag{1}
$$
对内外两组任意图样，其联合概率与边际概率乘积之比因而与一相差至多 $C b_h(r,R)$。这里 $b_h$ 对 $r,R$ 各自的任何固定倍更换仍在大分离比范围内时可比，来自内区 Harnack。

对全正底面 $h=\beta_c$，$b_h(r,R)\asymp(r/R)^3$，由[全正壁 (1)](positive.md)得出。进一步，在第一层任意增加非负场，包括对任意子集硬钉正，仍有
$$
       \operatorname{osc}_{u} E[F\mid\Sigma_r=u]
                    \le C E|F|(r/R)^3.                             \tag{2}
$$
振幅只比较实际许可的记录。点态高斯化、幂律和共形协变均不在前提中。

## 外壁记录的单站差

令 $W_F(w)=E_h[F\mid \Sigma_s=w]$，选 $s=\lfloor R/4\rfloor$。取 $M$ 足够大，原格实场赔率参照[图样比较 (4)](../20261211-tangent-uniqueness/fk/mixing.md)给
$\sup_w E_h[|F|\mid\Sigma_s=w]\le C E_h|F|$。写 $W_z$ 为 $F=\sigma_{z_R}$ 时的预测。对任意单站正翻号，
$$
      |\nabla_i W_F(w)|\le C E_h|F|\,
                                   \nabla_i W_z(w)/g_R .           \tag{3}
$$
确实，固定 $\Sigma_s$ 后，外部域为 $H\setminus Q_s$，翻号只改变 $i$ 在域内的若干邻站 $e$ 的场。在线性插值中的任一参数，给定 $S_e(\lfloor c s\rfloor)$，单点条件磁化振幅至多 $a_e(\lfloor c s\rfloor)$。故与 $F$ 的协方差绝对值至多此量乘 $CE_h|F|$。与 $\sigma_{z_R}$ 的协方差由[贴壁式 (1)](wall.md)和清洁 Harnack 链至少为 $c' g_R a_e(\lfloor c s\rfloor)$。在此使用半环的内壁版本，外域不截断。该证明在距内壁 $s/100$ 内只用内立方和底面的几何，删去外立方对其无影响；通往 $z_R$ 的路径可在距内立方固定正比例的区域按先上行再横移实现。场均至多 $6\beta_c$。各邻站求和再作参数积分即得 (3)。

$C E_h|F| W_z/g_R\pm W_F$ 都是递增函数。给定 $\Sigma_r$ 后，$\Sigma_s$ 的分布随 $u$ 递增，且这张中间壁分隔 $F,z_R$ 和 $\Sigma_r$。故单调耦合与[两段比较 (7)](second.md)给 (1)。对非有序的两张 $u$ 用逐点最小者和逐点最大者夹住，两次比较即可，常数可放宽一倍。只读内壁内部记录的版本由再条件化直接得到。

## 增加非负场

先取有限正场，令两端分别为 $\Sigma_r$ 与 $F$ 的有限支撑。两组端点各自在组内取全正或全负。对数交叉比在全正底面下至多 $C(r/R)^3$，由 (1) 及充分大的 $C_0$。按 t13s [同号场式 (4)](../20261211-tangent-uniqueness/entropy/mass.md)，任意增加非负场后此上盖保留。端点本身的场不影响交叉比。因为两组自旋表是对数超模的，同序的两对记录的对数交叉比夹在零与这个极端值之间，任意两对记录用逐点上下确界或分作两次有序变化。将 $F$ 的支撑图样求和便得 (2)。先令额外场趋于无穷，再用可积逼近，可用同一个常数。该结论没有要求其它位置随端点同时改场。

## 对偶的下盖

在全部记录的概率比比较中，任意 $|h|\le\beta_c$ 下 $b_h(r,R)$ 这一量级也必要。把 $z_{2MR}$ 处自旋投影到以它为中心、半宽 $c R$ 的小盒壁，取 $c$ 小。所得 $F$ 读 $Q_{MR}$ 外，范数至多 $C g_R$。由[两段比较 (7)](second.md)及 Harnack，
$\operatorname{osc}_{u} E_h[F\mid\Sigma_r=u]\gtrsim g_R b_h(r,R)$。若两端记录的联合密度与一相差至多 $\delta$，则任何这样的 $F$ 给振幅至多 $2\delta E_h|F|$。这证明下盖。
