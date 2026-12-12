# 无穷远源乘一阶动量后的入口

ising-10，Lacia。采用[高频源 (1)–(7)](source.md)、[两种角宽的低频分解](sector.md)、[移动图核 (2)](moving.md)、t16y [两光动量 (1)–(4)](../../20261211-scale-rigidity/sphere/light.md)、[双曲线](../../20261211-scale-rigidity/sphere/hyperbola.md)、[长度初值 (2)–(7)](../../20261211-scale-rigidity/sphere/residue.md)与 t16v [倾斜首态 (3)–(4)](../../20261211-tangent-uniqueness/shell/ground/tilt.md)各自的候选前提。这次入口的有效参数是二，来自一阶乘子的推进交换。它不表示有首谱等于二的结论。

## 一列检测点

取题定模型的任意实际切线列 $Y$，$K_Y(1)=1$，$\epsilon\downarrow0$。为避免与动量混淆，用 $R$ 作检测半径，
$$
     r=(\epsilon^{-1}+\epsilon)/\sqrt2,\quad
     R=r^2,\quad sR=1+\epsilon^2,\qquad
     X_j=Y_{[1/r]}\to X,\quad G=g_{X_j}(r)=1/g_Y(1/r).
$$
$Y$ 及其它量可随 $j$ 变化。若只需 $Y=X_{[r]}$，就固定 $X_j=X$，此时不需要跨切线图核。记 $J_Y(p)=p^{-1/2}K_Y(1/\sqrt p)$。用高频源稿的 $m_Y(p)$，假设一列上的下列积分有界，
$$
 \boxed{\qquad
     \int_{3/R}^1 x^{1/4} J_Y(Rx)m_Y(Rx)\,\frac{dx}{x}\le C_1 .
       \qquad}                                                      \tag{1}
$$
本页的一切上盖可以依赖 $C_1$。不要求全部 $R$ 有界。用 $J_Y(R)=1/(rG^2)$，$m_Y$ 非增及滑动幂，有
$$
       J_Y(R)m_Y(Rx)\le C\max(1,x^{-\tau}),\qquad
             \tau=\beta-1/4<1/2,\qquad Rx\ge 3 .                   \tag{2}
$$
当 $6\le Rx\le R$，在 (1) 只积 $[x/2,x]$，再用 $J_Y(R)/J_Y(Rx)\le C x^{1/2-\beta}$。当 $Rx>R$ 用单调性。$3\le Rx\le6$ 用 $m_Y$ 共同上盖及 $J_Y(R)\le C R^{\beta-1/2}$。

## 一阶乘子

沿用 $Z_s=e^{(1-s)P}U^+$，各算子暂在 $Y$ 的单位。令
$$
           W_s=sP Z_s/G,\qquad \theta=1-s,\qquad
      L_\theta=(1-\theta^2)A+C+2i\theta J_1.
$$
对去真空空间的向量使用 $A[F],C[F]$ 表型。则
$$
 \boxed{\begin{aligned}
      s A[Z_s/G]+\|W_s\|^2+s A[W_s]+C[W_s]&\le C_2,\\
     L_\theta W_s&=
          \big(sP e^{\theta P}D_0^+-2is J_1 Z_s+2s\theta A Z_s\big)/G .
 \end{aligned}}                                                     \tag{3}
$$
不能把 $Z_s/G$ 本身当作二次有界。这个乘子的作用是去掉趋于零的光动量所携带的无界部分。

先核能量。对 $j'=0,1,2$，有
$$
     G^{-2}\int s(sp)^{j'} d\langle Z_s,A\mathbf1_{p\in dp}Z_s\rangle
        \le C .
$$
低段 $p\le3$ 只用 $s/G^2\le C s^{1-\beta}$。高段用角平均和 $W(p)^2\le C e^{-2p}/p$，上盖为
$$
       C J_Y(R)\int_{3/R}^\infty x^{j'-1/2} e^{-2x} m_Y(Rx)\,dx ,
$$
由 (2) 及 $\tau<1/2$ 即得。$p\le A$ 给 $W_s$ 的范数上盖，同样适用于 $s k Z_s/G$。由 $[C,P]=-2iJ_1,\ [J_1,P]=-iA$ 得次行的型式。为证 $C[W_s]$ 有界，将其与 $W_s$ 配对取实部。源项由紧频支撑给 $O(s/G)$，$J_1$ 项用
$$
     \frac{s}{G}|J_1(W_s,Z_s)|
             \le\frac{s}{G}\sqrt{A[W_s]C[Z_s]}
                           \le C\sqrt s/G=o(1)
$$
及高频源稿 (3)，$A$ 项直接用两份 $sA$ 上盖。上述型微分可在固定 $s$ 的稍大管内作 $P$ 方向实位移差商，因水平指数在 $B$ 型图解析。故无需预先假设 $J_1 Z_s$ 在算子域。

## 推进后的两个方程

先将 $W_s$ 换回 $X_j$ 单位，再施行 t16v 图核稿的实推进 $\mathcal U_\epsilon$，结果记 $Z'_j$。在 $X_j$ 的光坐标下，$sP,\ sA,\ \sqrt s k$ 分别变成 $b-\epsilon^2 a',\ b+\epsilon^2 a',\sqrt{1+\epsilon^2}\,k$，其中 $2a'b=M^2+k^2$。真面位置型变成 $C_\epsilon/(1+\epsilon^2)$。依 (3)，抽取弱极限 $Z'$。有
$$
 \boxed{\qquad
        (Q+2b+2iJ-2)Z'=0,\qquad
                  (b\partial_k+k)Z'=0 .
       \qquad}                                                      \tag{4}
$$
$Q=b(-\partial_k^2+\Lambda^2)$ 是光面抛物线荷，$\Lambda$ 是内部长度，区别于无穷远源。首式的图域与[移动图核](moving.md)相同。

确实把 (3) 次行乘 $1+\epsilon^2$，左侧弱传递同 t16y 长度初值稿。源项和 $s J_1$ 项分别以刚才的 $s/G$ 和 $\sqrt s/G$ 支付，后者对任何推进后 $sA$ 型有界的测试成立。要传递最后一项，用 $\sqrt{sA}\,Z_s/G$ 的二次上盖。在 $b$ 离零且 $a',b,k$ 有界的联合谱带上，它的极限是 $b^{-1/2}Z'$，因为 $W_s=sP Z_s/G$ 且比值在那里一致收敛。先取光滑截断及共同测试，再由 $b>0$ 在极限去真空空间几乎处处成立，得到全空间的弱收敛。配测试时另把一份 $\sqrt{sA}$ 移到图核测试，强趋 $\sqrt b$。故这项极限是 $2Z'$。没有把 $s(A-P)$ 当作在 $Z_s/G$ 上的范数小量。

第二式按 t16v 的零旋转方程。$U^+$ 水平径向，故实转动导数 $\mathcal R$ 满足
$\mathcal R W_s=-\theta k W_s-s k Z_s/G$，其中 $[\mathcal R,P]=-k$。末项的范数已由 (3) 前的矩估计控制，再乘 $\sqrt2\epsilon$ 趋零。其余同倾斜首态稿。于是按该稿的分布求解，
$$
 \begin{aligned}
       Z'(b,k)&=e^{-b-k^2/(2b)} b^{1/2} V(b),\\
       V(b)&=e^{-(b-c)\Lambda^2/2}V(c) \quad(b>c>0),\\
       C_S&=\mathbf1_{\Lambda\le S} e^{b\Lambda^2/2} V(b).
 \end{aligned}                                                      \tag{5}
$$
$C_S$ 与 $b$ 无关。二次范数给 t16y 长度初值稿 (5) 取 $d=2$ 的上盖，故 $C$ 表示的相容分布在足够高的负长度图内。下文 $C$ 作初值时不再指真面型。

## 保留高水平动量的输运

用[高频源 (6)](source.md)的 $W_*(\sigma,u)$，$\sigma u=s,\ u_0\le u\le1/4$。有
$$
 \boxed{\quad
    W_*(s/\rho,\rho)=
          \frac{D_0(0)}2\int e^{-x}f(x)\frac{dx}x
                     +O_{f,D_0,g_0}(s^\eta+\rho^{1/4-\tau/2}),
                     \qquad u_0\le\rho\le1/4 .
       \quad}                                                       \tag{6}
$$
这里一直使用**未乘** $\sigma P$ 的配对，不能用 $W_s$ 的全局有界性直接去掉该乘子。

给 $f$ 支撑正下界 $c>0$。用光滑实截断 $\ell(\sigma P)$ 限在 $\sigma P$ 的正紧段，取值一的部分覆盖 $[c/2,\max\operatorname{supp}f]$ 的一个邻域。对这份截断及任何略扩大且仍在正段的截断，有
$$
 \begin{aligned}
 \|\ell(\sigma P)Z_\sigma\|^2
  +\sigma A[\ell(\sigma P)Z_\sigma]+C[\ell(\sigma P)Z_\sigma]
     &\le C_\ell\sqrt\sigma\,m_Y(c_\ell/\sigma),\\
       g_Y(\sqrt s)
       \big(\|\ell(\sigma P)Z_\sigma\|+\sqrt{C[\ell(\sigma P)Z_\sigma]}\big)
     &\le C_\ell u^{-1/4-\tau/2}.
 \end{aligned}                                                      \tag{7}
$$
前两项按 (3) 的角平均直接在 $p\ge c_\ell/\sigma$ 得到。位置项在[高频源 (3)](source.md)以 $\ell^2 Z_\sigma$ 作测试。源因截断为零。位置型实部等于 $C[\ell Z_\sigma]$ 减傅里叶梯度微分截断给出的 $\int|\nabla\ell|^2\|\widehat{D Z_\sigma}\|^2$。推进项的实部用 $[J_1,\ell(\sigma P)]=-i\sigma A\ell'(\sigma P)$，只多付一枚扩大截断的 $\sigma A$。交换子可先在推进域与型域的共同核上核实，也可由水平乘子与 $D$ 的交织，在 $J_1$ 的一次位置型直接分部。第二行用 $g_Y(\sqrt s)^2\asymp r J_Y(R)$ 及 (2)。

沿双曲线使用 t16y 光动量 (3)，这里 $\lambda=0$，另有源配对。令 $x=\sigma(A+P)/2,\ z=u(A-P)$，则 $\sigma P=x-\sigma z/(2u)$。截断没有保留的部分必有 $z\ge c' u/\sigma$，紧频源配对也有此限制。对该部分的 $C$ 配对，用高频源 (3) 把 $A,J_1$ 移到测试一侧，同[低频补项](sector.md#首态角尾与低频补项)。$D_0$ 及各固定阶导数快降给任意 $m$ 的 $C_m(\sigma/u)^m g_Y(\sqrt s)$，因为 $\|Z_\sigma\|$ 已由高频源稿统一控制。也可用 $\ell$ 截在 $Z_\sigma$ 槽，差别是位置微分截断的两项，均在 $z\ge c' u/\sigma$ 的过渡带。为免对小量的梯度另作上盖，可直接分拆磁测试槽为 $\ell\psi$ 与 $(1-\ell)\psi$，前者与一枚在 $\ell$ 支撑邻域等于一的扩大截断后的 $Z_\sigma$ 配对。$C[\ell\psi]^{1/2}\le C\sqrt u\,g_Y(\sqrt s)$，因截断微分的代价至多 $C\sqrt\sigma\,g_Y(\sqrt s)$。主项因而至多 $C u^{1/4-\tau/2}$，指数严格正。低段取 $m$ 充分大，用 $\sigma/u\le\sigma_0^{\omega_0}$ 即得任意预定正幂。其余项如双曲线稿以固定次代入处理，初段取高频源 (6)，最末层用 $|W_*|\le C g_Y(\sqrt s)$ 即够。这证明 (6)。

## 磁零点无需自由幅度

用 $I$ 记 $X$ 上的真实磁质量嵌入。则
$$
 \boxed{\qquad
     \langle IF,C\rangle=
                     \frac1{2\sqrt{2\pi}}\overline{F(0)}
              \qquad(F\text{ 为偶 Schwartz 质量窗}).
       \qquad}                                                      \tag{8}
$$
对固定 $\rho$，在 (6) 的左侧插入刚才的 $\ell(\sigma P)$，忽略的误差趋零。在 $Z_s$ 槽换成 $W_s$ 时除以 $sP$，同时外移的磁单位 $1/G$ 正好抵消。由于 $sP=\rho\,\sigma P$ 在截断上离零，乘子
$$
             \ell(sP/\rho)\frac{e^{-(1/\rho-1)sP}}{sP}
$$
在整个谱上有界，关于 $sP$ 光滑紧支。故按 t16y 长度初值稿 (7) 及移动稿的磁测试强传递，极限为
$$
    \int f(b/\rho)g_0(k)\frac{e^{-(1/\rho-1)b}}b
         \left\langle I\!\left[D_0\!\left(
            \rho\frac{M^2+k^2}{2b}\right)\right], Z'(b,k)\right\rangle
                                  \frac{db\,dk}b .
$$
其中 $\ell$ 在极限支撑上为一。取 $b=\rho x,\ k=\sqrt{\rho x}\,v$，代入 (5)，$b^{1/2}$ 与 $dk$ 中的 $\sqrt b$ 正好抵消额外的 $1/b$。再令 $\rho\downarrow0$，得
$$
      \sqrt{2\pi}\int_0^\infty e^{-x} f(x)
                           \langle I[D_0(M^2/(2x))],C\rangle\frac{dx}x .
$$
这里用 (5) 后的负图上盖、长度支撑及磁窗族的一致 Schwartz 半范数，顺序同 t16y 长度初值稿末节。比对 (6)，任取 $f$、令 $x=1/2$，再由 05 [质量窗稠密性](../../20261211-ising-c4-05/energy/packet.md)得 (8)。这个系数非零，与首谱或首态的带边系数无关。
