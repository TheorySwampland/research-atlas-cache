# 实推进真点的压力与真空势的双交换子

ising-07，Lacia。采用[真点 (1)–(2)](point.md)及其上游、10 [薄片端部 (3)](../../20261211-ising-c4-10-replica-coupling/orbit/rim.md)、05 [磁场及粗界 (1)、(3)](../../20261211-ising-c4-05/energy/packet.md)、[压缩到时间零 (3)](../../20261211-ising-c4-05/boost/limit.md)和[真空势 (1)](../../20261211-ising-c4-05/boost/potential.md)。固定任一实际磁切线 $X$，$K_X(1)=1$，固定 $t>0$。目标是 $P_X(2t,1/2)\le0$。以下给这个符号的实时间等价问题和一个较强的充分条件。没有证明所需符号。

## 角平均

用[真点](point.md)的 $A,Q,J$，把水平动量写作 $(P_1,P_2)=p(\cos\varphi,\sin\varphi)$，令 $L=-i\partial_\varphi$ 为单磁空间上的平面角动量。设
$$
 \begin{aligned}
 r&=t\cosh\theta,\quad l=t\sinh\theta,\quad B_r=rA+Q/r,\\
 V&=e^{-i\theta J}u_t=e^{lP_1}u_r,\quad
 w=e^{ilP_2}V,\quad w_n=\frac{l^n}{n!}(P_1+iP_2)^n u_r .
 \end{aligned}
$$
记 $T[v]$ 为未除范数的二次型。任意有限 $\theta$ 均有
$$
 \boxed{\quad
  \sum_{n\ge0}(B_r-2n)[w_n]
    =(B_r-2L)[w]=r^{-1}\big(Q[V]+t^2 A[V]\big)
        \ \xrightarrow[\theta\to\infty]{}\ -2t K_X'(2t)-4P_X(2t,1/2).
       \quad}                                                       \tag{1}
$$
确实，$w_n$ 为 $w$ 的全部非零候选角分量。平面旋转保持 $B_r$ 型，故在型范数作 Fourier 分解。有限 $\theta$ 时由 $r>|l|$ 和磁波粗界可在该范数内对角度求导。$Lw=l(P_1+iP_2)w$，于是 $L[w]=lP_1[V]$。由刚体推进 $rP_1[V]=l A[V]$。真面位置随平移变换，且 $V$ 在第二轴的坐标反射下不变，给 $Q[w]=Q[V]+l^2 A[V]$。代入即得，极限用真点式。可见仅在各角分量使用同一个 $B_r$ 首谱下盖会留下 $2n$ 未付。即使已有线性角代价，还要在此角平均中取得 $-2tK_X'(2t)$。

## 同一解析函数的两端

对 $\Re z>0$，$\lambda^2=z^2-1$，定义
$$
 \begin{aligned}
 v(z,\lambda)&=e^{-tz A+t\lambda P_1}\xi(0),\\
 F(z)&=(Q-t^2 A)\big(v(\bar z,\bar\lambda),v(z,\lambda)\big),\\
 g(u)&=F(\sqrt u)/\sqrt u,\qquad u>0 .
 \end{aligned}
$$
内积第二槽线性。水平反射使 $F$ 关于 $\lambda$ 偶，故在 $z=1$ 也单值全纯。具体地，写 $x=\Re z$，则
$$
 x^2-(\Re\lambda)^2
       =\frac{2x^2}{1+|z|^2+|z^2-1|},\qquad
 x-|\Re\lambda|\ \ge\ \frac{x}{2(1+|z|^2)} .
$$
物理谱锥上的指数有正衰减。应用 05 磁波粗界时，可在锥外取宽度 $(1+|z|)^{-1}$ 的光滑截断，等于一于锥的邻域，再以 Fourier 逆变换给出测试。所需有限个半范数至多是 $1+|z|+1/x$ 的固定幂。在紧参数邻域用共同截断也得图范数全纯性。因此 $F(\bar z)=\overline{F(z)}$ 且 $|F(z)|\le C(1+|z|+1/x)^N$。其中 $A$ 的配对从 $z>1$ 解析延拓，恰为 $-zK_X'(2t)$。

当 $0<z<1$ 时，两端是高度 $tz$、位置 $\pm t\sqrt{1-z^2}$ 的真磁点，故 10 的薄片端部式给 $F(z)=O_t(z^2)$。当 $z>1$ 时，$F(z)=(Q-t^2 A)[V]$，$\cosh\theta=z$。由[真点 (1)](point.md)，
$$
       \boxed{\quad g(0+)=0,\qquad
               g(+\infty)=-4tP_X(2t,1/2).\quad}                   \tag{2}
$$

## 类空分离的两个磁场

设 $\mu=\Re F(0+i\,\cdot)$，以缓增分布取右极限。这个实偶分布存在。对 Schwartz 测试 $\phi$，配对 $h(x)=\int F(x+iy)\phi(y)\,dy$ 满足 $h^{(j)}(x)=i^j\int F(x+iy)\phi^{(j)}(y)\,dy$。固定 $j>N$，从 $1$ 向 $0$ 作 Taylor 积分，余项受 $C\int_0^1 s^{j-1-N}ds$ 乘一个固定半范数控制，故有极限，且在 $0<x\le1$ 共同连续。

采用时间和第一水平轴相位 $e^{isA+i aP_1}$。令 $X_\pm^\eta(y)$ 为磁场在
$$
              (s,a,b)=\pm(-ty,t\sqrt{1+y^2},0)
$$
的半径 $\eta$ 实光滑紧支单位涂抹，用固定形状缩放。对平面位置 $Y$，取 $f_R(Y)=|Y|^2\chi(Y/R)$，$\chi$ 是非负光滑紧窗，近零为一。对实 $\phi\in C_c^\infty(\mathbb R)$ 有
$$
 \boxed{\quad
 2\langle\mu,\phi\rangle
   =\lim_{\eta\downarrow0}\lim_{R\to\infty}
     \int \phi(y)
     \langle\Omega,[X_-^\eta(y),[\mathcal U_{f_R},X_+^\eta(y)]]\Omega\rangle\,dy .
       \quad}                                                       \tag{3}
$$
$\mathcal U_f$ 为时间零的真空势乘法型。双交换子按四个配对解释，不要求 $\mathcal U_f\Omega$ 是 Hilbert 向量。

先证边界值等于 $\Re Q(X_-^\eta\Omega,X_+^\eta\Omega)$ 的分布极限。$A$ 项在虚轴实部为零。按 05 粗界和 Schwartz 核定理，把 $Q$ 的两槽磁波配对写成频率空间的缓增分布，第一份测试取共轭。每槽只依赖物理谱锥 $\omega\ge|\mathbf k|$ 上的值，故核支撑在两锥之积。近虚轴取 $\lambda=i\sqrt{1-z^2}$，其在 $iy$ 取正虚部。两份测试乘积在边界的相位是
$$
     -ty(\omega+\omega')+t\sqrt{1+y^2}(k_1+k'_1).
$$
在 $\phi$ 的紧支上，相位导数的绝对值至少为 $c_{t,\phi}(\omega+\omega')$。可先给每槽乘一个光滑截断，在锥附近为一且支撑于 $\omega\ge-2, |\mathbf k|\le \omega+3$。在此支撑的高频部导数仍有同阶下盖，且 $x\downarrow0$ 一致成立。实指数部分至多 $C e^{-c x(\omega+\omega')}$，每对 $y$ 求一次导数至多另付 $C(1+x(1+|\omega|+|\omega'|))$，因 $\Re\lambda(x+iy)$ 的各阶 $y$ 导数均为 $O(x)$。故对 $y$ 任意次分部积分后，测试的每个固定频率导数都有任意次衰减。低频直接收敛。这证明乘 $\phi$ 积分后的测试在 Schwartz 空间收敛。改用边界相位及两枚涂抹的 Fourier 因子得到相同极限。

固定 $\phi$，$\eta$ 充分小时两枚涂抹磁场落在相反开楔，其在时间零的因果影响区有正距。由 05 的时间零分解
$$
                  L_{f_R}=D^*f_R D=T^M_{00}(f_R,0)+\mathcal U_{f_R},
$$
应力对上述双交换子贡献零。确实，可把 $f_R$ 分为各自与一端严格类空的两片，给应力加足够窄的时间涂抹，用局域交换及两端相互交换，再在能量光滑向量上撤去涂抹。各磁场及两场乘积作用在真空的能量光滑性见 05 磁场界。由于 $L_{f_R}$ 的真空槽为零，剩下的双交换子恰为 $2\Re L_{f_R}(X_-^\eta\Omega,X_+^\eta\Omega)$。在固定涂抹和紧参数范围用粗界及支配收敛撤 $R$，再取上述边界极限即证 (3)。

## 正权的压力读数

所有充分大的整数 $k$，对 $u>0$ 有
$$
 \boxed{\quad
 \mathcal B_k(u):=\frac1\pi
       \left\langle\mu(y),\frac1{(u+y^2)^{k+1}}\right\rangle
         =\frac{(-1)^k}{k!}g^{(k)}(u).
       \quad}                                                       \tag{4}
$$
括号以紧窗趋一解释。取 $0<\delta<\min(1,\sqrt u/2)$，把 $F(z)/(u-z^2)^{k+1}$ 沿 $\Re z=\delta$ 从下往上积分，向右以半圆闭合。固定 $\delta$，由多项式上盖取 $k$ 充分大，半圆积分趋零。右侧仅 $z=\sqrt u$ 一个极点，$k=0$ 的留数为 $-g(u)/2$，一般留数是它的 $k$ 阶 $u$ 导数乘 $(-1)^k/k!$，可在极点附近固定小圆求导。围道顺时针，$dz=i\,dy$，故竖线的 $dy$ 积分除以 $\pi$ 得 (4) 右边。再增大 $k$，使 $(u-(\delta+iy)^2)^{-k-1}$ 在边界值证明所用有限半范数中可由紧窗一致逼近，且 $\delta\downarrow0$ 时趋到 (4) 的核。取实部即证。

取任一光滑 $0\le\alpha\le1$，在 $s\le1$ 上为零，在 $s\ge2$ 上为一。令 $W_{a,b}(u)=u^{k-1}\alpha(u/a)(1-\alpha(u/b))$，$0<2a<b$。则
$$
 \boxed{\quad
 \lim_{a\downarrow0,\ b\uparrow\infty}
       \int_0^\infty W_{a,b}(u)\,\mathcal B_k(u)\,du
          =\frac{4t}{k}P_X(2t,1/2).
       \quad}                                                       \tag{5}
$$
由 (4) 分部积分 $k$ 次，得到 $\int W_{a,b}^{(k)}g/k!$。导数只在 $[a,2a]$ 和 $[b,2b]$ 上有贡献，按缩放两段绝对积分一致有界，带符号积分依次为 $(k-1)!$ 和 $-(k-1)!$。代入 (2) 即得。由 (3) 表示时，先固定 $a,b$，把 $W_{a,b}$ 与 (4) 的核在 $u$ 上积分，再乘非负的 $y$ 紧窗。依次撤去 $R$、$\eta$、$y$ 紧窗，最后取 (5) 两端极限。全过程不需 $\mu$ 为测度，也不用绝对可积的无截断 $y^{-2}$ 权。

故在上述候选前提下，取 $t=1/2$，每枚实际切线上的 (5) 左边非正等价于完整 C。更强的充分条件是每枚切线能选一个足够大的 $k$ 使所有 $u>0$ 有 $\mathcal B_k(u)\le0$。这些测试对 (3) 中的双交换子都使用非负权。未证该条件或 (5) 的符号。具体缺口在于，相反两楔的磁场虽然类空分离，时间零真空势是整面预测，不能按局域应力的分片法消去。真面能量正性只给同槽下盖，(3) 需要异槽实部的上盖。欧氏薄片端部的二阶误差已用在 (2)，不能据此给实时间边界分布定号。
