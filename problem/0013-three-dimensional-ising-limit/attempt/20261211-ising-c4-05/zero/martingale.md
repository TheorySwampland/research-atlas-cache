# 给定局部记录时的复鞅差

ising-05 · Lacia。有限图候选证明。用 09 端[正虚角 (1)–(3)、(7)](../../20261211-ising-c4-09/tube.md)、t13t [删图 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)、01 端[小相位递增 (4)](../../20261211-c4-01-dilation-order/terminal/monotone.md)与本端[正钉覆盖 (1)](cover.md)。文中 $C,c$ 均为正的绝对常数。这里的 $P$ 可以是远离虚源的小盒壁，无需将虚源同远站 $y$ 分开。

## 结论

有限零场铁磁图 $G$，用 $E$ 记实零场期望，$Z(z)=E\exp(z\cdot\sigma)$。固定 $v\ge0$，$tv$ 在原图首根前，$0\le t\le1$。记 $W=\sigma(v)$，$M=Z(\mathrm i tv)$，$Q=-\partial_t\log M$。设 $P$ 与 $v$ 支撑不交。对 $T\subseteq P$ 及 $T$ 上的图样定义
$$
 \begin{aligned}
 A_T&=E[e^{\mathrm i tW}\mid\sigma_T]/M=L_T+\mathrm i U_T,\qquad
 V_T=\partial_t U_T,\\
 a_{w,T}&=\frac{E[\sigma(w)e^{\mathrm i tW}\mid\sigma_T]}
                 {E[e^{\mathrm i tW}\mid\sigma_T]},\qquad
 X_T+\mathrm i Y_T=a_{v,T},\\
 \Phi_T&=\arg A_T(+),\qquad D_T=\partial_t\Phi_T=X_T(+).
 \end{aligned}
$$
相位从 $t=0$ 沿正虚射线提升。单站下标 $y$ 表 $w=\delta_y$。$\Gamma_{y,v}(\mathrm i tv)$ 是全图在该复场下 $\sigma_y,W$ 的双线性协方差。假设 $\Phi_P\le B\le1/16$。则存在绝对常数 $K$，使
$$
 \boxed{\begin{aligned}
 & U_P,\quad H_P:=V_P+K B D_P U_P\quad\text{均为中心化递增函数},\\
 & \|U_P\|_\infty\le C B,\qquad V_P(+)\ge cD_P,\\
 & \operatorname{Cov}_0(\sigma_y,H_P)\le C\Gamma_{y,v}(\mathrm i tv)
          +C B D_P\operatorname{Cov}_0(\sigma_y,U_P)
                         \qquad(y\notin P).
 \end{aligned}}                                                     \tag{1}
$$
首两行对 $P$ 的任意子集也成立，使用该子集自身的 $D$。末行右端的误差只涉及局部记录上的 $U_P$，这是后续[收缩清环](barrier.md)所需的形式。

## 部分条件下的扇形与导数

由实背景相位单调，$\Phi_T\le\Phi_P$，用正实场趋向无穷读全正条件。固定 $T$，删去它后令 $b$ 为全正图样传给余图的实场，任意图样给出的 $h$ 满足 $|h|\le b$。以下在余图 $G'=G-T$ 用 $z=h+\mathrm i t v$，删图归一配分均取本图自己的零场均值。对所有 $|h|\le b$ 和 $0\le u\le t$，
$$
  |\arg Z_{G'}(h+\mathrm i u v)|\le B .
$$
对 $G'$ 的自由删图 $D$ 也有同一结论。确实先将实背景换为全正 $b$，再将 $b$ 作自由鬼键。加鬼图的特征函数等于全正条件特征函数的实部，沿剂量相位非减且终值 $\le B$，故仍在首根前。删图时鬼点的虚磁化即相位正切，逐项不增。

复协方差的删图公式为
$$
  \Gamma^{G'}_{jk}(z)=G'_{jk}
       E_K\left[\left(\frac{Z_{G'-K}(z)}{Z_{G'}(z)}\right)^2\right] ,
$$
其中 $G'_{jk}$ 表余图的零场二点。故每一项均在 $|\arg|\le4B$ 的扇形内。对下文所需的复到实比较，还要核对模的下盖。记
$$
 A^*(h)=\frac{Z_{G'}(h+\mathrm i tv)}
                   {Z_{G'}(h)Z_{G'}(\mathrm i tv)} .
$$
沿虚剂量积分协方差，得到
$$
 \partial_{h_j}\arg A^*\ge0,\qquad
 |\partial_{h_j}\log |A^*||\le \tan(4B)\,\partial_{h_j}\arg A^* .
$$
在有序盒 $[-b,b]$ 内，$\log|A^*|$ 的振幅至多 $2B\tan(4B)$，且零实场处该值为零。删图 $D$ 也满足此界。因 $Z_D(\mathrm i tv)/Z_{G'}(\mathrm i tv)\ge1$，每一项的模均下盖其纯实场值的固定倍数，故
$$
 \boxed{\quad
 \Re\Gamma^{G'}_{jk}(z)\ge c\,\Gamma^{G'}_{jk}(h),\qquad
 |\Im\Gamma^{G'}_{jk}(z)|\le \tan(4B)\Re\Gamma^{G'}_{jk}(z).
 \quad}                                                            \tag{2}
$$
允许任一支撑于余图上的非负权代替单站。图样下 $A_T$ 是把 $A^*(h)$ 再除以其正实平均，所以上面的振幅给出
$$
  |L_T-1|\le CB^2,\qquad L_T\asymp 1,\qquad |U_T|\le L_T\tan B.
$$

$\Delta$ 表同一 $T$ 上的任意向上图样差。记 $m_{y,T}=E[\sigma_y\mid\sigma_T]$。实场递增，积分 (2) 及使用 01 端小相位界给
$$
 \begin{aligned}
  &\Delta\Re a_{y,T}\ge c\Delta m_{y,T},\qquad
   |\Delta\Im a_{y,T}|\le \tan(4B)\Delta\Re a_{y,T},\\
  &\Delta X_T\ge0,\qquad |\Delta Y_T|\le\tan(4B)\Delta X_T,\qquad
    \Delta U_T\ge0,\qquad |\Delta L_T|\le C B\Delta U_T .
 \end{aligned}                                                      \tag{3}
$$
$X_T$ 为奇函数，故 $\|X_T\|_\infty=D_T$。又 $E[A_T a_{v,T}]=\mathrm i Q$，$E L_T=1$，从而
$$
    \|Y_T-Q\|_\infty
       \le \operatorname{osc}Y_T+|E[U_T X_T]|
       \le (2\tan(4B)+\tan B)D_T .
$$
这一步消去了靠近首根时可能很大的公共对数导数。直接求导得
$$
 \begin{aligned}
       V_T&=L_T X_T-U_T(Y_T-Q),\\
       |\Delta(V_T-X_T)|&\le CB^2\Delta X_T+CB D_T\Delta U_T .
 \end{aligned}                                                      \tag{4}
$$
更确切地，把乘积差中 $L_T\Delta X_T$ 留在主项，$U_T\Delta Y_T$ 的绝对值至多为同一端 $L_T\tan B\tan(4B)\Delta X_T$。因此对于 $B\le1/16$，
$$
        c\Delta X_T-C B D_T\Delta U_T\le\Delta V_T
            \le C\Delta X_T+C B D_T\Delta U_T .
                                                                    \tag{5}
$$
全正图样上 $V_T(+)\ge L_T(+)D_T[1-\tan B(2\tan(4B)+\tan B)]\ge cD_T$。取 $K$ 充分大，(5) 给 (1) 前两行，中心化由 $E A_T=1$。由于 $D_T\le D_P$，下文还可把 (5) 的 $D_T$ 换为 $D_P$。

## 对同一列揭示作两次分解

任定 $P$ 各站的揭示次序，$T_j$ 是前 $j$ 站，$T_0=\varnothing$。给定 $T_{j-1}$ 上的图样，$p_\pm$ 表下站真实零场的条件概率，$A_\pm=A_{T_j}(\sigma_{T_{j-1}},\pm)$，$\Delta_j$ 表这两端之差。全图复倾斜在 $T_{j-1}$ 上的相对密度为 $A_{T_{j-1}}$，下站复条件概率为 $p_\pm A_\pm/A_{T_{j-1}}$。所有分母非零。逐次用全协方差公式，有精确的双线性分解
$$
 \begin{aligned}
 \Gamma_{y,v}(\mathrm i tv)
  &=E[A_P\Gamma^P_{y,v}]\\
  &\quad+\sum_j E\left[
        p_+p_-\,\frac{A_+ A_-}{A_{T_{j-1}}}
            \Delta_j a_{y,T_j}\,\Delta_j a_{v,T_j}\right].
 \end{aligned}                                                      \tag{6}
$$
$\Gamma^P$ 是给定最后整份图样的复协方差。此式没有复共轭。首项被积函数在 $|\arg|\le5B$，和式中的各非零被积函数在 $|\arg|\le 3B+4B+4B=11B<\pi/2$。且 $|A_+ A_-/A_{T_{j-1}}|\asymp1$。取实部，由 (3) 得
$$
 \Gamma_{y,v}(\mathrm i tv)\ge
       c\sum_j E[p_+p_-\Delta_j m_{y,T_j}\,\Delta_j X_{T_j}].
                                                                    \tag{7}
$$

第二次在零场真实概率下用同一列揭示。因 $T_j\subseteq P$，塔式给
$$
       E[H_P\mid\sigma_{T_j}]=V_{T_j}+K B D_P U_{T_j}.
$$
此式对 $V$ 成立，因为真零场的条件化不依赖 $t$。由 (5)，上式右端的向上差至多 $C\Delta_j X_{T_j}+CB D_P\Delta_j U_{T_j}$。$\Delta_j m_{y,T_j}\ge0$，于是
$$
 \begin{aligned}
 \operatorname{Cov}_0(\sigma_y,H_P)
   &\le C\sum_j E[p_+p_-\Delta_j m_{y,T_j}\Delta_j X_{T_j}]\\
   &\quad+C B D_P\sum_j E[p_+p_-\Delta_j m_{y,T_j}\Delta_j U_{T_j}].
 \end{aligned}
$$
末和恰为 $\operatorname{Cov}_0(\sigma_y,U_P)$，首和由 (7) 上盖。这证明 (1)。用 $X$ 时只取部分记录自身的读数，无需把它当成完整 $X_P$ 的实条件期望。
