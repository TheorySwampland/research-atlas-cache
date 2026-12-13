# 在应力方向取商后的端点检验

Lacia，ising-max-02。固定题定模型的实际切线族，允许改变单位。采用[增长与短带 (1)–(2)](bridge.md)、[点场识别与双镜首项](spin.md)、[全奇短带选列法](../glancing/uniform.md)以及 t16w [应力质量谱 (5)–(7)][mass]、[迹波及剪切波 (3)][trace]（Git blob 126e1edca8b9、33e3d72580bc）、02 [零面应力的真空腿](../infinite/slab.md)及各自上游。取正质量翻号偶内部空间。$\mathcal R$ 表固定光轴和时间、把横坐标 $y$ 换成 $-y$ 的空间镜反射，$+$ 是真张量最高分量的字符。

## 规范

记 $U=U_X$ 为 $T_{vv}$ 真空点源去掉外部 $b^2$ 后的内部方向，取同一公共常数，等价于 $J_c1=(J_t+J_\ell/2)1$。有
$$
        \|E(t) U\|\asymp\sqrt t,\quad
        \|\mathbf1_{|S|=2}E(t) U\|\asymp\sqrt t,\quad
        U\in\mathcal I_{1/2,2}(X),\qquad \mathcal R U=U .           \tag{1}
$$
两上盖用两应力质量谱，两个下盖用 $\rho_2([cT,CT])\gtrsim T$。点源支撑由应力的无迹二阶块或 $J_c$ 的余弦支撑。沿任一变动切线子列，在固定连续快降质量窗上，$U_i$ 在极限中给 $U$ 的**非零倍数**。确实固定静止角的紧性给点源极限，非零由 (1) 及连续平台。真张量秩二的唯一性按双镜首项。只需这条射线，不用证明系数相同。换单位时该射线也保持，物理尺度和 $M,\Lambda$ 的倍率互逆。

用 $L(r)=\mathbf1_{\Lambda\le r}, E(t)=\mathbf1_{M\le t}$。令 $P_j(r)$ 为 $L(r)$ 与 $|S|\le j$ 的真交投影，$2\le j<\infty$，也允许再限 $\mathcal R$ 的任一字符。若讨论负字符，以下在目标空间取商时仍可用正字符的 $U$，最佳系数总是零。设
$$
      d_j(t)=\sup_X\sup_{\|v\|\le1,\ P_j(1)v=v}
             \inf_{\alpha\in\mathbb C}\|E(t)(v-\alpha U_X)\| .
$$
用 $P_\infty(r)=L(r)$ 定义 $d_\infty$，无自旋限制。

## 固定 $j$ 的二分

以下两个情形恰有一个发生。

1. 存在 $C,\eta>0$ 使 $d_j(t)\le C t^{1/2+\eta}$，$0<t\le1$。常数统一于题定切线族。
2. 某条实际切线 $Y$ 有 $|S|\le j$ 的偶点源 $w$，在规定的反射字符内，且
   $$
       \boxed{\qquad
          w\notin\mathbb C U_Y,\qquad
          \inf_{\alpha}\|E(t)(w-\alpha U_Y)\|\le C\sqrt t
                                        \quad(t\ge1).
       \qquad}                                                       \tag{2}
   $$
   允许系数随 $t$ 改变。特别 $\|E(t)w\|\le C\sqrt t(1+\log t)$，但未得到不取商的共同半阶。

证明第二项排除第一项。取实偶 Schwartz 窗 $\chi(0)=1$，余弦原像支在 $[-1,1]$。对 (2) 的最佳系数 $a_t$，由 (1) 在小带比较两者得 $|a_t-a_{2t}|\le C$。同理可比中间倍率，给上面的对数上盖。对 $s\downarrow0$ 取
$$
                       v_s=\chi(sM)(w-a_{1/s}U).
$$
此波属于 $P_j(s)$，负字符时 $a=0$。在 $M\le1/s$ 直接用 (2)，每个更高二幂段 $M\le 2^k/s$ 另付 $C(k+1)$ 倍该段平方根上盖，可由 $\chi$ 吸收。故 $\|v_s\|\le C s^{-1/2}$。在一个固定有限带 $E(t_0)$，$w$ 与应力的距离为正。$v_s$ 在同带的距离趋于它，因为乘 $\chi-1$ 的误差 $O(s^2(1+|\log s|))$。换单位，$d_j(st_0)\gtrsim\sqrt s$，与第一项矛盾。

## 在小长度选纪录

若第一项失败，取 $q_i=1/2+\epsilon_i$，$\epsilon_i\downarrow0,\ q_i<3/4$。在某段 $[s_i,1]$ 上 $d_j(t)/t^{q_i}$ 的上确界趋无穷，选 $r_i$、切线、单位波达到上确界的固定比例。换单位到长度 $r_i$、质量一，记实际切线为 $X_i$，将输入除以在质量一带与应力的距离，得到 $x_i$。由 (1) 和纪录选择，
$$
 \begin{gathered}
      P_j(r_i)x_i=x_i,\quad
           \operatorname{dist}(E_i(1)x_i,\mathbb C E_i(1)U_i)=1,\\
      \|x_i\|\le C r_i^{-q_i},\qquad
      \|E_i(t)(x_i-a_{i,t}U_i)\|\le C t^{q_i}
                         \quad(1\le t\le R_i=1/r_i) .
                                                                    \tag{3}
 \end{gathered}
$$
第三个上盖可取 $o(r_i^{-q_i})$，这里不需要。末行因 $r_i t$ 仍在纪录范围，$a_{i,t}$ 为最佳系数。由 (1) 得
$$
       |a_{i,t}-a_{i,1}|\le C(1+\log t)t^{\epsilon_i},\qquad
       |a_{i,1}|\le C(1+\log R_i)R_i^{\epsilon_i}.
$$
置
$$
                  w_i=x_i-a_{i,1}\chi(r_i M_i)U_i .
$$
其长度仍至多 $r_i$，质量图上的共同上盖为
$$
  \|E_i(t) w_i\|\le
      C (1+t)^{1/2+\epsilon_i}(1+\log(2+t))
                                   \qquad(t>0).                     \tag{4}
$$
在 $1\le t\le R_i$ 用 (3)，换去 $\chi$ 的误差至多
$C (t/R_i)^2\sqrt t\,(1+\log R_i)R_i^{\epsilon_i}$，这也满足 (4)，且对固定 $t$ 趋零。大端直接用全波范数。故按固定角短带紧性，在极限实际切线 $Y$ 上得同字符点源 $w$。用一枚在 $[0,1]$ 为一、支至二的连续窗，极限中与应力的距离仍至少一，因原序列在质量一带的距离趋一。$U_i$ 沿所取列强趋非零倍应力。对每个 $t\ge1$，在质量 $2t$ 取 (3) 的系数减去 $a_{i,1}$，这份差在固定 $t$ 下有界。用支至 $2t$ 的平台取极限即得 (2)。特别未把可能含原子的锐质量投影当作跨切线强连续算子。

## 当只有真张量的二阶静止行

取 $j=2,\mathcal R=+$，(2) 会给 $\mathcal I_{1/2+\epsilon,2}$ 中应力以外的另一份真张量，对任意小 $\epsilon>0$ 皆然。这与[双镜首项的推论](spin.md#应力的已知一维块)矛盾。故有统一 $\eta>0$，对 $ur\le1,\ P_2(r)v=v$ 的此字符真交，存在与 $u$ 无关的系数 $c(v)$ 使
$$
 \boxed{\quad
      |c(v)|\le C\sqrt r\|v\|,\qquad
      \|E(u)(v-c(v)U)\|\le C(ur)^{1/2+\eta}\|v\|.
 \quad}                                                             \tag{5}
$$
确实比较 $u$ 与 $u/2$ 的最佳系数，差至多 $C(ur)^\eta\sqrt r\|v\|$。按二幂求和，与任一中间倍率相容。该极限是线性泛函，在长度嵌套下相容。若输入只有 $|S|<2$，(1) 的第二个下界迫使 $c(v)=0$。对 $J_c\chi(M)$ 有 $c=\chi(0)$，由 (1) 直接验证。此证明只用固定自旋紧性，不需增强的弱零下界。

[mass]: ../../20261211-conformal-locality/choice/comparison/mass.md
[trace]: ../../20261211-conformal-locality/shellflux/bridge.md
