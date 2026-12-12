# 无穷远磁源在虚平移后的共同算子图

采用 07 [无穷远源的物理图 (1)][pole]、[两半径公式 (1)–(3)][orbit]、[压缩位置的谱表示 (2)][moment]，10 [闭梯度热流 (1)–(5)][heat]，本端[封顶强图 (2)、(4)](cap.md)、[二次位置图 (1)][radial]、[位置乘法 (3)][axis]、[推进 (2)][boost]及其候选前件。以下固定一条实际磁切线，去常数。内积右线性，实双线性配对用圆括号。取一个水平轴，$\tau_x=e^{ixP},\ J=D^*y_1D$。记
$$
       A=D^*D,\qquad C=D^*|y|^2D,\qquad B=C+A .
$$
下文在 $\operatorname{Dom}B$ 上将 $C$ 作为 $B-A$ 使用。标记生成元用 $K_{\rm m}$ 表，$g$ 是轴距一归一的磁二点平方根。$T$ 是 07 闭梯度空间上压缩 $|y|^2$ 的生成元，
$$
        U_r=(C+r^2 A)^{-1}\Lambda_\infty,\qquad
        F_t=e^{-tT}(1+T)D U_1\qquad(t>0).
$$
特别 $t$ 是压缩位置热流时间，和自旋的正高度不同。

## 结论

存在唯一的 $q_{a,t}\in\operatorname{Dom}B$，使
$$
 \boxed{\begin{aligned}
     D q_{a,t}&=e^{aP-a^2t}F_t,\qquad
       q_{a,t}=e^{aP-a^2t} q_{0,t},\qquad a\in\mathbb R,\quad t>0,\\
     A\partial_t q_{a,t}&=-(C+2iaJ)q_{a,t},\\
   \big(\xi(f), A q_{a,t}\big)
       &=\int f(y)e^{-t|y|^2-2iaty_1}\,d^2y,\qquad
    \big(\xi(f), J q_{a,t}\big)
       =\int y_1 f(y)e^{-t|y|^2-2iaty_1}\,d^2y .
 \end{aligned}}                                                      \tag{1}
$$
$f$ 是任一光滑紧支实面权。$q_{a,t}$ 在此图中对 $a$ 局部实解析，对 $t>0$ 实解析。存在有限 $N$，取 $r=1/\sqrt t$，则
$$
      \|(C+r^2 A) (t\partial_t)^j q_{a,t}\|
             \le C_j (1+|a|\sqrt t)^{N+j}/g(r),
                        \qquad j=0,1,\ldots .                       \tag{2}
$$
此外 10 [热流稿 (3)][heat]已给无需大幂的梯度范数及其时间耗散。这里补的是**标量图与精确的磁读数**，不声称 (2) 的幂最优。

## 复位置速度

在 $\operatorname{Dom}B$ 上考虑
$$
   L_a(z)=C+z A+2ia J,\qquad
      z=z(\omega)=1-\kappa|\omega|/2+i\omega,\quad
                 \kappa=c_0/(1+|a|).
$$
$c_0>0$ 可选一致充分小。对所有这些 $z$ 及同一水平线上更靠右的点，$L_a(z)$ 从 $\operatorname{Dom}B$ 到二次空间可逆，且
$$
 \boxed{\begin{aligned}
     \|\sqrt B v\| &\le C_0 \|L_a(z)v\|,\\
     \|A v\|+\|J v\| &\le C_0(1+|a|)^{1/2}\|L_a(z)v\|,\\
     \|B v\| &\le C_0(1+|a|)^{1/2}(1+|z|+|a|)\|L_a(z)v\|.
 \end{aligned}}                                                      \tag{3}
$$

写 $w=(1+|y|^2)^{1/2}$，$u=w D v$，$\mathfrak h(u)=\|\sqrt{K_{\rm m}}u\|^2$。[封顶强图 (2)、(4)](cap.md)给
$$
 \begin{aligned}
  \Re\langle A v,B v\rangle&\ge\tfrac12\mathfrak h(u)-C_0\|u\|^2,\\
   |\langle A v,B v\rangle|+\|A v\|^2+\|J v\|^2
                        &\le C_0(\mathfrak h(u)+\|u\|^2).
 \end{aligned}                                                       \tag{4}
$$
说明复数和不对称项。该稿 (4) 的极限前恒等式对两个实向量 $v,v'$ 仍有 $\langle Bv,A v'_s\rangle=B_w(w Dv,w Dv'_s)$，$v'_s=(1+s A)^{-1}v'$，由测试等式直接得到。用同稿证明的弱收敛送 $s\downarrow0$，再复化，故虚部也有双线性上盖。$A,J$ 的范数项把 $u$ 乘 $1/w,y_1/w$，分别使用[位置乘法][axis]、$D^*$ 的联合型上盖及推进识别。另有
$$
             2\Im\langle A v,J v\rangle=\langle v,Pv\rangle,\qquad
             2\Im\langle P v,J v\rangle=\langle v,A v\rangle .    \tag{5}
$$
确实刚体共轭给 $[A,J]=iP,\ [P,J]=iA$，用有界酉 $e^{isA},e^{isP}$ 的推进行为在 $s=0$ 作配对微分即可。无需把 $J v$ 放入 $A$ 或 $P$ 的域。

令 $\chi=\operatorname{sign}\omega$。在 $(1-i\kappa\chi)L_a(z)$ 的型实部，$B$ 以外有至少 $\kappa|\omega| A/2$ 及 $2\kappa\chi a J$。后者可由 $2|y_1|\le w^2$ 支付。故谱隙给 (3) 首行。再以 $A v$ 测同一算子，取实部。(4) 右端的 $C_0\kappa(1+|a|)$ 倍支付来自 $B$ 的虚部及旋转后的 $J$ 实部。未旋转的 $2iaJ$ 用 (5) 只付 $|a|\|u\|^2$。所以
$$
  \tfrac14\mathfrak h(u)\le C_0(1+|a|)\|u\|^2
                               +2\|Av\|\,\|L_a(z)v\| .
$$
代入 (4) 和首行即得次行，移项给末行。沿 $0\le s\le1$ 把 $a,z-1$ 同乘 $s$，保持所选 $\kappa$，全段有同一图上盖。由 $s=0$ 的可逆性及有界算子逆的连续法得 $s=1$ 可逆。这就证明 (3)。

## 作差后反演

对实 $a$ 和 (3) 的参数，定义
$$
    V_a(z)=U_1+L_a(z)^{-1}\big((1-z)A-2ia J\big)U_1 .
$$
$U_1$ 自身不在 $B$ 型域；上式始终只对差用 $B$ 图。由 (3) 及[物理图 (1)][pole]，$V_a(z)-U_1$ 的图范数至多 $C_0(1+|z|+|a|)^3$。$A V_a,J V_a$ 可各自作用。$a=0,\ z>0$ 时这正是 $U_{\sqrt z}$，由两半径差。只用 $z=1$ 右半面内的实点也足以作全纯延拓。

取上述折线 $\Gamma$，从下向上，置
$$
             q_{a,t}=\frac1{2\pi i}
                  \int_\Gamma e^{tz}\,[V_a(z)-U_1]\,dz .           \tag{6}
$$
积分在 $B$ 图中绝对收敛，且不依赖固定足够小的 $\kappa$ 和竖直截距的增大。差异可在 $\pm iR$ 处以水平线封口，整段有指数衰减及多项式图上盖。故可在 $a$ 的紧段使用共同折线，$t$ 可取实点的复邻域。在 $t=1$，$t$ 导数 $j$ 次给 $(1+|a|)^{4+j}$ 的上盖，因 $\kappa$ 的倒数为 $O(1+|a|)$。对 $a$ 的局部全纯性，可固定一段实 $a$ 的稍大界，令 $a$ 改动小复数。由 (3) 次行，$2i(\Delta a)J L_a(z)^{-1}$ 的范数一致小于一，故可用 Neumann 级数。不必在无界折线上逐点缩小复参数邻域。

当 $a=0$，由[压缩位置表示][moment]，
$$
                     D V_0(z)=\frac{1+T}{z+T} D U_1 .
$$
实点公式按全纯性传递。将此式代入 (6) 并用谱定理，得 $D q_{0,t}=F_t$。常向量项沿 $\Gamma$ 的指数积分为零，可将截线向左封口或直接取原函数。对任一非负谱点 $\lambda$，$1/(z+\lambda)$ 的同一积分为 $e^{-t\lambda}$。谱乘子在折线上有共同的多项式上盖。

对一般 $a$，有
$$
                   V_a(z)=e^{aP}V_0(z+a^2).                        \tag{7}
$$
具体先固定 $z$ 于 (3) 折线上，关于 $a'$ 从零延到 $a$，全段可用该同一折线。对小纯虚 $a'=ix$，由[两中心的预解差][orbit]，右边是 $\tau_x V_0(z-x^2)$，等于左边。此结论先在 $z$ 足够大的实点作，再以全纯性恢复所取 $z$，小 $x$ 时可把截距临时降至 $3/4$，(3) 同证。对任一有界 $P$ 谱段延拓到 $a'=a$，再穷尽谱段即得 (7)。把 (7) 代入 (6)，仍先在有界 $P$ 谱段处理，常向量项均为零。将轮廓平移 $a^2$ 后即是 $e^{aP-a^2t}q_{0,t}$。由 $D$ 交织平移，梯度式也成立。共同图有正谱隙，故唯一。

积分前有
$$
       L_a(z)[V_a(z)-U_1]=[(1-z)A-2ia J]U_1 .
$$
右端为 $z$ 的多项式，反演为零。左端给 (1) 的热方程。按 $r=1/\sqrt t$ 换元，$U_r$ 为新切线的 $U_1$ 除以 $r g(r)$，$L_a(z)$ 为新算子的 $r L_{a/r}(z/r^2)$，$dz$ 亦需换元。等价地先在实半径上换单位再延拓到逆变换。于是 $q_{a,t}$ 为新单位中 $q_{a/r,1}$ 乘 $r/g(r)$。导数时先固定此单位，故在 $t=1$ 得到的上盖给 (2)。

## 磁核与光向能量

在 $a=0$，(6) 中的 $A V_0,J V_0$ 按[实半径磁读数][pole]和换元有核 $1/(z+|y|^2),\ y_1/(z+|y|^2)$。因此两份逆变换分别为 $e^{-t|y|^2}, y_1 e^{-t|y|^2}$。小纯虚 $a=ix$ 时作实平移，要用 $J\tau_x=\tau_x(J+xA)$；其平移产生的 $-x$ 正好消去。乘 $e^{t x^2}$ 后即得 (1) 末行，沿 $a$ 的实轴延拓即可。

特别固定 $a\ge0$ 后，置 $v=q_{a,t}$，$R_a(t)=\langle A v,(A-P)v\rangle\ge0$，则
$$
 \boxed{\qquad
    R_a'(t)=-2\Re\langle(A-P)v,C v\rangle
                          -2a\langle v,(A-P)v\rangle .
        \qquad}                                                     \tag{8}
$$
由 (1)、(5) 即得，$P$ 的图由 $A$ 控制。尚未确定第一项的符号。式 (8) 的 $A-P$ 不可直接换为 $A$，否则原来的 $2a\langle v,Pv\rangle$ 可能为正且很大。

[pole]: ../../../20261211-ising-c4-07-radial-comparison/exterior/pole.md
[orbit]: ../../../20261211-ising-c4-07-radial-comparison/exterior/orbit.md
[moment]: ../../../20261211-ising-c4-07-radial-comparison/exterior/moment.md
[heat]: ../../../20261211-ising-c4-10-replica-coupling/orbit/heat.md
[radial]: ../../harnack/rotation/radial.md
[axis]: ../../harnack/rotation/axis.md
[boost]: ../ground/boost.md
