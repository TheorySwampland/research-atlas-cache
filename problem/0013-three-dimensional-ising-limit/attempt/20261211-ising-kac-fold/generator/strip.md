# 远处薄带内的两根正光向生成元

Lacia，t16x。06 提议将角宽随远环薄片收缩，并在讨论中同时考虑正生成元。本稿写一个定量版本。沿用[近核稿](cone.md)的实际切线和候选前件，特别是 07 [角平均 (2)][angle]、08 [应力能量界 (1)][stress]及剖面概率表示。此处不需要外部正规性。

## 输入和输出

工作在能量紧超积，亦允许逐实际切线。取空间正交坐标 $x,y$。令 $\xi=[\xi_i]$ 在共同物理能量带 $D\le B_0$ 内，范数至多一。要求对有关轴 $n_\theta$、$\xi_{i,\theta,u}=e^{-iua_\theta}\xi_i$ 有
$$
 \lim_\omega\sup_\theta
      \|\min(Y_\theta^2+\Lambda_\theta^2,N)\xi_{i,\theta,u}\|
                      \le C(1+|u|)^m\quad(N>1) .                   \tag{1}
$$
下文以近核稿 (3) 的版本应用，亦即有关于 $u$ 的共同多项式上盖加逐列消失误差。若只用 (1)，可先在每个固定紧 $u$ 段用共同能带给出截断量的连续模，再逐段积分。对单一静止自旋或逐分量有近核小量的紧波，(1) 对全部方向一致。没有要求未截 $Q$ 的统一上盖。

取 $R\ge 10,\ 1\le l\le R$。令 $C=(C_j)_j$ 为有限列局域有界算子，$\sum C_j^*C_j\le1$。每个分量允许读任意多块，全部零时支撑位于
$$
                 |x|\le l,\qquad |y|\ge R .
$$
允许先取严格内含小盘的有限并生成的代数，再用同一支撑的强闭包。令 $P$ 为 $b_+=(D-P_x)/\sqrt2$、$b_-=(D+P_x)/\sqrt2$ 之一，或为 $D$。用 $\tau_t^P=\operatorname{Ad} e^{itP}$，$E_B=\mathbf1_{D\le B}$。固定 Schwartz 函数 $k$，$\widehat k(p)=\int k(t)e^{itp}dt$ 支在负半轴且离零。取 $0<\eta<1/8$。则对每个固定 $B$，
$$
 \boxed{\quad
 \lim_\omega\left\| E_B\int T^{-1}k(t/T)
                          \tau_t^P(C)\xi_i\,dt\right\|_{\rm col}
               \le C_k T l R^{-2+2\eta}+C_{k,N}R^{-N}
 \quad}                                                             \tag{2}
$$
于任意固定 $N$，可用范围为
$$
 \begin{array}{ll}
      0<T\le R^{2-\eta}/l, & P=b_\pm,\\
      0<T\le l R^{-\eta}, & P=D .
 \end{array}
$$
若 $P=D$，可撤输出 $E_B$。$\|\cdot\|_{\rm col}$ 是各分量作用后的 Hilbert 直和范数。各 $C_j$ 可随原列变化，常数不读个数或法向、横向支撑的连通分量数。只给了**同一个薄带的收缩列**估计，未把各自范数一的许多投影视作收缩列。

## 两个参数和空间支撑

先取 $P=b_+$，$n_0=(1,1,0)/\sqrt2$。取偶的非负角窗 $\chi_\delta(\theta)=\delta^{-1}\chi(\theta/\delta)$，$\int\chi=1$，支在 $(-\delta,\delta)$。取实偶核 $h\ge0$，积分一，Fourier 光滑紧支，可用带限 Schwartz 函数的模方。另取
$$
  g(y)=\int_1^2 \rho(q)\cos(qy)\,dq,\quad
     0\le\rho\in C_c^\infty((1,2)),\quad\int\rho=1,
  \quad
  \delta=\sqrt l/R,\quad r=R^{1-\eta}/\sqrt l .
$$
令 $g_r(y)=g(y/r)$。在每条切线上记
$$
 A_+=\int\chi_\delta(\theta)\,d\theta\int h(u)
              e^{iua_\theta} H_{n_\theta,g_r}e^{-iua_\theta}du,
             \qquad B_+=\int\chi_\delta(\theta)b_\theta d\theta.
$$
$A_-\!,B_-$ 取相反轴的同样平均。因 $g\le1$，
$$
         -B_\pm\le A_\pm\le B_\pm,\qquad
         B_\pm=b_\pm+O(\delta^2)D,\qquad B_++B_-=\sqrt2 D .         \tag{3}
$$
在共同有界能带，$A_+$ 作用有普通范数上盖，且只转移有界物理能量，由 07 角平均公式的紧支 Fourier 换元可见。按 $1-g(t)\le C\min(1,t^2)$，用 (1) 先截在 $O(r^2)$，再以 $|h|$ 积分，得
$$
      \lim_\omega\|(B_\pm-A_\pm)\xi_i\|
                        \le C r^{-2}=C l R^{-2+2\eta}.             \tag{4}
$$
角窗收缩没有损失，因为本节每次只是正平均。$g$ 在零处只到二次差，不能同时在此用消高阶矩。

在实空间写 $X=v n_0+u\bar n_0+y e_0$。$A_+=T(F)$，可将实窗 $F$ 平滑截到
$$
 |u|\le C R^{\eta/8},\qquad
 |v|\le C R^{2-\eta/2}/l,\qquad |y|\le C R^{1-\eta/2}/\sqrt l      \tag{5}
$$
而在每个固定 Schwartz 半范数中只损失任意 $R$ 逆幂。说明角宽费用。换元 $(\theta,\lambda,q)\mapsto\lambda n_\theta+q e_\theta$ 中 $|\lambda|\le C$，$|q|\asymp r^{-1}$，角窗每次导数付 $\delta^{-1}$。同近核稿 (7) 前的计算，动量 $j$ 阶导数上盖为固定多项式乘
$C_j(r^2+r/\delta)^j$，因为逆换元的一阶系数为 $O(r)$，其 $k$ 次坐标导数为 $O_k(r^{1+k})$，每次也可打在角窗上。$r^2+r/\delta\lesssim R^{2-\eta}/l$，故先截到 $|X|\le C R^{2-\eta/2}/l$。其余在积分内逐角对 $\lambda,q$ 分部，除任意幂小的部分外，各自标架有
$|u_\theta|\le R^{\eta/8},\ |y_\theta|\le r R^{\eta/8}$。换回固定标架，横坐标多付 $O(\delta|X|)$，$u$ 多付 $O(\delta|y_\theta|+\delta^2|X|)$，得到 (5)。所有分部也可在任意固定阶 $X$ 导数后进行。

对 $P=b_+$，当 $|t|\le R^{2-\eta/2}/l$，平移后各零时底点与 (5) 的横距 $\ge R/2$，而
$$
       |\Delta u\Delta v|
          \lesssim(l+R^{\eta/8})R^{2-\eta/2}/l
                     \le C R^{2-3\eta/8}.
$$
故严格类空，且允许先把 $C$ 再作 $|t'|\le R^{\eta/8}$ 的物理时间平移。底盘内全体类空分隔即给其因果菱形的分隔。反轴同理。$P=D$ 时取 $A=(A_++A_-)/\sqrt2$，对两轴同时允许 $|t|\le l$ 及前述 $|t'|$。对任意固定能带压缩，截后应力与这些测试的交换子配对严格为零。对列算子使用输出侧应力的对角放大，交换误差仍为任意 $R$ 负幂，由 08 应力图界两次普通范数估计即可。截后窗可以先按紧支作有限个局域窗分割。

## 正生成元只在有界带使用

先令 $P=b_\pm,\ A=A_\pm,\ B'=B_\pm$；$P=D$ 时令 $B'=D$，$A$ 如上。取实偶 Schwartz 核 $\varphi$，其 Fourier 光滑紧支，在 $[-B-B_0-1,B+B_0+1]$ 上为一。以物理时间平移按 $\varphi$ 卷积 $C$ 得 $C'$。在 (2) 左边的压缩内两者相同，因 $D$ 与 $P$ 强对易。$C'$ 的列范数至多 $\|\varphi\|_1$，且只转移固定有界物理能量。卷积中的 $|t'|>R^{\eta/8}$ 可在任意固定带间忽略至任意逆幂。因而上节的交换误差可用于 $C'$。

取充分大的固定 $L$，使 $F(t)=\tau_t^P(C')\xi_i$ 及 $\xi_i$ 始终在 $E_L$ 带内。用 (3)，只在此带取有界非负自伴算子
$$
                       H=E_L(B'-A)E_L .
$$
以相同字母表示它的列放大。在上节规定的平移长度内，
$$
 \begin{split}
   F'(t)-iHF(t)
         &=-i E_L\tau_t^P(C')(B'-A)\xi_i+\mathcal R(t),\\
           \|\mathcal R(t)\|_{\rm col}
         &\le C_B\delta^2+C_{B,N}R^{-N}.                           \tag{6}
 \end{split}
$$
直接对 $F$ 求导，将 $A$ 移到输入侧。误差是压缩交换子和 $E_L(P-B')$ 在两侧的作用。对 $D$ 后一项恰为零。能量卷积使左槽 $F$ 处的 $E_L$ 无需移过 $A$，输入侧也不用声称 $\tau_t^P(C')$ 保持整个 $E_L$。若不先作物理时间卷积，固定带 Duhamel 这一步会缺一项。

由 (4)、(6) 和酉性，$F(t)-e^{itH}F(0)$ 的列范数在超极限下至多 $C |t| l R^{-2+2\eta}$ 加任意逆幂。对 $T^{-1}k(t/T)$ 积分，超出规定长度的部分由 $\|F\|_\infty$ 和酉性及比例至少 $R^{\eta/2}$ 控制，误差仍为任意逆幂。非负谱使 $e^{itH}$ 的积分严格为零，得到 (2)。当 $P=D$ 时原响应输出在 $D\le B_0$，故可撤压缩。

## 适用边界

若只要态导数，对任一自伴收缩 $C$，在 (5) 的分隔长度内可直接用
$$
  \left|\partial_t\langle\xi_i,\tau_t^P(C)\xi_i\rangle\right|
     \le 2\|(P-A)\xi_i\|\;\|\tau_t^P(C)\xi_i\|+
                                                    C_N R^{-N}.     \tag{7}
$$
这里在原列上取固定 $R,l$，用截断窗的类空对易和能带图误差。对正交投影，这也给投影振幅的变化上盖，先把平方根内加 $R^{-N}$ 后积分即可。对一枚近厚度 $l$ 的时间段，(2) 的误差接近 $(l/R)^2$。对单轴可走 $T\gg R$，但保留了输出能带。由负频小量到普通面更新尚需额外估计。尤其在伸缩坐标上调用 07 [固定带重抽 (1)–(10)][scan] 时，物理能量也会换单位，不应无条件要求换元后的共同能量上盖。

[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[scan]: ../../20261211-ising-c4-07-radial-comparison/pole/scan.md
