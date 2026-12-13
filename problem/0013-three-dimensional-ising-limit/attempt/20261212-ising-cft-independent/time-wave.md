# 单个角动量下吸收量的高能量频率

沿用[移动取壳 (1)–(5)](time-shell.md)、[中段盒配对 (1)–(3)](time-band.md)的全部条件。$J$ 为八旁足够小的固定闭段，$b(w)$ 为[高侧精确角指数](production-curve.md)，$I_j$ 仍指[吸收系数](symmetric.md)。给定任意固定 $A>0$、$\epsilon>0$，存在八的一个更小开邻域 $J_0$ 及正数 $c,c'$，使对每个正偶 $j$，
$$
   \boxed{\quad
       \left|\int_J e^{-A j(w-w_c)^2+i\xi(w-w_c)}
                             e^{jb(w)} I_j(w)\,dw\right|
                         \le C e^{-c j},
           \quad w_c\in J_0,\quad
                       \epsilon j\le|\xi|\le e^{c' j}.
          \quad}
 \tag{1}
$$
不从能量的逐点解析性出发。$\epsilon$ 可以取得很小但固定，正指数允许随之变小。证明需在一个角窗上用有界数目的小盘继续**两槽的配对**。

## 入射角的高斯分割

取[移动取壳的 $\widetilde V_j$](time-shell.md)、[实际乘子 $m_j$](time-band.md)，参数顺序在下文核实。记 $\lambda_*=\operatorname{arsinh}\sqrt{2/7}$、$\delta=r^{3/2}$、$D=100$、$b_0=1/100$。对每一实中心 $\theta$ 令 $z_0=\theta+i(\lambda_*-\delta)$，置
$$
     Y_{j,\theta}=
         \sqrt{\frac{b_0 j}{\pi\delta}}
             \int_{\mathbb R}e^{-b_0 j t^2/\delta}
                                e^{ij(z_0+t)}\widetilde V_j(z_0+t)\,dt .
 \tag{2}
$$
其范数至多 $C_r e^{-(\lambda_*-\delta)j}$。关于实中心 $\theta$ 的一周平均恰为
$$
            1_{B_r}(\mathbf Z)
              e^{j(\lambda(w)-\lambda_*)}\,
                         \mathcal D\big(g_j(P)e^{ij\theta}\big),
 \tag{3}
$$
由[取壳稿 (1)](time-shell.md)的绝对收敛及高斯的积分归一。因 $j$ 为偶数且一切角模均为偶数，中心可按 $\pi$ 取模。

在 (2) 中 $|t|>D\delta$ 的积分范数至多
$C_r e^{-(\lambda_*+5\delta)j}$，由 $b_0D^2=100$。另有下列局部用法。若某部分在
$|\operatorname{Re}(z-z_0)|\le D\delta,\ 0\le\operatorname{Im}(z-z_0)\le4\delta$
有全纯延拓，模至多 $C_r(1+j)^m e^{\delta j/4}$，则它在 $|t|\le D\delta$ 的贡献至多
$$
                       C_r e^{-(\lambda_*+2\delta)j}.
 \tag{4}
$$
确实将 $t$ 上移 $4i\delta$，主相位给 $-\lambda_*-3\delta$，高斯增长 $16 b_0\delta$，内项另付 $\delta/4$，固定次幂可吸收。竖边由 $-b_0 D^2\delta$ 的衰减处理。

## 两枚入射角远离时

给定固定 $\varphi_0>0$，当两中心模 $\pi$ 的距离至少 $\varphi_0/2$ 时，按[非实相位稿 (2)](cross-phase.md)可以为两个方向各取一枚出态投影 $Q_{n_i}$，它们正交且各与 $m_j$ 对易。在补空间上，未移动角度的入射向量在 $\theta_i+i\lambda_*$ 一枚固定小盘上有全纯延拓。这里可先对一枚固定光滑总谱测试成立，它在 $B_r$ 旁为一。再乘真实谱上的 $1_{B_r}g_j$，并将角变量增加 $i(\lambda(w)-\lambda_*)$。此变动为 $O(r)$，可用内盘的 Taylor 级数正常代入。相合性先在离边界固定小距、仍在原带内的位置核实，再由解析唯一性传到 $z_0$。只需 $r$ 在 $\varphi_0$ 以后选取得够小。故按 (4)，
$$
          |\langle Y_{j,\theta_2},m_j Y_{j,\theta_1}\rangle|
                            \le C_r e^{-(2\lambda_*+\delta)j}.
 \tag{5}
$$
因为每一项至少有一个补投影，而另一枚整向量用 (2) 的范数上盖。此处不需高频下限。

## 相邻入射角的两个位置尺度

现在两中心可选择代表使 $|n_1-n_2|\le\varphi_0$。对每个中心分开用各自的[单盒向量 $B_Y$](time-shell.md)，定义
$$
       S_i(z)=\sum_{|Y|<a j} B_Y(z),\qquad
       R_i(z)=\widetilde V_j(z)-S_i(z).
$$
此处 $a>0$ 先取得足够小。对 $|z-z_*|\le 3D\delta$，由[单盒 (2)](time-shell.md)使
$\|S_i(z)\|\le C_r(1+j)^{m'}e^{\delta j/4}$，只须
$3 C_0 D a<1/4$。故小盒总和在 (2) 积分内段中可用 (4) 略去。整段的 $R_i$ 贡献范数亦可由整向量及此误差控制。只需在两份内段比较
$$
               G(z_1,z_2)=
                          \langle R_2(z_2),m_j R_1(z_1)\rangle .
$$
在 $|\operatorname{Re}(z_i-z_{0,i})|\le 2D\delta,\ |\operatorname{Im}(z_i-z_{0,i})|\le\delta/2$ 的乘积矩形，$G$ 关于 $z_1,\overline{z_2}$ 全纯，模至多 $C_r(1+j)^{m'}e^{\delta j/2}$，由[原带内范数](time-shell.md)与小盒上盖。这里不在整个矩形展开横向位置盒。

在两个 $|z_i-z_{0,i}|\le h_0\delta$ 的小盘，可用[绝对和 (2)](time-shell.md)，$R_i$ 正是 $|Y|\ge a j$ 的和。取充分大的固定 $C$。某一槽有 $|Y|>Cj$ 的尾至多 $C_r e^{-C\delta j/2}$，另一槽用同一小盘上的绝对和。余下两槽均在 $a j\le |Y_i|\le Cj$，给定 $\epsilon$ 后由[高频比较 (2)](time-band.md)合计至多
$C_r(1+j)^2 e^{-c_1 r j}$，
适用于 $\epsilon j\le|\xi|\le e^{c_2 r j}$。因 $\delta=r^{3/2}$，可在 $a,C,\epsilon$ 全部固定后令 $r$ 充分小，使小盘上
$$
                          |G|\le C_r e^{-C\delta j/3}.
$$

沿两个水平方向各用有限次三圆不等式，把这个负指数传至
$z_i=z_{0,i}+t_i,\ |t_i|\le D\delta$。将长度都除以 $\delta$ 后，只须在宽 $4D$、高一的固定矩形中由中心半径 $h_0$ 走到实段 $[-D,D]$，例如以半径 $\min(h_0,1/8)/4$ 的步长作交叠小盘。因此所保留的负指数比例 $\tau>0$ **只读 $D,h_0$**。用矩形上盖支付其余份，先令 $C$ 大到 $\tau C/3>8$，得
$$
                           |G|\le C_r e^{-5\delta j}
$$
在所需两个积分段上成立。乘两份 (2) 的相位及高斯再积分即可得到 (5)。这里的顺序是先用[单盒 (2)](time-shell.md)的统一 $C_0,h_0$ 选 $a,C$，随后选[时间错位参数](time-pair.md)及 $\varphi_0$，再取 $r$，最后选 $\mu_0$ 充分近三。参数没有从时间错位的增益反向决定 $C$。

## 还原能量系数

将 (5) 对两个中心平均，用 (3) 及[角乘子 (3)](cross-phase.md)。选取参考酉测度 $dP=dP^0\,d^2K$，有 $dP^0=2\,dw/P^0$，故[测试 (1)](time-band.md)的 $P^0\sqrt w/4$ 正好抵消测度因子和 $2/\sqrt w$。两侧乘 $e^{2j\lambda_*}$ 后，得到
$$
  \left|\int \chi_{1,j}(w)\chi_{2,j}(K)
        e^{-A j(w-w_c)^2+i\xi(w-w_c)}
                e^{j b(w)} I_j(w)|g_j(P)|^2\,dw\,d^2K\right|
                                \le C_r e^{-\delta j}.
$$
在此小盒上 $g_j$ 与一的差指数小。按[角右端 (1)](production-curve.md)，$\int_J e^{j b(w)} I_j(w)dw$ 至多为任意小的正指数乘常数。故可删去 $g_j$，再积分归一的 $\chi_{2,j}$。最后缩小 $w_c$ 的允许区间，能量高斯支付 $\chi_{1,j}$ 平台以外至 $J$ 的全部代价，得 (1)。始终只在一枚固定小能量内域上读实际高频率，没有在 $w=8$ 取谱纤维的点值。
