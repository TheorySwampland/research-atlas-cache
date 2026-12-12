# 真实有侧响应在所有楔余量上的可和推进误差

固定题定实际切线，采用 t16w [相反横调制 (1)、(3)、(5)](../../../20261211-conformal-locality/light/beat.md)、[固定极点 (1)–(4)](../../../20261211-conformal-locality/light/pole.md)、[全角 (1)–(5)](../../../20261211-conformal-locality/light/angle.md)，c4-07 [两楔 (1)–(6)](../../../20261211-ising-c4-07-radial-comparison/bending/strip.md)、[角壳 (1)](../../../20261211-ising-c4-07-radial-comparison/bending/sector.md)、[趋零降频 (4)](../../../20261211-ising-c4-07-radial-comparison/bending/doppler.md)，t16x [远楔的有界局域交换 (3)–(6)](../../../20261211-ising-kac-fold/mirror/remote.md)，及[整楔稿](wedge.md)与这些候选输入。这里需要保留涂抹后的**两侧精确共有的**真空向量，一直用到外楔送至无穷远。

## 结论

记 $R\ge2$ 为高调制，$d_R\ge1$ 满足全角稿 (1)，$f$ 为任意固定复光滑紧支时空窗。取与趋零降频稿相同的有侧点型 $B_{R,p}^\pm$，已除 $d_R$，取源 $\partial_v f$ 在 $p=(t,x,0)$ 的横剖面。采用整楔稿的 $E=1+A$、$T(p)$、$\tau_p$、$U_s$、$\alpha_s$，快度 $s$ 使 $v$ 乘 $e^s$，$u$ 乘 $e^{-s}$。记
$$
       \mathcal B_R^\pm=\int \tau_p(B_{R,p}^\pm)\,d^2p,\qquad
       Z_R=\mathcal B_R^+\Omega=\mathcal B_R^-\Omega,\qquad
       \omega_R(C)=\langle Z_R,C Z_R\rangle .
$$
此处的 $Z_R$ 是趋零降频稿的 $Z_R^{\rm app}$，与 $b^2\widehat f c_R/d_R$ 在每个固定正能量图的误差为 $O_f(R^{-\nu})$，某 $\nu>0$。对任意固定 $N$，存在与 $L,R$ 无关的上盖
$$
 \boxed{\qquad
     \sup_{C\in\mathcal W_+(L),\,\|C\|\le1,\ |s|\le1}
           |\omega_R(\alpha_s C-C)|
                    \le C_{N,f} (1+\log L)^{-N},\qquad L\ge2 .
       \qquad}                                                       \tag{1}
$$
左楔同理。与[整楔稿 (1)](wedge.md)相比，这里 **$R$ 可固定，$L$ 可一直到无穷远**。较大的余量使用软槽型差和真空角平均，避免在无穷多个尺度上重复支付主波近似误差。由此对 $2\le M\le L$，
$$
       \sup_{C,\, |s|\le\log(L/M)}
           |\omega_R(\alpha_s C-C)|\le C_{N,f}(1+\log M)^{-N}.       \tag{2}
$$
照[增长窗口 (1)](interval.md)的整数步求和即可，单步使用 $N+2$ 次幂。这里及下文 $W_\pm(L)$ 用 $x>|t|+L$ 或 $-x>|t|+L$，改为两根相应零坐标余量均大于 $L$ 只相差固定因子。

## 真实波的两种群导数

有
$$
        \sup_R\|\partial_s^j U_s Z_R|_{s=0}\|\le C_{j,f}
                       \qquad(j=0,1,\ldots).
                                                                    \tag{3}
$$
此外令 $N_\theta$ 为保持 $v$ 轴的零旋转
$$
      (u,v,y)\longmapsto
              (u,\ v+\theta y+\theta^2u/2,\ y+\theta u).
$$
其代表酉记为 $V_\theta$，则
$$
                    \|(V_\theta-1)Z_R\|\le C_f|\theta| .            \tag{4}
$$
核对时只用光前适配标架，见 t16w [极点稿的五份角频率](../../../20261211-conformal-locality/light/pole.md#五份角频率)。保持 $v$ 零射线与定向的推进、零旋转均在选取标架的二维子群内，故这里不动任何内部静止自旋。用相反调制稿 (5) 和负图的纵向点值，在 $db\,dk/b$ 中有
$$
 \begin{aligned}
     Z_R(b,k)&=b^2\widehat f(a,b,k)\,W_R(k),\qquad
                      a=(M^2+k^2)/(2b),\\
     W_R(k)&=\frac1{2d_R}\sum_{\lambda=\pm R}
        \left(J_{\rm mag}[F_R((m^2+k^2)/R^2)]
           -\mu_\lambda J_{\rm mag}
               [F_R((m^2+k^2-2\lambda k)/R^2)]\right).
 \end{aligned}                                                       \tag{5}
$$
$J_{\rm mag}$ 为磁嵌入，$m,M$ 分别为输入、输出质量。外部因子在 $\mu_\lambda$ 后按输出乘。纵向推进只缩放 $b$ 与 $a$，多次微分只是固定有限个改变了 $f$ 的同类波，故 (3) 由共同真空图给出。

零旋转使 $k$ 改变 $\pm\theta b$，$a$ 相应改变，其导数绝对值为 $|k|$。落在 $\widehat f$ 上的微分仍只改测试。落在 $W_R$ 上，用固定极点稿的密度宽度 $R^{-\kappa}$，相反调制稿 (5) 后的 $F_R'$ 上盖及 $\|\mu_\lambda\|\le1$，得到
$$
    \|W_R'(k)\|\le C R^{\delta_++2\kappa} (|k|+R)R^{-2}
                                  \le C(1+|k|) .
$$
确实 $k^2-2\lambda k\ge-R^2$，正分母最少保留常数倍 $R^{-\kappa}(1+m^2/R^2)$，磁质量积分按同稿支付 $R^{\delta_+}$，$\delta_+<1/4,\ \kappa<1/4$。因此 $b^3\widehat f W_R'$ 的平方按 $db\,dk/b$ 可积且一致，直接用 $(1+b+|k|)^{-j}$ 上盖。可在 $b$ 正紧带及 $k$ 紧段上先求弱导数，再在整条剪切轨道按向量值一维微积分积分，$db\,dk/b$ 不变。这证明 (4)。

## 余量不超过调制时

对 $2\le L\le R$，有某个 $\epsilon>0$ 使
$$
        \int_{|\mathbf y|>L}|D_{\mathbf y} Z_R|^2d\mu
                   \le C_f L^{-\epsilon}.                           \tag{6}
$$
这是全角稿 (2) 的同一证明保留有限参数。具体地，角壳稿 (1) 对固定角片外的二幂环取和，在 $\ell\le R^K$ 时用首项，在 $\ell>R^K$ 时用次项，得
$C_f(L^{-c_2/2}+R^{-c_2\nu}\log R+R^{m_1-Kc_2})$。取固定 $K$ 足够大。有限个固定旋向拼接时如全角稿 (3)，用全角稿所记的角截断主波，误差在 $E^{1/2}$ 图为 $O_f(R^{-\nu'})$，$\nu'>0$。**先把同一误差在所有环上的梯度平方相加**，不逐环付常数。锐时势的误差 $O_f(\ell^{-1/2})$ 可和。回到 $Z_R$ 也只需一次总图误差。用 $L\le R$ 即得 (6)。

再用全角稿 (5) 与真实波的图误差，给任意所需方向的推进连续模 $C_f(|s|+R^{-\nu'})$。故[远区平移 (1)、(4)](../../shell/ground/remote.md)的证明在这里给相同的有限参数界，额外加 $C_f R^{-\nu'}$ 即可。所有使用的梯度尾均在 $cL$ 处，$c$ 可取小于一。于是[整楔稿 (2)–(7)](wedge.md)逐步适用，磨光尺度取 $D=L^\alpha$，$0<\alpha<\min(\epsilon/4,\nu,\nu')$。两型负图差为 $O(R^{-\nu})$，不超过 $O(L^{-\nu})$，其余推进模误差亦为负幂。得到 (1)，本段甚至为 $C_f L^{-c}$。

## 余量超过调制时的角平均

现在 $L\ge R$。令 $C=C^*$ 为正楔内收缩，先作宽 $L^{-1}$ 的实光滑紧支概率平移卷积，所得记为 $D_L$。在 $|s|\le1$，态于 $\alpha_s C$ 和 $\alpha_s D_L$ 的期望相差 $O_f(L^{-1})$，只用 $Z_R$ 的一阶图。固定 $N$，取整数 $j>2N+2$，以实多项式乘概率高斯制成实核 $k$，积分一，$1$ 至 $j$ 次矩为零。存在性用多项式在此高斯权下的正定 Gram 矩阵。取
$$
   \sigma=(\rho\log L)^{-1/2},\qquad
   k_\sigma(u)=\sigma^{-1} k(u/\sigma),\qquad
   F(w)=\int k_\sigma(u-w)\alpha_u(D_L)\,du .
$$
$\rho>0$ 稍后固定足够小，先取 $L$ 足够大使 $\sigma\le1$。$F$ 是整函数。对 $0\le\theta\le\pi$，
$$
    |k_\sigma(u-s-i\theta)|
           \le C_j L^{C_j\rho}\sigma^{-1}
                        \exp(-(u-s)^2/(4\sigma^2)),\qquad
    \|F(s+i\theta)\|\le C_j L^{C_j\rho}.                             \tag{7}
$$
记 $X=F(s+i\pi),Y=F(s)^\sharp$，其中 $|s|\le(\log L)/8$。在真空上 $X\Omega=Y\Omega$，且对任意固定 $l\ge0$，
$$
                   \|A^l X\Omega\|\le C_{j,l} L^{C_j\rho-7l/8}.       \tag{8}
$$
事实上 $D_L$ 支在余量至少 $L/2$ 的正楔，故 $D_L=\tau_{(0,L/2,0)}D'$，$\|D'\|\le1$，$D'\in\mathcal W_+(0)$。将 $X\Omega$ 的积分围道移至 $\operatorname{Im}u=\pi/2$，见[向量半圈](tomita.md)。在该线上
$$
       U_{u+i\pi/2}D_L\Omega
               =e^{-(L/2)H_u} U_{u+i\pi/2}D'\Omega,\qquad
                      H_u\ge e^{-|u|} A .
$$
$H_u$ 是沿 $(\cosh u,\sinh u,0)$ 的时间平移生成元，与 $A$ 强可交换。这由实推进对平移的协变性、前向谱锥和半圈解析延拓给出。故 $A^l$ 的费用至多 $C_l L^{-l}e^{l|u|}$，与 (7) 相乘即得 (8)。

## 有侧型只在实快度的中央段交换

有固定 $m,q,\gamma>0$ 使
$$
  \|E^{-m}\mathcal B_R^\pm E^{-m}\|\le C_f R^q,\qquad
  \|E^{-m}(\mathcal B_R^+-\mathcal B_R^-)\mathbf1_{A\le d}\|
               \le C_f \min(R^{-\nu},R^q d^\gamma)
               \le C_f d^{\gamma_0}\quad(0<d\le1) .                  \tag{9}
$$
这是趋零降频稿 (4) 在共同平移后积分及几何插值，$\gamma_0>0$。也保留未截能带时的 $E^{-m}$ 两槽型差 $O_f(R^{-\nu})$。在 (8) 真空向量上按 $A\le L^{-1/2}$ 及余项分开，余项用足够高阶 (8)。得到
$$
      \|E^{-m}(\mathcal B_R^+-\mathcal B_R^-)X\Omega\|
               \le C_{j,f} L^{C_j\rho-c_0}
$$
某个固定 $c_0>0$。对 $|u|\le(\log L)/2$，$\alpha_u D_L$ 留有至少 $\sqrt L/2$ 余量，减去任意源平移仍严格在正楔。因此有**精确**交换
$$
      \mathcal B_R^+(\alpha_u D_L)\Omega=(\alpha_u D_L) Z_R
$$
及反射后的负楔版本。这里先把每份 $T(p)$ 搬过去，使用 $\tau_{-p}\alpha_u D_L$ 的有界楔交换。无需为撤去 $p$ 支付平移误差。强星极限与图交换见[向量半圈 (3)、(4)](tomita.md)。在余下实 $u$ 段只用
$$
        \|E^m(\alpha_u D_L)\Omega\|\le C L^m e^{m|u|}
$$
及 (9) 的粗界，对反射元相同。由于 $R\le L$，在 $|s|\le(\log L)/8$ 上，(7) 的高斯尾足以使这段所有误差为 $O_{j,f,\rho,B}(L^{-B})$，任意固定 $B$。故
$$
     \|E^{-m}(X-Y)Z_R\|\le C_{j,f,\rho} L^{C_j\rho-c_0}.             \tag{10}
$$
这里依次使用正楔交换、(9) 的软槽型差、$X\Omega=Y\Omega$ 及负楔交换。两条实边的真空波严格相同。

取 $H(w)=\omega_R(F(w))$。在实轴为实数，在上边 $Y$ 自伴，故 (10) 及 $Z_R$ 的图给 $|\operatorname{Im}H(s+i\pi)|\le C L^{C_j\rho-c_0}$。竖边只用 (7)。在宽度 $(\log L)/4$ 的矩形上，如[整楔稿 (6)](wedge.md)，用 $\cosh(s/2)\cos((\theta-\pi/2)/2)$ 除以 $\cosh((\log L)/16)$ 支付两条竖边。选 $C_j\rho<\min(c_0/2,1/32)$，则在 $|s|\le3$ 上虚部至多 $C L^{-c_1}$，$c_1>0$。实轴 Schwarz 反射后同一虚部界给 $|H'(s)|\le C L^{-c_1}$，$|s|\le1$。最后由 (3)，$u\mapsto\omega_R(\alpha_u D_L)$ 的任意固定阶导数一致有界，把推进移到两份波即可。用核的零矩和 Taylor 余项，
$$
       |H(s)-\omega_R(\alpha_s D_L)|\le C_{j,f}\sigma^{j+1}.
$$
合并并撤去微宽度平移卷积即得 (1)。一般收缩分为实虚两份，左楔用反向条带同证。证明没有要求 $Z_R$ 对每个旋转生成元有一致高阶图。
