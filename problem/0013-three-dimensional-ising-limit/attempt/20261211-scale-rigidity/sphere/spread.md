# 从小片能量到位置交换子的改进

采用[许多小片 (1)–(5)](mass.md)、07 [闭型 (1)–(2)][form]、t16v [标记传播 (2)][prop]、[跳率 (1)–(2)][rate]与[位置乘子 (3)][axis]、t16x [换参考和单位][band]及各自候选前提。$K$ 是标记生成元，$S_t=e^{-tK}$，$y$ 是真实标记位置，标记型记为 $\mathfrak h$。本页的 $p\in(1,3/2)$ 为严格自由壁臂幂，$\tau=(3-2p)/3$。则对全部标记向量 $G$，$y G$ 在二次空间时有
$$
    \boxed{\quad
       \|[y,S_t]G\|
           \le C t^{1-\tau}\|G\|^{1-\tau}
                            (t\|G\|+\|y G\|)^\tau .
          \quad}                                                    \tag{1}
$$
这把[整数幂稿 (3)](../lacunary/cone.md)的位置指数从任意 $\delta<2p-2$ 提到 $1-\tau=2p/3$。不主张一阶交换子有 $Ct$ 算子上盖。

## 固定距离的跳配对

令 $\mathcal N_t(v)^2=\|v\|^2+t\mathfrak h(v)$。当 $0<t\le R$ 时，记
$$
   J_R(F,G)=E\iint_{R\le|y-z|<2R}
                   k(y,z)|G_y||F_z|M(dy)M(dz).
$$
两个槽都跟随参考改变。由 $M'=b^2 M$，$v'=v/b$，$k'=k/(b(y)b(z))$，上式不变。单槽平方乘 $k M M$ 无此不变性，下面只在选好局部参考后才作 Cauchy。得到
$$
      J_R(F,G)\le
           C R^{-1}(R/t)^\tau\mathcal N_t(F)\mathcal N_t(G).
                                                                    \tag{2}
$$
而且两个 $\mathcal N_t$ 的参数可独立取 $t_1,t_2\le R$，把 $(R/t)^\tau$ 相应换为 $[(R/t_1)(R/t_2)]^{\tau/2}$。

证明时将一枚尺度 $R$ 方片加宽到覆盖相应的两端，乘两槽以同一非负光滑截断 $\chi_i$，片心取 $R$ 网格。截断在所需区域为一、斜率 $O(1/R)$、重叠有界。对固定一对位置，总有至少一片同时保留。由[位置乘子 (3)][axis]，
$$
        \sum_i\mathfrak h(\chi_i v)
                    \le C[\mathfrak h(v)+R^{-1}\|v\|^2] .
$$
取有限组独立随机符号，$\sum_i\pm\chi_i$ 的上确界与斜率按重叠给出，先取均值再增大组数即可。$\sum_i\|\chi_i v\|^2\le C\|v\|^2$ 同样成立。

对每一片用片心正高度参考，换 $R$ 为单位。此时两端在固定紧集且互隔至少一，核有确定上界。按 $F_z,G_y$ 作 Cauchy，单槽平方代价由[小片稿 (2)](mass.md)取 $b=1$、$t_i/R$ 控制，另一端的固定片由常数个单位方片覆盖。换回时整份跳型乘 $R^{-1}$，因为标记生成元在新单位是 $RK$ 的酉搬移。对片编号再作 Cauchy 并用上一段的型和，得 (2)。

如果 $G$ 槽只在 $|y|\le l$ 取值，$t\le l\le R$，则另有
$$
    J_R(F,\mathbf1_{|y|\le l}G)
          \le C R^{-1}(R/t)^\tau
                         (l/R)^{1-\tau}\mathcal N_t(F)\mathcal N_t(G).
                                                                    \tag{3}
$$
此处只用原点附近一枚尺度 $R$ 的片，尖指示不放入型内。在 $G_y$ 平方端只用原上盖。在 $F_z$ 平方端，另一个位置变量 $y$ 只有 $l$ 的宽度。故小片稿取 $b=l/R$，得到 $(l/R)^{2p-1}(l/t)^\tau$，相对于原平方上盖省 $(l/R)^{2p-1+\tau}$。平方根正是 $(l/R)^{1-\tau}$。

## 热传递的近远分解

取 $\|G\|=\|F\|=1$，置 $S=t+\|yG\|$。用任一有界实位置权 $f$，Lipschitz 常数不超过一。对 $0<u<t$ 记 $G_u=S_u G$、$F_{t-u}=S_{t-u} F$，则
$$
 \begin{aligned}
 \mathcal N_t(G_u)&\le C\sqrt{t/u},\qquad
 \mathcal N_t(F_{t-u})\le C\sqrt{t/(t-u)},\\
 \|y G_u\|&\le C S .
 \end{aligned}                                                      \tag{4}
$$
前两项用谱，最后一项用[标记传播 (2)][prop]的一次位置权，基准半径取 $t$。对 $\langle F_{t-u}, f G_u\rangle$ 作 $u$ 导数，按闭型只有跳项，绝对值至多
$$
     E\iint k(y,z)|f(y)-f(z)|
        |\overline{F_{t-u}(y)}G_u(z)
                 -\overline{F_{t-u}(z)}G_u(y)|\,M(dy)M(dz) .
                                                                    \tag{5}
$$
在近端两项必须合并。可先在时间内紧段按型微分，各项按下文的绝对界传递。两端用强连续及 $f$ 有界。

对 $|y-z|\le t$，用尺度 $t$ 的正窗参考换单位。对任一槽 $v$，跳差平方由 $C(\mathfrak h(v)+t^{-1}\|v\|^2)$ 上盖，因势的上确界至多 $C/t$。对有 $|f(y)-f(z)|^2$ 权的单槽平方，用[跳率 (1)][rate]逐档得
$$
     E\iint_{|y-z|\le t} k(y,z)|f(y)-f(z)|^2|v_y|^2 M_y M_z
                \le C(t^2\mathfrak h(v)+t\|v\|^2).
$$
故将 (5) 写成两份单槽差，按 Cauchy 得近段至多 $C t/\sqrt{u(t-u)}$。闭型乘法合法性见有界乘子稿。

在 $t\le R\le C S$ 的二幂距离上，用 (2)、(4) 和 $|f(y)-f(z)|\le2R$，每档费用至多
$C(R/t)^\tau t/\sqrt{u(t-u)}$，求和得 $C(S/t)^\tau t/\sqrt{u(t-u)}$。在 $R>S$ 的远档还需衰减，取 $l=\sqrt{RS}$。

* 对 $|y|\le l$ 的 $G_u$ 用 (3)，多付的因子为 $(S/R)^{(1-\tau)/2}$。
* 对 $|y|>l$ 的 $G_u$，以 $0\le\chi\le1$ 在 $|y|\ge l$ 为一、$|y|<l/2$ 为零且斜率 $C/l$ 的截断代替指示作上盖。令 $t_2=t(S/l)^2$。由 (4) 及[位置乘子 (3)][axis]，
  $$
       \mathcal N_{t_2}(\chi G_u)^2
          \le C (S/l)^2+C t_2(u^{-1}+l^{-1})
          \le C(S/l)^2 t/u .
  $$
  用 (2) 的两参数版本，连同 $t_2$ 的代价合计省 $(S/l)^{1-\tau}=(S/R)^{(1-\tau)/2}$。

两处所列因子都乘在未求和的每档上盖上。关键是 $(1-\tau)/2=p/3>\tau$，所以远端仍按 $C(S/t)^\tau t/\sqrt{u(t-u)}$ 求和。对 $u$ 积分，得 $|\langle F,[f,S_t]G\rangle|\le C t(S/t)^\tau$。将 $f$ 取单个坐标的有界截断再去掉，按 (4) 传递，最后恢复 $\|G\|$ 即得 (1)。

## 对虚移首态的改进

在[实幂截断 (1)–(5)](cutoff.md)中以 (1) 取代输入的标记交换子。该稿的 $p$ 恢复为水平动量模，此处另以 $p_*$ 表壁臂幂。则其中 $\delta$ 可取 $2p_*/3$。特别对任一 $\lambda\le3/2-\epsilon_0$ 的族及任意 $\eta<p_*/3$，
$$
        s\langle A-|\mathbf P|\rangle_{U_s/\|U_s\|}
                                   \le C_{\epsilon_0,\eta}s^\eta . \tag{6}
$$
先固定充分接近一的 $q<1$ 且 $q+1/2-\lambda$ 留有正间距。按[实幂稿 (1)](cutoff.md)即得。仍未达到 $O(s)$。本页及小片稿是本端新推导，未独立通审全部闭型和能量测度输入。

[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[prop]: ../../20261211-tangent-uniqueness/harnack/rotation/propagation.md
[rate]: ../../20261211-tangent-uniqueness/harnack/rotation/rate.md
[axis]: ../../20261211-tangent-uniqueness/harnack/rotation/axis.md
[band]: ../../20261211-ising-kac-fold/mirror/band.md
