# 弥散正窗的磁荷至多有平方根奇性

本端 ising-c4-01。候选。取任意实际磁切线 $Z$ 与任意正常数单位，统一记 $g(r)=\sqrt{K_Z(r)}$。本页在[弥散窗稿 (5)](../terminal/diffuse.md)的三次近似基础上加入剂量导数。不假设两场可比、全排名序或同窗三次序。

## 陈述

取一列非负非零光滑紧支体窗 $f$，允许场和支撑随列改变。写 $I=|f|=\int f$，设
$$
                F_Z(f)\le1,\qquad
             b=\sup_{x,r} g(r) f(B_r(x))\longrightarrow0 .
$$
这里 $F$ 是首根倒数。用[正实部表示][odd]及[磁荷 (3)](../../20261211-tangent-uniqueness/transport/charge.md)，记
$$
     j_f(t)=\frac{J_Z(t f)}{I}
           =\int_{[0,1]}\frac{t}{1-\lambda^2 t^2}\,d\pi_f(\lambda),
              \qquad \pi_f([0,1])=1 .
$$
任取极限概率 $\pi$ 与相应的 $j$。在 $0<t<1$ 有
$$
     \boxed{\qquad
          j'(t)\ge\frac{j(t)^3}{t^3},\qquad
          \frac1{t^2}-\frac1{j(t)^2}\ \text{非减},\qquad
          j(t)\le\frac{t}{\sqrt{1-t^2}} .
     \qquad}                                                       \tag{1}
$$
特别对相应的奇次系数 $P_{2m+1}=[t^{2m+1}]J_Z(t f)$，
$$
       \limsup \frac{P_3(f)}I\le\frac12,\qquad
       \limsup\frac{P_{2m+1}(f)}I\le\frac C{\sqrt{m+1}},\qquad
       \pi([1-\gamma,1])\le C\sqrt\gamma\quad(0<\gamma<1).         \tag{2}
$$
第一个上极限若取等，则相应的极限 $j$ 由 (1) 唯一决定，等于最右端的函数。该函数可以由[09 端平方平移][cascade]逼近。这里先取窗列的极限，再看参数、阶数或谱段。不要求 $g(r)I$ 在任意给定支撑半径上有下界。

## 三次合并和剂量导数

固定 $0<t<1$，再固定 $t<t_+<1$。以下用[切分稿](../terminal/cut.md)的随机二叉树及[弥散窗稿](../terminal/diffuse.md#分成固定层宽的组)的随机偏移。取整数 $l\ge1$，各组深度至多 $l$，全树截到深度 $n$。每个节点 $C$ 上写
$$
  m_C=\int_C f,\qquad q_C(t)=J_Z(t f{\bf1}_C),\qquad
                     z_C(t)=q'_C(t).
$$
零质量的节点省略。对所有节点，$t m_C\le q_C(t)\le C_t m_C$ 且 $m_C\le z_C(t)\le C_t m_C$，直接用上面的正分式。对每一组，顶盒为 $A$，底层各盒记为 $D$。以 $\rho_D$ 表[条件消息稿 (7)–(8)](../terminal/message.md)使用的固定形状概率窗，置
$$
 \begin{aligned}
   p_A&=q_A-\sum_D q_D,\\
   p_A^0&=T_Z\left(\sum_D q_D\rho_D\right)
                         -\sum_D T_Z(q_D\rho_D),
            \qquad T_Z(h)=[u^3]J_Z(u h).
 \end{aligned}
$$
两函数及其各阶导数在正参数段非负，因为展开后都只保留跨盒项。用 $E$ 对逐步切面与偏移取期望。则
$$
    \lim_{l\to\infty}\limsup_{b\to0}\limsup_{n\to\infty}
       \frac1I E\sum_A
        \big(|p_A(t)-p_A^0(t)|+|p'_A(t)-(p_A^0)'(t)|\big)=0 .      \tag{3}
$$
其中 $\limsup_{b\to0}$ 表沿所选窗列。

确实，第一项来自[分组近似 (5)](../terminal/diffuse.md#分成固定层宽的组)，同组先相加即得本页的 $p_A,p_A^0$。该证明对每个场分别成立，只用 $J_Z(u)\le B|u|$ 对 $0\le u\le t_+ f$，本处 $B=(1-t_+^2)^{-1}$。树以 $f$ 选取，与将 $f$ 乘任意正数所得树同律。三点直径费用由[首根能量 (1)][energy]至多为 $C I$，故除以 $I$ 后上盖为 $C_{t_+}/l+C_{l,t_+}b^2$。用在 $t_+$ 也成立。

对导数，先选 $0<d<(t_+-t)/2$。每个非负系数函数 $U=p_A,p_A^0$ 在 $[t,t+d]$ 上的二阶导数由 $C_{t,t_+}U(t_+)$ 上盖。$\sum_A p_A(t_+)\le q_{\rm root}(t_+)\le C_{t_+}I$，另一项的和在取期望后由已证的第一项控制。用前向差商，按 (3) 的次序送极限，最后送 $d\downarrow0$，即得第二项。不需要先给随机条件消息作参数微分。

## 凸函数的选择

取
$$
                \Phi(q,z)=q^{3/2}z^{-1/2}=z\varphi(q/z),
                      \qquad \varphi(r)=r^{3/2}.
$$
在下文所有节点和同层数组的和上，$q/z$ 均在只依赖 $t$ 的正紧区间内。对一组置
$$
   m=m_A,\quad q=\sum_D q_D,\quad z=\sum_D z_D,\quad
   r=q/z,\quad r_D=q_D/z_D,\quad B_A=g(s_A)m_A ,
$$
其中 $s_A$ 表顶盒最长边。有
$$
                   \Phi(q,z)-\sum_D\Phi(q_D,z_D)
                      \le-c_t\sum_D m_D(r_D-r)^2 ,                 \tag{4}
$$
由 $\varphi''$ 在上述区间的严格正下界。另一方面
$$
       \nabla\Phi(q,z)=(\tfrac32\sqrt r,-\tfrac12 r^{3/2}).
$$
将 $p_A^0$ 展开为有序三元组之和，三元组至少包含两枚不同底盒，系数为 $T_Z(\rho_D,\rho_E,\rho_H)$。这一项在 $(p_A^0)'$ 中乘的因子正是 $1/r_D+1/r_E+1/r_H$。因此在三个比值都等于 $r$ 时，
$$
        \nabla\Phi(q,z)\cdot(p_A^0,(p_A^0)')=0 .
$$
这里相消只在一阶增量上使用。

由切分长宽比与有限深度，底盒中央的小窗互隔至少 $c_l s_A$，故每个跨盒三次核至多为 $C_l g(s_A)^2$，用[三次核 (3)](cubic.md)。逐个差分 $1/r_D-1/r$ 后有
$$
 \begin{aligned}
       p_A^0+(p_A^0)'&\le C_{l,t}B_A^2m,\\
   \left|\nabla\Phi(q,z)\cdot(p_A^0,(p_A^0)')\right|
                    &\le C_{l,t}B_A^2\sum_D m_D |r_D-r|.
 \end{aligned}
$$
第二行由 (4) 右边绝对值的一半加上 $C_{l,t} B_A^4 m$ 支付。沿 $(q,z)+s(p_A^0,(p_A^0)')$ 的二阶余项也至多为 $C_{l,t} B_A^4 m$，因为 $q,z\gtrsim_t m$，并且固定 $l,t$ 后 $B_A\lesssim b$ 可以充分小。最后将近似增量换回真实增量，费用至多是 (3) 中该组误差的 $C_t$ 倍，因为在两点之间比值仍在共同紧区间内。得到
$$
 \begin{aligned}
      \Phi(q_A,z_A)-\sum_D\Phi(q_D,z_D)
          \le C_{l,t}B_A^4m_A+
             C_t\big(|p_A-p_A^0|+|p'_A-(p_A^0)'|\big).             \tag{5}
 \end{aligned}
$$
这样的选择避免把每层的误差乘上所有祖先的导数。

## 求和

逐树有
$$
             \sum_A B_A^4m_A
                  \le C b^2\sum_C g(s_C)^2 m_C^3
                  \le C' b^2 I ,
$$
末步见[切分稿 (4)](../terminal/cut.md)。在最底叶上由固定的有界密度，局部 $F$ 一致趋于零，故 $q_D/m_D\to t,\ z_D/m_D\to1$ 一致。先沿每组望远镜相消，再取期望并用 (3)、(5)，得到
$$
                  \limsup_{b\to0}\Phi(j_f(t),j'_f(t))
                                                    \le t^{3/2}.
$$
这里先固定窗送 $n\to\infty$，再送 $b\to0$，末送 $l\to\infty$。沿弱收敛子列 $j_f,j'_f$ 在 $0<t<1$ 逐点收敛，得 (1) 首项。其余两项先求导再积分，因为 $1/t^2-1/j(t)^2$ 在 $t\uparrow1$ 的上极限至多一。原点极限是 $2\lim P_3(f)/I$。若为一，该函数恒为一。若取 $t=1-\gamma$，谱段 $[1-\gamma,1]$ 上的分母至多 $4\gamma$，给出 (2) 最后一式。按上述尾界作分部积分即得幂矩界。

[平方平移][cascade]的保质量替换中，先令层数趋于无穷，再令该稿 $L\to\infty$，用[弥散性 (12)](../terminal/diffuse.md#反复微胞替换确实可取弥散窗)及首根归一得到 $b\to0$。在零附近对实磁荷取三次项，极限归一值为 $1/2$。逐阶传递可由首根归一后正分式的共同小盘界与实轴收敛得到。故 (1) 最右端可取到。

尚未处理局部有正下界的 $g(r) f(B_r)$ 与众多小尺度同时出现的窗。本文的 $I$ 单位与[固定支撑单位的无原子性](../walk/silent.md)互有不同应用范围。

[energy]: ../../20261211-ising-c4-09/limit.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[cascade]: ../../20261211-ising-c4-09/cascade.md
