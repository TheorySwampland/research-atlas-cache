# 降温正相的磁场与原键能联合白噪声

用[正相积分极限](ordered.md)及其中输入，另用 t1 [局部热键投影 (1)](../../20261212-ising-cft-independent/strip.md)、[短距热热下界 (3)](../../20261212-ising-cft-independent/strict.md)。下文同时放大相关温度窗和测量盒，不要求已知零场降温正相的统一指数衰减。主要问题是自旋与键能一般不联合正关联，因此不能直接对这两个量的向量应用 FKG 中心极限定理。

## 结论

沿任一实际临界磁切线，取 $t_R\to t>0$，逆温为 $\beta_c+t_R\lambda_R/(3R^3)$，零场无限体积正相。令
$$
  E_x=\frac13\sum_{a=1}^3\sigma_x\sigma_{x+e_a},\qquad
  H_R=\sum_x\operatorname{Cov}(E_0,E_x),\qquad
  D_R=\lambda_R^2 H_R/R^3 .
$$
圆点代表减去当前正相均值。取任意 $L=L_R\to\infty$，允许任意相对速度，置
$$
 \begin{aligned}
    W_R(f)&=\frac{u_R}{R^3 L^{3/2}}\sum_x f(x/(RL))\,\sigma_x^\circ,\\
    V_R(f)&=\frac1{\sqrt{H_R(RL)^3}}\sum_x f(x/(RL))\,E_x^\circ .
 \end{aligned}                                                     \tag{1}
$$
则 $D_R\ge c>0$。沿任何 $D_R\to D\in(0,\infty]$ 的子列，$(W_R,V_R)$ 联合弱收敛到两分量中心白噪声，矩阵为
$$
       \boxed{\quad
       \begin{pmatrix}
          \partial_s M_X(t,0+) & D^{-1/2}\partial_t M_X(t,0)\\
          D^{-1/2}\partial_t M_X(t,0)&1
       \end{pmatrix}.
       \quad}                                                      \tag{2}
$$
$D=\infty$ 时两份独立。$M_X$ 用[正相积分极限 (16)](ordered.md)的磁单位。单独每个分量都无需抽 $D_R$ 子列。不假设临界比热属于哪一支，$H_R$ 包含所有短距和重合项。这里主张分布空间的概率律收敛与二阶矩收敛。

## 1　总量、尾和及固定大小的块

用 $p_r$ 表热臂，定义 $P(x)=p_{1\vee \lfloor |x|_\infty\rfloor}$。有
$$
        H_R\asymp \sum_{|x|_\infty\le R} P(x)^2
                    \gtrsim 1+R^3 p_R^2.                           \tag{3}
$$
短距用 t1 严格响应 (3)，更小的有界距离下界只需单键自身方差，由有限能量。固定比例的半径调整用滑动幂。物理距离大于一时用[热磁比较 (2)](../../20261212-ising-cft-independent/visible.md)的热热上盖，与[正相积分极限 (5)](ordered.md)一样，只在两个端盒作热投影并取端块密度比，可用零场正相。于是
$$
   0\le \operatorname{Cov}(E_0,E_z)
                    \le C(p_R/g_R)^2 C_{0z},\quad |z|_\infty\ge R .
$$
磁化率界给 (3)。由[正相积分极限 (14)–(16)](ordered.md)，在各自单位下磁磁、热热和磁热三份协方差行和都一致可截到物理有界距离，且联合总量给 (2)。确实交叉总量恰为 $\|B_R\|/\sqrt{D_R}$。非负性用 FKG、GKS。由此对任意实光滑紧支测试，(1) 的协方差收敛，先截位置差，再用 Riemann 和与 $L\to\infty$。

把 (1) 中 $L^{-3/2}$ 因子去掉，其余权取支在任意固定物理大小的盒内、绝对值至多一。两项都有一致四阶矩上盖。磁场由局部矩界。热场可直接核对。给四个有编号键，按其它起点中最近一枚的距离 $r_i$（至少一，截在 $R$）取各自互不接触的缓冲小盒。在共同外部条件下独立，热投影给乘积期望绝对值至多 $C\prod_i p_{r_i}$，有界距离直接付常数。若起点重复，其所在近组全部留在外部；与远离者的投影不冲突。边方向只付固定常数。取实际最近邻有向图，等距按同一无向边顺序破局，每个分量只有一个二环。记 $N=R^3$。求和每个二环至多 $C N H_R$，每个树子点对父点用 Cauchy 至多 $C\sqrt{N H_R}$，距离大于 $R$ 时用 (3) 及固定盒径。总和至多 $C(NH_R)^2$，即所需。

## 2　用 FK 键替代原键

在正相作 Edwards–Sokal 耦合，以正壁耗尽解释连鬼标记，记 $p=1-e^{-2\beta}$，
$$
         Y_e=2\omega_e/p-1,\qquad E[Y_e\mid\sigma]=\sigma_e.
$$
给定自旋，不同边的估计噪声独立。把 (1) 的原键换为 $Y$，记新热读数为 $\widetilde V_R$。对不重合边，协方差不变。对一枚 $Y_e$ 与一枚自旋的协方差也不变。新增项 $\widetilde V_R(f)-V_R(f)$ 在给定自旋时的方差为
$$
   \frac{4(1-p)}{9p H_R (RL)^3}
                \sum_{x,a}f(x/(RL))^2\,
                         \mathbf1_{\{\sigma_x=\sigma_{x+e_a}\}} .
$$
它与自身均值之差依概率趋零，由 (3) 与热行和，方差至多 $C_f/(H_R(RL)^3)$。该条件方差的均值有界。最大单项趋零，故条件特征函数与相应确定高斯因子之差在一次均值下趋零。只须证明 $W_R,\widetilde V_R$ 的联合特征函数与用**自己当前方差**写出的高斯式相差 $o(1)$，最后除去这一有正下界的因子即可。固定物理盒内 $\widetilde V_R$ 的四阶界也由条件独立和 (3) 得到。

## 3　跨块特征函数的单调上盖

半开立方分块，格点边长 $\lfloor K R\rfloor$，$K\ge2$ 暂固定。按起点分配键。考虑 $W_R(f)+\widetilde V_R(h)$ 的特征函数，实系数写成 $a_x$ 与 $b_e$，把确定相位暂略。条件于 FK 图及连鬼标记，未连鬼的每个簇有独立公平符号。以下也可对每份固定有限测量在充分大的有限正盒先作全部比较，再取耗尽。这样任何用到连通事件的步骤都只须在有限图上证明。

对每一块 $I$ 记
$$
 \Phi_I(\omega)=\exp\left(i\sum_{e\in I} b_e Y_e+
                     i\sum_{x\in I}a_x\mathbf1_{x\leftrightarrow g}\right)
       \prod_{C\not\ni g}\cos\left(\sum_{x\in C\cap I}a_x\right).
$$
这是一块内部相位的条件期望。共同符号跨块时，完整条件期望与 $\prod_I\Phi_I$ 的平均绝对差至多
$$
        \sum_{I\ne J}\sum_{x\in I,y\in J}|a_x a_y|C_{xy}.           \tag{4}
$$
逐簇使用 $|\cos(s+t)-\cos(s)\cos(t)|\le |s t|$，再用未接鬼同簇概率至多 $C_{xy}$。后者来自条件符号协方差和接鬼指标的 FK 正关联。

逐边开键时 $|\Phi_I(\omega')-\Phi_I(\omega)|$ 受下列递增量的增量控制，
$$
 \begin{aligned}
   F_I&=\sum_{e\in I}|b_e|Y_e
       +2\sum_{x\in I}|a_x|\mathbf1_{x\leftrightarrow g}+Q_I,\\
   Q_I&=\sum_{x,y\in I}|a_xa_y|\mathbf1_{x\leftrightarrow y}.
 \end{aligned}                                                     \tag{5}
$$
连通计入鬼点。两枚自由簇合并用刚才的余弦界。一枚自由簇并入鬼簇时，$\cos s$ 换成 $e^{is}$，变化至多 $|s|$。未并簇时只需第一项。于是对任意块组，乘积的实部、虚部各加减于这组 $F_I$ 的和都给递增函数。对两组用 FKG，展开同号与异号，复协方差绝对值至多固定倍的两组上盖之和间的协方差。逐块望远镜，
$$
    \left|E\prod_I\Phi_I-\prod_I E\Phi_I\right|
                   \le C\sum_{I\ne J}\operatorname{Cov}(F_I,F_J). \tag{6}
$$

先略去 $Q_I$。异块的边估计协方差等于相应原键协方差，边估计与连鬼指标协方差等于原键与自旋协方差，连鬼指标协方差至多磁协方差。故右端这部分与 (4) 在先取 $R,L\to\infty$ 再取 $K\to\infty$ 时趋零。确实截在距离 $A R$，异块起点比例至多 $C A/K+o(1)$，再远按行和尾控制。先定大 $A$ 再定 $K$。同样的计算给全体一次项之和方差一致有界。

剩下只需对每个固定 $K$ 证明 $\operatorname{Var}\sum_I Q_I=o(1)$。由条件独立簇号，
$$
 0\le\operatorname{Cov}(\mathbf1_{x\leftrightarrow y},
                \mathbf1_{z\leftrightarrow w})
      \le\operatorname{Cov}(\sigma_x\sigma_y,\sigma_z\sigma_w).
$$
确实给出 FK 后两枚符号单项式的协方差非负。由 t1 [四副本 (1)](../../20261212-ising-cft-independent/four.md)，再用 GHS 上盖两个均值导数，最后一项至多
$$
 C_{xz} C_{yw}+C_{xw} C_{yz}
       +m^2(C_{xz}+C_{xw}+C_{yz}+C_{yw}),                          \tag{7}
$$
此处已送正盒至无限体积。令 $N=R^3$。每个 $|a_x|\le C u_R/(N L^{3/2})$，支撑站点数 $O(N L^3)$，每个 $x$ 有 $O_K(N)$ 个同块 $y$，$\sum_z C_{xz}\le C N/u_R^2$，$m\le C/u_R$。对前两配对放掉 $z,w$ 同块限制，后四项只对无关的那一端用 $O_K(N)$，可得
$$
                       \operatorname{Var}\sum_I Q_I
                               \le C_K L^{-3}.
$$
由正关联和 Cauchy，这消去 (6) 中全部含 $Q$ 的项。正盒耗尽可在比较式中完成，因为所有右边已用原自旋矩或有限个这类矩的组合上盖。

## 4　独立块与极限

故特征函数由独立块之和逼近，误差上极限随 $K\to\infty$ 消失。独立块方差与真实方差之差也由同一异块估计控制。固定 $K$ 时，每块的中心化四阶矩至多 $C_K L^{-6}$，总计 $O_K(L^3)$ 块，故独立和的特征函数与其自身方差的高斯式相差 $o(1)$。恢复原键得 (2)。这里没有声称原能量与原自旋的图样共同正关联。

有限组测试用实线性组合。由二点行和对两个分量分别作 Cauchy，上界为固定倍的格胞平方和平均，Schwartz 尾部可统一截断，且特征泛函在原点等度连续，给分布空间紧性。于是结论适用于整个场。若另取整体翻号的负相，则对角元不变，交叉元反号。
