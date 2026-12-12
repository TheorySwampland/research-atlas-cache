# 一次推进下的算子强极限和剖面乘积

**ising-05，Lacia，条件证明。** 采用[势 (1)–(8)](potential.md)、[弱极限 (1)–(7)](limit.md)及其候选输入。再用 t16x [真面网的楔模群和对偶](../../20261211-ising-kac-fold/modular/wedge.md)。本端另一份研究提出以推进的高斯卷积取双楔向量，见[局部复核](../energy/audit.md)。以下全在任意单条实际切线上。加强弱极限的步骤不要求联合梯度入域、质量密度或尺度律。

## 结论

记 $A$ 为物理正能量，$L_f$ 为真面梯度的位置型。在 $\mathcal H=L^2(\pi)$ 上令
$$
    I=D A^{-1/2},\qquad Q_f=I^* f I,\qquad
    Q_{\epsilon,f}=B_\epsilon Q_f B_\epsilon^* .
$$
$D$ 是物理梯度，$I$ 从去常数空间等距嵌入标记空间，在常数上补零。故 $\|Q_f\|\le\|f\|_\infty$，$Q_f$ 即按型定义的 $A^{-1/2}L_f A^{-1/2}$。沿用弱极限稿的 $(s,x,y)$、$u,v$、$a,b$ 和 $B_\epsilon$。$H_g=bG_g$，$G_g=\int g(Y+z)\mu(dz)$ 在真空补空间，真空上约定为零。则对任一有界连续的面函数 $f$，
$$
 \boxed{\qquad
       Q_{\epsilon,f}\ \xrightarrow[\epsilon\downarrow0]{\rm strong}\
                               G_{f(0,\cdot)} .
 \qquad}                                                           \tag{1}
$$
特别任意有限多枚有界连续 $f_1,\ldots,f_l$ 有**同一个** $\epsilon$ 下的强极限
$$
   B_\epsilon Q_{f_1}\cdots Q_{f_l} B_\epsilon^*
                     \longrightarrow G_{f_1(0,\cdot)}\cdots G_{f_l(0,\cdot)} .
                                                                    \tag{2}
$$
左侧相邻两个位置乘子之间保留 $II^*$，即闭梯度张成的投影。一般不将右侧换成单个 $G_{\prod f_j(0,\cdot)}$。

## 双楔向量

先令 $f(x,y)=\chi(x)g(y)$，实光滑紧支，$\chi$ 在零附近为常数。用
$$
       E_\epsilon=b+\epsilon^2a,\qquad
       d_\epsilon=b-\epsilon^2a,\qquad
       N_\epsilon=1+E_\epsilon .
$$
将 $T^M_{00}(f,0)$ 的推进乘 $\sqrt2\epsilon$ 记为 $\mathscr T_\epsilon$，即弱极限稿 (5)。有
$$
  \left\|N_\epsilon^{-1/2}
       \big[\mathscr T_\epsilon-
           E_\epsilon^{1/2} Q_{\epsilon,f} E_\epsilon^{1/2}\big]
                                        N_\epsilon^{-1/2}\right\|
                                          \le C_f\sqrt\epsilon .    \tag{3}
$$
这正是势稿 (1) 在 $B_\epsilon^*$ 搬运两槽后取 $\delta=\sqrt\epsilon$ 的型界，因 $B_\epsilon A B_\epsilon^*=E_\epsilon/(\sqrt2\epsilon)$。因此 $\mathscr T_\epsilon$ 对应的 $N_\epsilon$ 归一型一致有界。

有一组在 $\mathcal V=\operatorname{Dom}\sqrt A$ 中图稠密的向量 $\psi$，可同时写成
$$
                   \psi=J\Omega=C\Omega
$$
其中 $J,C$ 是右、左楔中的有界算子，各阶平移对易子有界。具体取右楔紧局域的光滑群卷积 $J_0$，用右楔模群 $\alpha_t=\operatorname{Ad}\Delta^{it}$ 和高斯概率密度 $p$，令
$$
             J(z)=\int p(t-z)\alpha_t(J_0)\,dt,\quad
     J=J(0),\quad C=\mathcal J J(i/2)^* \mathcal J .
$$
$\mathcal J$ 为右楔模共轭。Tomita 等式给 $C\Omega=\Delta^{1/2}J(i/2)\Omega=J\Omega$，因为 $J(z)\Omega=\Delta^{iz}J\Omega$。实模群是几何推进，反酉按楔反射搬运平移，各固定阶平移对易子范数至多随 $|t|$ 指数增长，故高斯积分后仍有界。尤其 $J,C$ 保持 $(1+A)^m$ 的所有整数阶图，也在 $N_\epsilon^{1/2}$ 的图和对偶上**一致**有界。后者用 $[b+\epsilon^2a,J]$ 一致有界插值得到，伴随同理。稠密性由弱极限稿的局域光滑向量图稠密及高斯收窄给出，因模群在 $\mathcal V$ 上强连续且范数至多指数增长。

## 真空波的两个原函数

将 $\mathscr T_\epsilon$ 沿 $v$ 在零处硬切成正、负两半。固定 $\epsilon$ 时按平移光滑的两槽配对，点型连续，故可用硬切。正段每个点与左楔类空，负段每个点与右楔类空。记正段在真空的像为 $\Sigma_\epsilon$，则
$$
          \mathscr T_\epsilon\psi
                =(C-J)\Sigma_\epsilon+J\mathscr T_\epsilon\Omega
                      \qquad\text{于足够高阶的图对偶}.             \tag{4}
$$
可先把每段端点稍移离零并涂抹，从而由 08 实时间应力的局域性得到交换，再对固定 $\epsilon$ 送回端点。对 $C,J$ 可先截断模积分，或在各开楔使用对偶。

在应力真空质量壳上，记 $t_{ij}$ 为 $T^M_{ij}\Omega$ 的偏振系数，公共谱测度用 $d\nu$，如弱极限稿 (7) 前。相位取 $e^{i(au+bv-ky)}$，$w=b-\epsilon^2a$。三次指标守恒给
$$
     a^2t_{vv}+2ab\,t_{uv}+b^2t_{uu}=k^2 t_{yy}.
$$
因此
$$
 \boxed{\begin{aligned}
  t_{vv}+2\epsilon^2t_{uv}+\epsilon^4t_{uu}
       &=w D_\epsilon+\epsilon^2 k^2\, t_{yy}/(ab),\\
  D_\epsilon&=t_{vv}/b-\epsilon^2t_{uu}/a,\\
  |D_\epsilon|&\le C(|w|+\epsilon |k|),\qquad |t_{yy}|\le C ab.
 \end{aligned}}                                                     \tag{5}
$$
最后一行，$b$ 与 $\epsilon^2 a$ 不在两倍以内时直接用 $|t_{vv}|\lesssim b^2,|t_{uu}|\lesssim a^2$。否则按守恒用 $k t_{vy},k t_{uy}$ 分别表示 $a t_{vv}+b t_{uv},b t_{uu}+a t_{uv}$，符号依横指标习惯而同。$t_{uv}$ 的剩项为 $-w t_{uv}/(ab)$，另两项由 $|t_{vy}|\lesssim b\sqrt{ab}, |t_{uy}|\lesssim a\sqrt{ab}$ 给 $O(\epsilon |k|)$。各系数界可直接按 08 [薄层的偏振](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#三维薄层)取。无零质量原子，故此处 $a,b>0$。

以 $\widehat g(k)=\int g(y)e^{-iky}dy$ 记横向因子，定义两个与 $\epsilon$ 无关的真空分布波
$$
      Z_v=i\widehat g(k)t_{vv}/b,\qquad Z_u=i\widehat g(k)t_{uu}/a .
$$
它们在足够高阶图对偶中。下面的余项却可在低阶加权图中估计，
$$
   \Sigma_\epsilon=\chi(0)(Z_v-\epsilon^2 Z_u)+R_\epsilon,\qquad
   \|N_\epsilon^{-1/2}R_\epsilon\|
        +\|N_\epsilon^{-1/2}\mathscr T_\epsilon\Omega\|
                      \le C_f\sqrt\epsilon .                        \tag{6}
$$
确实 $F_\epsilon(w)=\int_0^\infty\chi(\sqrt2\epsilon v)e^{iwv}dv$ 满足
$$
   |F_\epsilon(w)|\le\frac C{\epsilon+|w|},\qquad
   |wF_\epsilon(w)-i\chi(0)|\le C_j(1+|w|/\epsilon)^{-j}.
$$
其中对 $\chi'$ 分部时其支撑离零有正距。整窗时将第二式的 $i\chi(0)$ 换为零。以 $n=w/(\sqrt2\epsilon)$ 和 $E=E_\epsilon/(\sqrt2\epsilon)=\sqrt{n^2+k^2+m^2}$ 换变量，不变质量壳测度为 $dn\,dk\,d\rho(m)/E$ 乘固定常数，$\rho([0,L])\lesssim L$，两种偏振分别处理。按 (5)，两个余项均由
$$
    C_j\epsilon |\widehat g(k)|
       \left[(|n|+|k|)(1+|n|)^{-j}+\frac{k^2}{1+|n|}\right]
$$
上盖。乘 $N_\epsilon^{-1}$ 后的平方积分，使用 $N_\epsilon^{-1}\le C/(\epsilon E)$。另有 $\int E^{-2}d\rho(m)\le C/\sqrt{n^2+k^2}$，由质量线性上盖。故积分至多 $C_f\epsilon$，零动量附近亦可积。得 (6)。

## 主项其实在普通空间

(4)–(6) 与弱极限 (1)、(4) 在足够高阶图对偶内比较，对 $\chi(0)=1$ 给出
$$
           (C-J)Z_v=H_g\psi .
$$
可先对任意平移光滑的另一槽使用。右边是普通 Hilbert 向量，因为 $\psi$ 平移光滑，$G_g$ 有界且与 $b$ 强对易。交换 $u,v$ 并反射 $x$，由相反楔的同一证明有 $(J-C)Z_u=H_g^{\rm opp}\psi$。因而
$$
  \left\|N_\epsilon^{-1/2}
      [\mathscr T_\epsilon\psi
       -\chi(0)(H_g+\epsilon^2 H_g^{\rm opp})\psi]\right\|
                                         \le C_{f,\psi}\sqrt\epsilon .
                                                                    \tag{7}
$$
此处对硬切的主项先用定槽的高阶对偶再识别，不能分别给 $Z_v,Z_u$ 赋低阶范数。固定 $\epsilon$ 下 $N_\epsilon$ 图与 $1+A$ 图等价，故识别后按 (4)、(6) 及左右算子的一致对偶上盖得到 (7)。

## 去能量权

置 $m(t)=\sqrt{t/(1+t)}$。由 (3)、(7) 和 $N_\epsilon^{-1/2}\to (1+b)^{-1/2}$ 强收敛，
$$
          m(E_\epsilon) Q_{\epsilon,f} E_\epsilon^{1/2}\psi
                  \longrightarrow \chi(0)m(b)G_g b^{1/2}\psi
                  \qquad\text{强收敛}.
$$
两边从 $\mathcal V$ 到 $\mathcal H$ 一致有界，故可推广至全部 $\mathcal V$。$E_\epsilon^{1/2}\psi\to b^{1/2}\psi$ 强收敛，$b^{1/2}\mathcal V$ 的像在去真空空间稠密。这里用 02 的光向分解或 t16x 的谱锥及空间转动。具体地，零光动量的非零谱须在一条零射线上，转动后给不可数条正交谱子空间，与可分性相矛盾。零动量空间只有真空，由聚类。因此
$$
        m(E_\epsilon) Q_{\epsilon,f}\to \chi(0)m(b)G_g
                                       \quad\text{强收敛}.          \tag{8}
$$
$Q_{\epsilon,f}$ 和 $G_g$ 对真空均为零。

最后不能直接除去 (8) 中的 $m$。取 $p\in C_c^\infty(0,\infty)$。$d_\epsilon$ 生成的平移正是搬回原坐标时沿 $x$ 平移 $\sqrt2\epsilon$ 倍参数。因此
$$
 \|[p(d_\epsilon),Q_{\epsilon,f}]\|
           \le C_p\sqrt2\epsilon\|\partial_x f\|_\infty .
$$
先对每个平移由 $Q$ 的协变性及收缩上盖取差，再作 Fourier 积分即可。$d_\epsilon\to b$ 按联合谱逐点成立，且 $|d_\epsilon|\le E_\epsilon$。所以 $p(d_\epsilon)/m(E_\epsilon)$ 一致有界，强趋 $p(b)/m(b)$。将其左乘 (8)，再交换 $p(d_\epsilon)$ 与 $Q_{\epsilon,f}$，得到
$$
         Q_{\epsilon,f}p(b)\longrightarrow \chi(0)G_g p(b)
                                                   \quad\text{强收敛}.
$$
用 $p$ 穷尽即得 (1) 于指定的乘积窗。

## 一般连续位置权

取任一固定向量 $\psi$。置 $\omega_\epsilon(F)=\langle\psi,Q_{\epsilon,F}\psi\rangle$。由已证乘积窗，或弱极限稿 (1) 先在 $b^{1/2}\mathcal V$ 上再稠密延拓，$\omega_\epsilon$ 弱趋集中于 $x=0$ 的 (2) 型测度，总质量均为 $\|\psi-\langle\Omega,\psi\rangle\Omega\|^2$。由于
$$
              \|Q_{\epsilon,F}\psi\|^2
                             \le \omega_\epsilon(|F|^2),
$$
对 $f(0,\cdot)$ 作有界紧支光滑逼近，乘一固定的 $\chi$，$\chi(0)=1$，足以推出 (1)。在极限侧用交换概率测度的 Jensen 不等式即可。产品强收敛由各因子一致有界得到。本证明也适用于固定有界 Borel 位置权，其不连续点集对相应极限测度为零时在该向量上成立。
