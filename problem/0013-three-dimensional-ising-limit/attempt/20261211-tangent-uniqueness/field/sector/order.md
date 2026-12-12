# 固定角度下两枚切线的比较

保留 10 端[实源包络 (1)–(5)](../../../20261211-ising-c4-10-replica-coupling/tilt/envelope.md)及[反向转动磁源 (1)](curve.md)的候选输入。下文体窗取有界紧支。$Q_Z$ 为场 $Z$ 的远端磁荷，$K_Z$ 为零场径向二点，$H_Z(f)=Q_Z(f)-DQ_Z(f)[f]$。允许对每枚实际切线各自改变场单位。

## 强度的余量

给定 $0<t<1/2$，有常数 $\epsilon_t,\eta_t>0$。对任意两枚这样的场 $X,Y$，若 $K_X(r)\le\epsilon_t K_Y(r)$ 对所有 $r>0$ 成立，则对全部实源 $h\ge0$、$|v|,|v'|\le t h$ 有
$$
   \boxed{\quad
        \Re Q_X(h+\mathrm i v')
                   \ \ge\ \Re Q_Y(h+\mathrm i v)+\eta_t H_Y(h).
          \quad}                                                   \tag{1}
$$
两边的相位可分别选择。$\epsilon_t$ 可随 $t\uparrow1/2$ 衰减，尚未接近一。

先加强实源稿 (2)。记 $E_Y$ 为其三次直径能量。任取固定 $A\ge2$，存在 $0\le w\le f$ 使
$$
   |w|\ge Q_Y(f)+\frac{1-A^{-2}}{2}H_Y(f),
                \qquad E_Y(w)\le C_A H_Y(f).                         \tag{2}
$$
确实，沿用实源稿 (4) 的两块 $B=\{D Q_Y(f)<1/2\}$ 及 $B^c$，有
$E_Y(f_{B^c})+Q_Y(f_B)\le C H_Y(f)$。其中导数指相对 Lebesgue 测度的密度。把稿中 $f_B/2$ 换成 $f_B/A$，取 $\nu\le f_B/A$ 使 $|\nu|=Q_Y(f_B/A)$，$E_Y(\nu)\le C|\nu|$。则 $w=f_{B^c}+A\nu$ 有所需能量界，由实荷次可加有 $|w|\ge A Q_Y(f/A)$。射线表示每一项满足
$$
   \frac1{1+x/A^2}-\frac1{1+x}
      \ge (1-A^{-2})\frac{x}{(1+x)^2}.
$$
这即给出 (2)。也可先原格上按同样步骤取权，再沿实源稿的传递取极限。

令 $c=(1+t^2)^{-1/2}$，$f=h/c$。从 $Y,f$ 取 (2)，用 $X$ 的实荷下界及 $E_X\le\epsilon_t E_Y$，
$$
  Q_X(h)\ge c|w|-C c^3 E_X(w)
       \ge c\left[ Q_Y(f)+
                 \left(\frac{1-A^{-2}}2-C C_A c^2\epsilon_t\right)H_Y(f)
            \right].
$$
先使 $(1-A^{-2})/2>2t^2$，再取 $\epsilon_t$ 充分小。由[角度界 (1)](curve.md)两侧及 $H_Y(h)\le c^{-1}H_Y(f)$ 即得 (1)。最后一式直接逐项比较射线表示。

## 一个不能越过的角度

允许比较同一相位时，若对某 $t>1/\sqrt3$ 有
$$
      \Re Q_X(h+\mathrm i v)\ge \Re Q_Y(h+\mathrm i v)
                  \qquad (h\ge0,\ |v|\le t h) ,                     \tag{3}
$$
则这两场已经同律。实际上只用逐窗同向 $v=\lambda h$ 及任意充分小的正强度。固定一窗，若 $Q_X(z h)-Q_Y(z h)$ 在零的首个非零幂为 $n$，则 $n\ge3$，因一次系数同为 $\int h$，且是奇函数。实系数在正轴上为正，但在 $0<\arg z<\arctan t$ 内必有 $\cos(n\arg z)<0$，矛盾。故全部非负窗的实磁荷相同。[磁荷恢复](../../transport/charge.md)给全场律相同。

若已知三次项相同，(3) 的阈值可立即降到 $\tan(\pi/10)<1/2$。这未能直接与 (1) 拼接。因 (1) 要先调小场单位，三次项也随之变化。尚未给出同单位的比较或三次项选择。
