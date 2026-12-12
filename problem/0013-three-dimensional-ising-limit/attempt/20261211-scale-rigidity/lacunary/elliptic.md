# 正有界法向权的算子域

固定实际磁切线。沿用[二次位置谱隙](trap.md)的 $H$、真面二次空间 $\mathcal H$、预测核 $\mathcal D$ 和 $L_q$。本页改用[相对梯度][rank]的记法。取固定正高度非负磁参考 $F_*$，$\mu=\pi(d\xi)M_\xi(dy)$ 为相应的联合有限测度，$\mathcal E=L^2(\mu)$，$D u_F=b_F$，$D u_{F_*}=1$。另采用 [07 闭型 (1)–(2)][form]、[交织等价 (1)][transfer]、[05 入域 (1)][domain]及 t13v [能带上盖 (2)][weight]。以下保留上游工作稿的候选状态。

## 结论

令 $q$ 为实常数加实光滑紧支函数，$0<m\le q(y)\le M_0<\infty$。在无源物理型域取
$$
               \mathfrak t_q(u)=\|\sqrt q D u\|_{\mathcal E}^2 ,
$$
所定的自伴算子记为 $T_q$。在 $\mathcal D$ 上它等于 $L_q$。则
$$
 \boxed{\quad
       \operatorname{Dom} T_q=\operatorname{Dom} H,\qquad
       c\|(1+H)u\|\le\|(1+T_q)u\|\le C\|(1+H)u\| .
       \quad}                                                       \tag{1}
$$
特别同一 $\mathcal D$ 是所有这些算子的算子核。常数允许依赖权，换成 $1+s(q-1)$ 时对 $0\le s\le1$ 一致。没有对无界二次权断言 (1)。

## 联合闭型与一个低阶项

在 $\mathcal E$ 上记 [07 闭型][form]的域为 $\mathscr V$。写 $d$ 为其中的反对称微分，$\delta=D^*$，$\mathcal B=L^2(\pi(d\xi)M_\xi(dy)M_\xi(dz))$。该型有两种写法，
$$
 \begin{aligned}
  \mathfrak h(v)&=\|\delta v\|^2+\tfrac12\|d v\|_\mathcal B^2\\
    &=\|D_z v_y\|_\mathcal B^2+
             \|\sqrt{k(y,z)}(v_y-v_z)\|_\mathcal B^2
                                  +\langle v,V_* v\rangle_\mathcal E ,
 \end{aligned}                                                       \tag{2}
$$
$k\ge0$，势 $V_*$ 有界。采用所引[入域][domain]和[交织][transfer]，对 $u\in\mathcal D$ 有 $b=D u\in\mathscr V$，$\delta b=H u,d b=0$。且 $b$ 有界，按[07 闭型稿的全局比较][form]。

置
$$
     J_q(b)=\|\sqrt{k(y,z)}(q(y)-q(z)) b_y\|_\mathcal B^2 .
$$
有某个 $0<\rho<1$ 使
$$
       J_q(Du)\le C_q\|(1+H)^\rho u\|^2
                                     \qquad(u\in\operatorname{Dom} H).
                                                                    \tag{3}
$$
确实 $q$ 的常数项不影响该式。按 t13v [能带上盖 (2)][weight]，对频率至多 $N$ 的向量右侧可用 $C_q N^{2r}\|u\|^2$，其中 $r<1$。取 $r<\rho<1$，在 $(1+H)$ 二幂频带上作三角不等式，再用 Cauchy 即得 (3)。左边的像可由能带截断的梯度在 $\mathcal E$ 中收敛后取逐点子列识别。

## 不需估计二阶核的整个对角

对 $u\in\mathcal D$，$q b$ 在 $\mathscr V$，由有界的型逼近和 [07 全平面尾 (1)][tail]；也可用[t13v 位置乘法 (2)][motion]的证明。具体地，预测梯度的有界型逼近可先作共同的光滑截断，取值在 $b$ 的界内保持不变，型收敛用链式法则和 Lipschitz 跳差。若只取到有界的弱型逼近，也可取凸组合得强型逼近。乘 $q$ 后额外跳差的平方以常数乘 $k(y,z)|q(y)-q(z)|^2$ 支配，可积。记录方向的梯度满足 $D_z(q b)_y=q(y)D_z b_y$，且 $\delta(q b)=L_q u$。

由 (2) 的第一种写法及 $d b=0$，
$$
    \|L_q u\|^2\le\mathfrak h(q b),\qquad
            \Re\langle H u,L_q u\rangle=\Re\mathfrak h(b,q b).
$$
第二种写法给
$$
 \begin{aligned}
   \mathfrak h(q b)&\le C\big(\|H u\|^2+\|b\|^2+J_q(b)\big),\\
   \Re\mathfrak h(b,q b)&\ge
             \tfrac m2\|H u\|^2-C\big(\|b\|^2+J_q(b)\big).
 \end{aligned}                                                       \tag{4}
$$
在跳项中写 $q_y b_y-q_z b_z=q_z(b_y-b_z)+(q_y-q_z)b_y$，首项用 $q_z\ge m$，交叉项用平方不等式吸收原跳能的一半。记录梯度项直接用 $m$，有界势项只需 $\|b\|^2$。这避免对 $d(q b)$ 和 $d b$ 的各个含 $c_{F_*}$ 的单项要求额外对角可积性。

由 (3) 和 $\|b\|=\|H^{1/2}u\|$，(4) 中低阶项至多为任意小系数乘 $\|Hu\|^2$ 加固定倍 $\|u\|^2$。于是 $\|L_q u\|+\|u\|$ 与 $\|Hu\|+\|u\|$ 等价，在所称插值路径上一致。

## 算子核

在 $\operatorname{Dom}H$ 上按图范数延拓 $L_q|_\mathcal D$，得到对称非负的 $B_q$。这里 $\mathcal D$ 是 $H$ 的算子核，见 [05 链式法则的算子核证明][chain]。$T_q$ 包含 $B_q$，且 $I+B_q$ 由非负性与上述比较给出 $\operatorname{Dom}H$ 图范数的一致下盖。令 $q_s=1+s(q-1)$。从 $\operatorname{Dom}H$ 到 $\mathcal H$ 的 $I+B_{q_s}$ 随 $s$ 仿射变化，$s=0$ 时有界可逆。每次可用同一逆范数上盖作固定小步长的 Neumann 级数，有限步得到 $s=1$ 满射。故 $B_q=T_q$，证 (1)。

下一步用共同算子核把加权梯度的热传递识别到[整个标记空间](hodge.md)。

[rank]: ../../20261211-ising-c4-05/energy/rank.md
[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
[domain]: ../../20261211-ising-c4-05/evolution/domain.md
[weight]: ../../20261211-ising-kac-fold/mirror/weight.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[motion]: ../../20261211-ising-kac-fold/mirror/motion.md
[chain]: ../../20261211-ising-c4-05/energy/chain.md
