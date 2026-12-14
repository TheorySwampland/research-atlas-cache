# 应力散度碰上自己的迹时的四个格接触

## 1　假设与结论

本稿与[二次变形](squaremotionpressure.md)只在简单周期分支内工作，均为纸面候选。沿用[锁相 (1)](periodpower.md)、[物理相位荷](periodictrace.md)、[双荷 (1)](cycleshell.md)、[磁接触 (3)](periodflow.md)、[格压第 4 节](periodflowpressure.md)及各自的候选条件，特别假设存在移动遍历概率且低标量只有热率和单重率三。另用[奇首项][signed]、[全偶上盖][even]、[热滑动幂][power]。本稿不假定有补温多体作用的可微无限体积态。

记 $F=F^\circ$ 为格压稿已校正磁单位、物理相位荷一的任一有限读数，居中、翻号偶、立方不变，热荷 $L(F)=0$。取居中最近邻键的立方平均 $E$ 并按 $L(E)=1$ 定标。用 $\langle\cdot\rangle$ 表题定无限格期望，避免与 $E$ 混淆。沿用磁接触稿的中心差分、应力 $T$ 与散度 $J$，写
$$
  \operatorname{tr} T=F,\qquad
  J_j^h=J_j+c\,\delta_j(h\sigma)-(\delta_j h)\sigma,\qquad
  3c=3-d,\qquad M_r=r^3g_r,\quad g_r\asymp r^{-d}.
$$
这里 $1/2<d<3/4$。在原点外半径 $r$ 的立方壁作任意边界条件，内部磁表为实数，条件预测记作 $Q_r^h$，省略上标指零场。设 $r$ 为充分大的二幂，$C_*$ 为固定大整数。定义
$$
              W_r^h=-\sum_{|x|_\infty\le r/C_*}
                         x\cdot J^h(x) F(0).
$$

**结论。** 存在四个只用零场定义的常数 $q_0,q_E,q_F,q_\sigma$，某个 $\eta>0$，使
$$
 \boxed{\qquad
  \left\|Q_r^h\!\left(
  W_r^h-q_0-q_E E(0)-q_F F(0)-q_\sigma h_0\sigma_0
                 \right)\right\|_\infty
       \le C r^{-3-\eta} .
 \qquad}                                                           \tag{1}
$$
假设 $\|\nabla^k h\|_\infty\le H r^{-k}$，$k=0,1,2$，$HM_r\le C_0$，允许任意固定 $C_0$。上确界取全部外图样。常数项是实际真空易感量
$$
               q_0=\sum_x\langle F(x)F(0)\rangle .                 \tag{2}
$$
尽管 $F$ 的尺度恰为三，(1) 在 $F$ 通道没有增长的对数反项。关键是先对散度的带臂矩求和，再换成两枚迹的插入。

## 2　无场的三个偶接触

取足够大的首层 $r_0$，令 $\Delta_l=W_{2l}^0-W_l^0$，$l\ge r_0$ 走二幂。先把 $W_{r_0}^0$ 作为单独的初项。对每一项 $D$，在半径 $2l$ 壁取预测，初项用 $r_0$ 壁。由磁接触稿，对环上的 $x$ 在 $x,0$ 处取互离的小比例 $l$ 盒，分别预测的上盖为 $C l^{-4-\eta_0}$ 与 $C l^{-3}$。条件独立，加上体积和力臂，
$$
                  \|Q_{2l}\Delta_l\|_\infty\le C l^{-3-\eta_0}.   \tag{3}
$$
记 $D'=D-\langle D\rangle$，对 $D$ 取三个数
$$
        \langle D\rangle,\qquad L(D'),\qquad
        \mathfrak p\big(D'-L(D')E\big).
$$
分别求和即定义 $q_0,q_E,q_F$。确实热荷界为 $C/p_l$，$p_l$ 是热臂，且 $\|Q_{2l}E\|_\infty\lesssim p_l$。物理相位荷在热核上是 $\Psi$ 的固定倍数，壳上范数至多 $Cl^3$。故三个环系数分别至多
$$
               C l^{-3-\eta_0},\quad
               C l^{-3-\eta_0}/p_l,\quad C l^{-\eta_0}.
$$
热滑动上、下指数 $1<d_-\le d_+<2$ 使三和均绝对收敛。逐项减去相应的 $1,E,F$ 后，仍有 (3) 的上盖，且落在双核。由[双荷 (1)](cycleshell.md)传到 $r$ 壁，多得 $C(l/r)^{3+\delta}$，在末端留一固定倍率用相对密度界从二次换上确界。可比尺度直接用收缩。加回 $l\ge r$ 的系数尾，得
$$
 Z_r(h):=Q_r^h(W_r^h-q_0-q_EE(0)-q_FF(0)),\qquad
                  \|Z_r(0)\|_\infty\lesssim r^{-3-\eta_1},         \tag{4}
$$
可取任意足够小的 $0<\eta_1<\min(\delta,\eta_0)$。对 (2)，在 $\langle W_r^0\rangle$ 中分部求和，边界只付 $O(r^2 r\,r^{-6})$，因为两端的应力预测各为 $O(r^{-3})$。迹的真空二点在无穷远为 $O(|x|^{-6})$，故得等式。

## 3　单磁接触

记 $K_l(h)$ 为给定 $2l$ 壁后的 $l$ 壁条件算子，置
$$
 D_l(h)=Q_{2l}^h(W_{2l}^h-W_l^h),\qquad
          Z_{2l}(h)=K_l(h) Z_l(h)+D_l(h).                           \tag{5}
$$
若在 $2l$ 内 $h$ 满足第 1 节的条件，把磁表乘实数 $u$。对 $0\le u\le1$ 有
$$
 \|\partial_u^j D_l(uh)\|_\infty
        \lesssim l^{-3-\eta_2}(HM_l)^j,\quad
 \|\partial_u^j K_l(uh)\|_{\infty\to\infty}
        \lesssim (HM_l)^j,\qquad  j=0,1,2.                          \tag{6}
$$
这里 $K_l$ 本身范数一。第二条同[磁接触第 4 节](periodflow.md)。第一条在 $j=0$ 由 (3) 的两盒法直接成立，指数 $\eta_0$，因为已使用 $J^h$。对导数，改用 $v=uHM_l$ 作参数，在所需 $v$ 区间的固定加厚上仍有零阶界。$H=0$ 可略。任意固定高阶导数均有 $C_j l^4$ 上盖。事实上未预测的环和及显式一次导数模至多 $C l^4$，而归一后的磁插入减去条件均值有一致次高斯矩，由任意外表与任意实倾斜下的撤场方差上盖沿参数积分即得。因此可取高阶有限差商，将零阶小量传给前两阶，只损失任意小的固定幂。具体以步长 $l^{-(7+\eta_0)/n}$ 作 $n$ 阶 Taylor 插值，第 $j$ 阶损失至多 $l^{j(7+\eta_0)/n}$。取 $n$ 足够大得 (6)。

令 $V_l$ 为 $Z_l$ 在零处沿全一表的导数。它翻号奇，且
$$
 V_{2l}=K_l(0)V_l+S_l,\qquad
 S_l=K_l'(0)[1]Z_l(0)+D_l'(0)[1],\qquad
 \|S_l\|_\infty\lesssim g_l l^{-\eta_3}.
$$
此处用 (6) 时先取方向 $1/M_l$ 再乘回 $M_l$。令 $\ell$ 为 $\ell(\sigma_0)=1$ 的磁荷。定义
$$
                 q_\sigma=\ell(V_{r_0})+\sum_{l\ge r_0}\ell(S_l).
$$
由磁荷壳范数 $C/g_l$ 得绝对收敛。用[奇首项][signed]将去荷后的每档从 $2l$ 传到 $r$，代价至多 $C(g_r/g_l)(l/r)^{\delta'}$，系数尾直接估计，得到
$$
           \|V_r-q_\sigma Q_r\sigma_0\|_\infty
                           \lesssim g_r r^{-\eta_4}.
$$
对一般 $h$，用 $h-h_0$ 代替一次方向，在 $2l$ 盒上其 $k$ 阶差分至多 $C H(l/r)l^{-k}$，$k=0,1,2$。所以每档 $S_l$ 相应上盖多乘 $C H l/r$，初项多乘 $C H/r$，直接用奇传递界 $C g_r/g_l$ 求和。故
$$
       \|Z'_r(0)[h]-q_\sigma h_0 Q_r\sigma_0\|_\infty
                            \lesssim H g_r r^{-\eta_5}.            \tag{7}
$$

## 4　非线性余量

须先令 $\widehat Z_l(h)=Z_l(h)-q_\sigma h_0 Q_l^h\sigma_0$。它仍满足 (5)，因为减去的一项沿 $K_l(h)$ 精确传递。在 $l\le r$ 上用同一 $H$，由 (4)、(7) 得 $\widehat Z_l(0)$ 和 $\widehat Z_l'(0)[h]$ 分别有 $C l^{-3-\eta}$ 与 $C l^{-3-\eta}HM_l$ 上盖。对
$B_l=\widehat Z_l(h)-\widehat Z_l(0)-\widehat Z_l'(0)[h]$
用 (5)、(6)，有
$$
           \|B_{2l}\|_\infty
              \le\|B_l\|_\infty+C l^{-3-\eta}(HM_l)^2 .
$$
初项为 $O(H^2)$。取 $\eta$ 足够小使 $2(3-d)>3+\eta$，右边费用可加至 $C r^{-3-\eta}(H M_r)^2$。结合前两项即证 (1)。这里若只扣去零场预测 $q_\sigma h_0Q_l\sigma_0$，塔式递推会留下没有严格余幂的一档。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/thermal/rank.md
[power]: ../../20261213-single-source-dynamics/work/thermal.md
