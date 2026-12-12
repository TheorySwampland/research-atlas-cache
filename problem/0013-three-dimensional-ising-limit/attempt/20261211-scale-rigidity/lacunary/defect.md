# 推进后径向谱的绝对亏损

采用[径向谱 (1)–(4)](profile.md)、主端[磁零点 (1)–(5)](../sphere/residue.md)、t16v [双楔图核 (1)、(3)][core]及其候选输入。对照 10 [倾斜态 (1)–(3)][radial]，此处不输入同半径两项、磁二点幂、$d<3/2$ 或推进后有界的一次物理能量。只用检测点范数有界与弱方程所得的热表示。对长度初值的磁配对另须[磁零点稿 (1)](../sphere/residue.md)或相应替代条件。

## 极限密度

固定实际切线 $X$，$K_X(1)=1$，$g_X=\sqrt{K_X}$。在 $\epsilon\downarrow0$ 的列上取
$$
 \begin{gathered}
   r=(\epsilon^{-1}+\epsilon)/\sqrt2,\qquad
   l=(\epsilon^{-1}-\epsilon)/\sqrt2,\qquad
   \theta=l/r=1-s,\qquad s r^2=1+\epsilon^2,\\
   Y=X_{[r]},\qquad \lambda=\lambda_Y\to d>1,\qquad
   t_\epsilon=s^\lambda/K_X(r),\\
   Z_\epsilon=\sqrt{t_\epsilon}\,U_\epsilon e^{lP_X}v_r^X
                           \rightharpoonup Z .
 \end{gathered}
$$
这里 $v_r^X$ 即 $Y$ 单位下的半径一首态 $v$，$P_Y=rP_X$。列上只要求 $\sup\|Z_\epsilon\|<\infty$，总能抽取上式的弱收敛子列。按[磁零点稿的弱方程段](../sphere/residue.md#弱方程不需整份物理能量)，光面坐标 $b>0,k\in\mathbb R,\ 2ab=M^2+k^2$，外测度为 $db\,dk/b$，有
$$
      Z(b,k)=e^{-b-k^2/(2b)} b^{(d-1)/2} V(b),\qquad
      V(b)=e^{-(b-c)\Lambda^2/2} V(c)\quad(0<c<b).
$$
这里不使用该稿识别长度初值的后段。令 $H(b)=\|V(b)\|^2$，可能恒为零。

取[径向谱](profile.md)在 $Y$ 上的 $w,f,n,R_Y$，令
$$
        R_\epsilon(x)=\frac{R_Y(r^2 x)}{2\pi r K_X(r)},\qquad
        N_\epsilon(x)=\frac{n(r^2 x)}
                             {2\pi r K_X(r)\,w(r^2 x)^2}
                                     \qquad(x>0).
$$
进一步抽列，可使 $R_\epsilon\to R$ 在正开轴上局部一次收敛，$R$ 为非增的右连续代表，$N_\epsilon\to N$ 在每个内紧段上有界弱星收敛。结论是
$$
  \boxed{\begin{aligned}
       H(x)&\le N(x)\le R(x)\qquad\text{几乎处处},\\
       D(x)&=R(x)-H(x)\ge0,\qquad
       -x\,dD(x)\ \ge\ d\,\big[R(x)-N(x)\big]\,dx .
  \end{aligned}}                                                   \tag{1}
$$
第二行是不带磁归一因子的**绝对差**及其 Stieltjes 测度。尤其 $D$ 非增，在一点取零就对所有更大的 $x$ 取零。$R-N$ 是两份动量密度间的损失，已从 $D$ 的导数中另行计出。没有得到 $x^{(d-1)/2}D(x)$ 非增。

## 从真面谱到光面谱

在 $Y$ 单位中用 $p=|\mathbf P_Y|$，记 $Q_Y=D_Y^*|y|^2 D_Y$。推进后的三个乘子及一份型为
$$
 \begin{aligned}
   E_\epsilon&=U_\epsilon A_Y U_\epsilon^*
                     =r^2(b+\epsilon^2 a)/(1+\epsilon^2),\\
   P_\epsilon&=U_\epsilon P_Y U_\epsilon^*
                     =r^2(b-\epsilon^2 a)/(1+\epsilon^2),\\
   p_\epsilon&=U_\epsilon p U_\epsilon^*
                     =(P_\epsilon^2+r^2 k^2)^{1/2},\\
   U_\epsilon Q_Y U_\epsilon^*&=C_\epsilon/(1+\epsilon^2).
 \end{aligned}
$$
$C_\epsilon$ 采用[图核稿][core]记号。$p_\epsilon/r^2\to b$ 在联合谱上逐点成立。由虚移本征式的实部，
$$
       (1-\theta^2)\langle E_\epsilon\rangle_{Z_\epsilon}
          +(1+\epsilon^2)^{-1}\langle C_\epsilon\rangle_{Z_\epsilon}
                                  =\lambda\|Z_\epsilon\|^2 .
                                                                    \tag{2}
$$
角平均 $I_0$ 用[径向谱 (4)](profile.md)记号。在 $x>0$ 任一内紧段上
$$
  \begin{aligned}
   t_\epsilon I_0(2\theta p) f(p)^2\,dp
       &=(1+o(1))h_d(x)R_\epsilon(x)\,dx,\qquad p=r^2x,\\
   t_\epsilon I_0(2\theta p) n(p)\,dp
       &=(1+o(1))h_d(x)N_\epsilon(x)\,dx,\qquad
             h_d(x)=\sqrt\pi\, e^{-2x}x^{d-3/2}.
  \end{aligned}                                                     \tag{3}
$$
误差一致。用 $I_0(t)\sim e^t/\sqrt{2\pi t}$、$I_0'(t)/I_0(t)\to1$ 即可，两式由角积分作 $\sqrt t\,\varphi$ 换元和高斯支配直接得出。第一行左边乘 $p$ 是 $A_Y$ 加权谱，(2) 控制其除以 $r^2$ 后的总量。故 $R_\epsilon$ 局部一次有界，且在每个内紧段上最终非增，由稍靠左一段得局部一致上盖。抽列得到上述极限，且 $N\le R$。

第二行左边是 $Z_\epsilon$ 的 $p_\epsilon/r^2$ 谱在 $x>0$ 的部分。任一 $\chi\in C_c^\infty((0,\infty))$ 有
$\chi(p_\epsilon/r^2) Z_\epsilon\rightharpoonup \chi(b)Z$。普通范数下半连续并积分 $k$，得 $\int|\chi|^2 h_d H\le\int|\chi|^2 h_d N$。因此 $H\le N$ 几乎处处，$H$ 连续和 $R$ 右连续给出逐点 $H\le R$。

## 消去横向 Gaussian 的正型

取[径向谱 (3)](profile.md)在 $Y$ 单位中给出的非负型，按 $U_\epsilon$ 推进，记为
$$
     \mathfrak q_\epsilon
          =(1+\epsilon^2)^{-1}C_\epsilon+V_\epsilon,\qquad
     V_\epsilon=U_\epsilon A_Y
                         \frac{\Delta(e^{\theta P_Y}w)}{e^{\theta P_Y}w}
                                                  U_\epsilon^* .
$$
$V_\epsilon$ 在本页为实谱乘子。其极限与支配为
$$
 \boxed{\qquad
        V_\epsilon\longrightarrow k^2/b-1,\qquad
        |V_\epsilon|\le C(1+a+b).
       \qquad}                                                      \tag{4}
$$
确实 $E_\epsilon-P_\epsilon=(1+\epsilon^2)a$，故
$$
     E_\epsilon/(1+p_\epsilon)\le1+(1+\epsilon^2)a,\qquad
     E_\epsilon(1-P_\epsilon/p_\epsilon)\le2(1+\epsilon^2)a .
$$
原点可把比值定为零。将 $\Delta w/w=1+O((1+p)^{-1})$ 和 $\rho=-1+O((1+p)^{-1})$ 代入即给支配，其中 $(1-\theta)^2 E_\epsilon\le C(a+b)$。对固定 $a,b,k$ 保留下一项，$2E_\epsilon(1-P_\epsilon/p_\epsilon)\to k^2/b$，其余常数是 $-d+(d-1)=-1$。

写 $\chi_\epsilon=\chi(p_\epsilon/r^2)$，以下 $\chi$ 实。则
$$
 \boxed{\quad
   \liminf \mathfrak q_\epsilon[\chi_\epsilon Z_\epsilon]
      \ge \int_0^\infty |\chi(x)|^2 x h_d(x)\|\Lambda V(x)\|^2 dx .
    \quad}                                                         \tag{5}
$$
不能先用 $C_\epsilon$ 下半连续再从中扣去变化向量的范数。下面对正型整体作测试。

先记极限正型
$$
   \mathfrak q= b(-\partial_k^2+\Lambda^2)+k^2/b-1,\qquad
   \mathfrak q[z]=
       \|\sqrt b(\partial_k+k/b)z\|^2+\|\sqrt b\,\Lambda z\|^2 .
$$
平方式用 $k$ 分部积分。对 $z=\chi(b) Z$ 第一项为零，第二项正是 (5) 右侧。若 $z_\epsilon=\chi_\epsilon Z_\epsilon$，则 $z_\epsilon$ 的普通范数、$C_\epsilon$ 型和 $E_\epsilon/r^2$ 型有界。乘任意 $\eta_\epsilon=\eta(p_\epsilon/r^2)$，$\eta$ 实光滑紧支于正开轴，仍有同一结论。确实回到 $Y$ 单位，微分水平乘子只花 $O(r^{-2})$，和 $\sqrt{E_\epsilon}$ 的范数相乘为 $O(r^{-1})$。同样对有这些界的两槽，在 $C_\epsilon$ 型配对中将 $\eta_\epsilon$ 移到另一槽的误差为 $O(r^{-1})$。

取[图核稿][core]的双楔 Gaussian 向量 $\psi\in\mathcal D$，置 $\psi_\epsilon=\eta_\epsilon\psi$。该向量 $\psi$ 有一次物理能量算子图，因紧支群磨光后再取推进 Gaussian，群共轭的平移生成元系数至多指数增长。由 (4) 得 $V_\epsilon\psi_\epsilon\to (k^2/b-1)\eta(b)\psi$ 二次强收敛。用上一段的换槽及[主端弱方程段](../sphere/residue.md#弱方程不需整份物理能量)所用的图核配对，对 $z_\epsilon$ 与 $\psi_\epsilon$ 逐一使用，有
$$
 \begin{aligned}
     \mathfrak q_\epsilon(\psi_\epsilon,z_\epsilon)
                        &\to\mathfrak q(\eta(b)\psi,z),\\
     \mathfrak q_\epsilon[\psi_\epsilon]
                        &\to\mathfrak q[\eta(b)\psi].
 \end{aligned}
$$
图核配对只在固定槽用二次尾。变化槽只需 $C_\epsilon$ 和 $E_\epsilon/r^2$ 的型上盖，截断位置后 $((1+\epsilon^2)E_\epsilon/r^2)^{1/2}$ 作用在变化槽上弱收敛即可。固定槽的 $C_\epsilon$ 型上盖与收敛取 05 的二次尾及有界位置强收敛，出处同[图核稿][core]。

这些极限测试能在 $\mathfrak q$ 型图中逼近 $z$。具体取 $\eta=1$ 于 $\chi$ 的支撑上。$z$ 在[图核稿 (1)][core]的 $\mathcal G$ 中，因为 $b$ 在紧正段，$V$ 在该段可按长度热表示求导。先在 $\mathcal G$ 逼近，再乘 $\eta(b)$ 与一枚横坐标光滑紧支近似单位的 Fourier 变换 $\zeta(k)$。后者的物理平移保持右楔且与推进对易，卷积保持 $\mathcal D$，可并入初始楔内的局域磨光。固定 $\zeta$ 时 $k\zeta(k)$ 有界，$k$ 导数作用在乘子上也有界，故乘后按 $\mathfrak q$ 型图收敛到 $\zeta(k)z$。最后撤去横卷积，$z$ 的 Gaussian 和紧正 $b$ 支撑给 $\zeta(k)z\to z$ 于同一型图。用正性
$$
    \mathfrak q_\epsilon[z_\epsilon]\ge
           2\Re\mathfrak q_\epsilon(\psi_\epsilon,z_\epsilon)
                             -\mathfrak q_\epsilon[\psi_\epsilon]
$$
即得 (5)。

## 径向导数的上盖

以 $\chi(p/r^2)$ 局域化[径向谱 (3)–(4)](profile.md)。去掉微分 $\chi$ 所给的向量项只花 $O(r^{-1})$ 的范数，由 (2)。余下平方为
$$
         t_\epsilon\int \chi(p/r^2)^2 I_0(2\theta p)\,pD_w(p)\,dp .
$$
按[径向谱 (1)](profile.md)，在大 $r$ 时此式至多
$$
 \begin{aligned}
    &\frac{t_\epsilon}{2}
        \int \big[\chi(p/r^2)^2 I_0(2\theta p)\big]'
                        p w(p)^2(-R_Y'(p))\,dp\\
    &\qquad
       -\lambda t_\epsilon
        \int\chi(p/r^2)^2 I_0(2\theta p)(f(p)^2-n(p))\,dp .
 \end{aligned}
$$
第一行由径向分部积分。将 $-R_Y'(p)dp$ 换为 $2\pi r K_X(r)(-dR_\epsilon(x))$，同 (3) 的一致渐近使其极限为
$\int \chi^2 x h_d(-dR)$。这里 $I_0$ 的导数带来 $2\theta$，$\chi^2$ 的导数带来 $r^{-2}$，后者在正紧段乘局部一致有界的变差后趋零。第二行的极限是 $-d\int\chi^2 h_d(R-N)dx$。特别平方一致有界，故先前去掉的 $O(r^{-1})$ 向量项在平方中也无贡献。

和 (5) 合并，再用 $H'=-\|\Lambda V\|^2$，得 (1)。该证明也适用于 $H\equiv0$。若某个 $x_0$ 满足 $D(x_0)=0$，则在 $(x_0,\infty)$ 的任一内紧带，(3) 给相应截断向量的范数收敛，故 $\chi_\epsilon Z_\epsilon\to\chi(b)Z$ 二次强收敛。尚未证明出现这样的 $x_0$，也未从弱收敛排除零磁幅度。

[core]: ../../20261211-tangent-uniqueness/shell/ground/core.md
[radial]: ../../20261211-ising-c4-10-replica-coupling/extension/radial.md
