# 变动自旋上限处的零纵位置与低质量

Lacia，ising-12。题定三维最近邻、单位耦合、精确临界、零场、无限自由态的实际切线。沿用[有限自旋降阶 (1)–(7)](cone/ladder.md)、t16w [整数速度 (1)–(3)](../20261211-conformal-locality/horizon/integer.md)、[慢纵剪切 (4)](../20261211-conformal-locality/disk/radon.md)、[纵位置 (1)–(4)](../20261211-conformal-locality/disk/one.md)、08 [单站 (3)](../20261211-ising-c4-08-even-spectrum/rotation/station.md)及所列候选依赖。按 08 的一般切线列读法，这里不加全一磁权假设。

## 有限上限的角传播

取切线列 $X_i$ 及正整数 $j_i\to\infty$。在正质量翻号奇内部空间用
$$
  J_i=M_i S_i,\qquad R_i=R_{j_i}(X_i),\qquad
  V_i(r)=\operatorname{ran}\mathbf1_{R_i\le r}
       =\{\Lambda_i\le r\}\cap\{|S_i|\le j_i\}.
$$
直写 $v=[v_i]$ 表任一固定自由超滤下普通范数有界列的类，要求 $v_i\in V_i(r)$，$r>0$ 固定，且质量高端谱紧。对 $N_i\to\infty$ 满足 $j_i/N_i\to d<\infty$，取慢纵位置测量 $\widetilde\rho$，以 $\zeta=bv_{\rm lab}/N_i,\ x=y-Y$ 记内部坐标。其可交换正算子值测量逐谱点读成概率测度。令 $P_0$ 是纵边际等于 $\delta_0$ 的谱事件，$P_{\rm sep}$ 是纵边际不是一枚点质量的事件。它们约化传递的 $M_*,\Lambda_*$。有
$$
   \boxed{\begin{gathered}
       \widetilde\rho(\zeta)=0,\qquad
       \widetilde\rho(\zeta^2)\le d^2
             \quad\text{在 } v\text{ 的谱测度几乎处处},\\
       (1-P_0)v=P_{\rm sep}v,\qquad
       \|\mathbf1_{M_*\le L}(1-P_0)v\|
                          \le C\sqrt{rL}\,\|v\|\quad (L>0).
   \end{gathered}}                                                   \tag{1}
$$
这不要求 $v_i$ 本身是磁系数向量。特别 $j_i=o(N_i)$ 时纵边际在整个 $v$ 上恰为零位置。

事实上，因 $|J_i|/N_i\le (j_i/N_i) M_i$ 在此带内成立，慢纵剪切的有限角速率部分适用。其纵窗保留了全部质量，所以不需要在两个无穷端另加质量。以 $T$ 记 $J_i/N_i$ 的传递。由整数速度稿，$e^{itJ_i/N_i}v_i$ 仍在 $V_i(r+|t|j_i/N_i)$。这同时给**真实**长度支撑。故对每个有理 $t$，剪切式将转动后质心为零、可见二阶矩至多为真实长度平方拉回到 $v$ 的交换谱，给
$$
     \widetilde\rho(x-t\zeta)=0,\qquad
     \widetilde\rho((x-t\zeta)^2)\le (r+|t|d)^2 .
$$
二阶矩可先对非负连续紧窗作单调逼近，一阶矩按其尾上盖恢复。取 $t=0,1$ 及正整数趋于无穷，即得第一行。因而单点时只能在零。最后一项用 08 单站 (3) 之前的
$\|\mathbf1_{\Lambda_*\le r} P_{\rm sep}\mathbf1_{M_*\le L}\|\le C\sqrt{rL}$
取伴随，因 $v$ 在真实长度 $r$ 以内。

还有任意有界 Borel 横窗 $g$ 的读数
$$
   \|(e^{itT}\mu_*(g)e^{-itT}-\mu_*(g))\mathbf1_{M_*\le L}v\|
                           \le 2C\|g\|_\infty\sqrt{rL}\,\|v\| .     \tag{2}
$$
这里 $e^{itT}$ 与 $M_*$ 强对易。剪切两次读数的差在 $P_0$ 为零，在其它部分至多付两次窗范数。所需 $\mathbf1_{M_*\le L}v$ 同样在角速率紧的空间，可先用连续窗再取极限。没有声称 $P_0$ 在原列上与 $R_i$ 交织。

## 归一极值列

令 $\delta=\delta_+=\beta-1/2<1/4$，$H_j=\sup_{X,s}h_X(1/s)^2 F_{X,j}(s)$。假设 $H_{j_i}\to\infty$。按尺度协变可选 $X_i$ 使 $F_{X_i,j_i}(1)\ge H_{j_i}/2$。这里换长度单位把 $s$ 化为一，磁场重新归一使 $K(1)=1$，因 $h_X(1/s)^2=sK_X(s)$，系数范数平方相应乘 $sK_X(s)$。固定 $r$ 上定义
$$
     a(v)=\lim_\omega c_{X_i}(v_i)/\sqrt{H_{j_i}},\qquad
        v_i\in V_i(r).
$$
它由统一上盖良定义。取 $0\le f\le1$ 实光滑，在 $[0,2]$ 为一，在 $[3,\infty)$ 为零。置
$$
       w_B=\left[
          f(R_i/B)\frac{z_{4B,j_i}}{\sqrt{H_{j_i}}}\right],
                                           \qquad B\ge1 .
$$
由滑动幂与整数速度稿 (3)，
$$
       \|w_B\|\le C B^\delta,\qquad
         \|M_* w_B\|\le C B^{\delta-1},\qquad
            |\langle w_B,v\rangle|=|a(v)|\quad (r\le 2B).           \tag{3}
$$
质量界在传递前已有，因 $T_{j_i}\le I$。特别 $v=w_1$ 满足开头条件，取 $r=3$，且 $a(v)\ge1/2$，因为每层用内窗与磁系数向量配对，$f=1$ 覆盖了单位短带。对每个固定 $r,k$，$P_{r,k}v$ 在 $v=w_1$ 时是否趋零不直接由此处的光滑窗推出，以下也不用该断言。若改取锐窗 $z_{1,j_i}/\sqrt{H_{j_i}}$，其质量高端紧性未在这里假设为自动。

## 一切长时窗的读数

令 $\chi$ 为支在 $[-1,1]$ 的实偶光滑概率窗的余弦变换。对开头的 $v$ 及 $B\ge\max(1,r)$，
$$
  \boxed{\begin{aligned}
   a(v)&=\langle w_B,\chi(BM_*)v\rangle,\\
   |a(v)|&\le C B^\delta\|\chi(BM_*)P_0v\|
                            +C\sqrt r\, B^{\delta-1/2}\|v\|.
  \end{aligned}}                                                     \tag{4}
$$
第一行先在原列用 $\cos(tM_i)$ 的传播和磁系数在每个固定层的不变性。它们使 $\chi(BM_i)v_i\in V_i(r+B)$ 且系数不变，所以 (3) 给等式，无需对随 $j_i$ 变化的低质量余项作一致估计。第二行在 $P_0$ 部分用 Cauchy。在其余部分，用 (1) 的末式按 $M_*\le1/B$ 及其后二幂带求和，得
$$
             \|\chi(BM_*)(1-P_0)v\|
                       \le C_\chi\sqrt{r/B}\,\|v\| .
$$
若概率窗取固定一枚，常数一致。也可先将 $\chi$ 放在 $w_B$ 一槽用单站 (3)。此法允许用任意总变差有界且归一的实偶时间测度，因为 (3) 已给 $w_B$ 的一阶质量界。

当 $r\ge1$，去掉 $\chi$ 后在 $B$ 上优化即有
$$
       |a(v)|\le C r^\delta
                   \|P_0v\|^{1-2\delta}\|v\|^{2\delta}.              \tag{5}
$$
取 $B=r\|v\|^2/\|P_0v\|^2$，投影为零时送 $B$ 到无穷。特别 $w_1$ 在 $P_0$ 上有一致正下盖。

## 临界逆质量矩

若 $a(v)\ne0$，(4) 给
$$
  \boxed{\begin{gathered}
        \|\chi(BM_*)P_0 v\|\ge c|a(v)|B^{-\delta}
                    \quad(B\ge B_0(v,r)),\\
        \int_{[0,1]} \min\{D^{2\delta},m^{-2\delta}\}\,
                    d\|\mathbf1_{M_*\le m}P_0v\|^2
              \ \ge\ c' |a(v)|^2\log(D/B_0)-C_\chi\|v\|^2
                    \qquad(D\ge B_0).
  \end{gathered}}                                                     \tag{6}
$$
确实第一式平方后乘 $B^{2\delta}$，按 $dB/B$ 从 $B_0$ 积至 $D$，内积分在质量 $m$ 处由所写最小值的常数倍上盖，$m>1$ 贡献至多常数倍总范数平方。此处零点若有原子也计入。分裂部分反而由 (1) 有有限的同阶逆质量矩，因 $2\delta<1$。

对每个 $p>1$ 还有
$$
       \|\mathbf1_{M_*\le u} P_0v\|
          \ge c_{p,v,\chi}
              \frac{u^\delta}{(1+|\log u|)^{p\delta}}
                    \qquad (0<u<u_0).                               \tag{7}
$$
这里在 (4) 中另选紧时 Gevrey 窗，阶 $p$，使 $|\chi(y)|\le C_p e^{-c_p|y|^{1/p}}$。取 $B=C u^{-1}(1+|\log u|)^p$，$C$ 充分大，$m>u$ 部分在第一式中可吸收。普通紧支光滑窗只需逐次分部，也给每个 $\epsilon>0$ 的 $u^{\delta+\epsilon}$ 版本。

**范围。** (1)–(7) 用的是变动阶真实交空间的磁泛函。给定 $j_i/N_i$ 有界，所有临界逆质量发散都集中在零纵位置。还没有证明 $N_i=o(j_i)$ 时仍无偏心读数，亦未将 $P_0$ 的横二阶矩识别成真实 $\Lambda_*^2$。

## 对单个测试放宽纵尺度

若只用 (1) 第二行及 (3)–(7)，对选定 $v$ 可以将 $j_i/N_i$ 有界放宽为 $|J_i|/N_i$ 在 $v_i$ 上的谱高端紧。确实由 t16w 纵位置 (4) 所用的均值论证，剪切读数保质量时单点只能在零。具体在 $v$ 上的相对横均值为零，若投到纵边际为非零单点的部分，剪切后在每个非零参量处横均值均非零，故与原投影向量正交，违背有限角速率空间的强连续性。此时只承诺单点情形的结论，未用二阶矩上盖。对偶 (4) 的分裂误差可一直在 $v$ 一槽估，故不要求 $w_B$ 在新纵尺度保角速率紧。

特别若[去掉零行的滤波 (7) 或 (9) 前第一种情形](cone/normal.md)发生，所得波 $v_i$ 可取每阶固定质量图一致有界，且 $|S_i|/j_i$ 在每个 $M_i\ge m>0$ 上趋零。由 $|S_i|\le j_i$，先分开低质量和高质量两端，即有 $\|(J_i/j_i)v_i\|\to0$。于是可选 $N_i\to\infty,\ N_i/j_i\to0$ 使 $J_i/N_i$ 在这些波上强趋零，仍有零站 (4)–(7)。这只给出一条较短的尺度列。
