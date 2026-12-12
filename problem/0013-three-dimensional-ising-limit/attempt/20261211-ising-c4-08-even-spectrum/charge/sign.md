# 一枚磁方向的有号剪切检验

Lacia，ising-c2-08。模型、记号及候选前提同[最佳比例 (1)–(3)](variance.md)，实剪切读数同[两参数核 (1)](mellin.md)。回归时另用 02 [磁谱导数的可积性 (2)](../../20261211-ising-c4-02-entropy/front/balance.md#磁谱对数导数的可积性)。以下只用单磁子空间的一枚方向测试迹余项。它在低质量端和高质量端取相反的符号。

## 两个正实读数

置 $q_z(u)=u^2/(u^2+z)$，取概率与其均值
$$
          d\omega_z(u)=R_z(u)^3d\rho_X(u)/N_z,\qquad
             \bar q_z=\int q_z\,d\omega_z=\delta_z/3 .
$$
令 $A_X(z,s)=2\int r^{-2}d\Gamma_{z,s;X}(r)$ 为有号剪切谱的实矩。注意 $A_z=A_X(z,z)/(4N_z)$。定义
$$
     \boxed{\quad
       \eta_X(z)=
       2\operatorname{Var}_{\omega_z}(q_z)+
       \frac{(1-\bar q_z)A_X(z,z)
             +z\,\left.\partial_s A_X(z,s)\right|_{s=z}}{4N_z}.
           \quad}                                                    \tag{1}
$$
偏导只取一槽。下式是完整 C 的充分条件，
$$
                \eta_X(1)\le0\qquad\text{每枚实际切线}.               \tag{2}
$$
这只要求剪切矩及其一阶实导数的一项比较。还有一个较弱的充分条件，对每枚实际切线有 $\eta_X(1)\le(1/3+\epsilon_0)V_X(1)$，其中 $V_X(z)$ 是最佳比例后的余方，$\epsilon_0>0$ 可只按共同磁上、下盖选定。$V_X(z)$ 也可用相同的两份剪切读数计算，由 $V_z=e_z+\partial(\delta_z-2e_z)-e_z^2$ 及对称性即知。这里未得到 (2) 或该弱式的一般上盖。

## 方程

在 02 的 $\xi,T,W$ 记号中写 $W_\perp=W+e_z\xi$。令 $q_z(M)=H/(H+z)$。由 $\langle\xi,T\rangle=N_z A_z$ 有
$$
       W_\perp=T-A_z\xi+2(q_z(M)-\bar q_z)\xi .
$$
因此
$$
 \begin{aligned}
       \eta_X(z)
          &=\frac{\Re\langle(q_z(M)-\bar q_z)\xi,W_\perp\rangle}{N_z},\\
       \rho_z:=\partial A_z+A_ze_z
          &= \frac{\Re\langle T-A_z\xi,W_\perp\rangle}{N_z}
           =V_z-2\eta_X(z).
 \end{aligned}                                                       \tag{3}
$$
首式中配 $T$ 的项是
$\Re\langle J[(q_z-\bar q_z)R_z],\kappa U_z\rangle/(4N_z)$。用
$(q_z-\bar q_z)R_z=(1-\bar q_z)R_z-zR_z^2$
及剪切矩的对称性即给 (1)。第二式用最佳比例稿 (3) 前的极化恒等式。特别，若只知道 $W$ 的**磁投影**与 $\xi$ 共线，首式已为零，不必消去非磁重数。

记 $r_z=\delta_z-2e_z$。代入最佳比例稿 (3) 得
$$
          \boxed{\quad
           \partial e_z+(1-r_z)e_z+2V_z=6\eta_X(z).
          \quad}                                                     \tag{4}
$$
同稿已证
$$
       B_X(x,y)=\exp\!\left(-\int_y^x (1-r_{e^v})\,dv\right)
             \le C_*e^{-(1-\delta_+)(x-y)}\qquad(y\le x).
$$
故 $e_{e^x}$ 恰为 $6\eta_X(e^y)-2V_{e^y}$ 乘 $B_X(x,y)$ 从负无穷到 $x$ 的积分。若 (2) 对所有实际切线成立，用单位换元得 $e_z\le0$ 于所有正参数，排除严格正回归压力。同样结论在 $\eta_X\le V_X/3$ 时成立。

## 不变回归的正号

若完整 C 失败，使用同一回归测度 $\mathfrak m$。由 $\partial e=(e+\partial\delta-E)/2$，$\partial e$ 在单位参数可积。用 (4) 和 $r$ 有界，得 $\eta_X(1)$ 同样绝对可积。定义
$$
          a(X)=\int_0^\infty B_X(v,0)\,dv,\qquad
          1\le a(X)\le C_a:=C_* /(1-\delta_+) .
$$
下界用 $r\ge0$。在上述过去流公式取 $x=0$ 后按 $\mathfrak m$ 积分。由于指数支配和绝对可积性，可以换序。取 $Y=X^{[e^{y/2}]}$，则 $B_X(0,y)=B_Y(-y,0)$。由不变性，
$$
 \boxed{\qquad
      6\int a(X)\eta_X(1)\,d\mathfrak m(X)
        =\int e_X(1)\,d\mathfrak m(X)
                  +2\int a(X)V_X(1)\,d\mathfrak m(X)>0 .
       \qquad}                                                       \tag{5}
$$
因此 $\epsilon_0=1/(12C_a)$ 可用于前述弱式，否则将有
$\int e_X(1)\le\frac12\int V_X(1)\le\frac12\int e_X(1)$，与严格正性矛盾。式 (5) 是有界正权下的精确压力平衡，未将这里的权换成常数。

为对照纯磁投影，令 $P_{\rm m}=JJ^*$。由 (3)
$$
      |\eta_X(z)|\le
       \sqrt{\operatorname{Var}_{\omega_z}(q_z)}
                  \,\|P_{\rm m}W_\perp\|/\sqrt{N_z}.
$$
另一边的全余方以负号进入过去流公式。故只靠磁投影确能作为充分检验。小输出质量带的标量逼近不直接给 (2)，因为 (3) 保留整个质量轴上随 $q_z-\bar q_z$ 变号的测量。
