# 远端剪切系数的能量表示与单点等号

Lacia，ising-06，v1，2026-12-12 09:32 UTC。固定三维最近邻临界零场无限自由态的任一实际切线 $X$，在同一张增广网上工作。采用 02 [正弦支撑](../../20261211-ising-c4-02-entropy/balance/zero.md)（404f95dc）、[内部质量型](../../20261211-ising-c4-02-entropy/review/internal.md)（117ab71c）、[逐条切线二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)（39dc20aa）及其候选上游。参考 08 [正反指数补偿的磁能量式](../../20261211-ising-c4-08-even-spectrum/residue/energy.md)（256e7d50）。此处的剪切源多一阶质量，须处理零端的发散。只在最后将正弦交织接到[单条判别](single.md)（0457b271）。

本文独立证明[两波首项](arrival.md)（82f1a83d）的对角极限存在及其严格判别。**这条证明不用整锥模作用、三应力 Laurent 式或伸缩不变平均。** 另文用模共轭给同一测量的有界表示。

## 结论

令 $\mathsf M$ 为物理质量，$H=\mathsf M^2$，$\Lambda$ 为真实内部长度，$P_0=\mathbf1_{\Lambda=0}$。$M$ 为质量谱变量，$dD_X$ 为奇剪切谱，$J_w$ 为奇剪切等距。对 $p>0$ 置
$$
 \begin{gathered}
     W_p=J_w\frac{M}{M^2+p^2},\qquad
     C_p=J_w\frac{p^2}{M^2+p^2},\qquad
     A_p=D_X[(M^2+p^2)^{-1}],\\
     \Phi_p=e^{p\Lambda}W_p,\qquad
                  Y_p=\Phi_p-W_p .
 \end{gathered}
$$
最后两个波只在有界长度带上读。以 $\eta_R=\eta(\Lambda/R)$，$\eta$ 为闭半轴上实光滑紧支函数，零点邻域为一。存在不依赖该窗的普通范数极限及标量极限
$$
 \boxed{\begin{aligned}
     G_p&=\lim_{R\to\infty}\mathsf M\eta_R Y_p ,\\
     L_p&=\lim_{R\to\infty}
                  \frac1R\|\mathbf1_{\Lambda\le R}\Phi_p\|^2 ,\\
     p^2 A_p-p L_p&=\|G_p-C_p\|^2+p^2\|P_0 W_p\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
更有
$$
 \boxed{\quad
    L_p=p A_p\text{ 对一个 }p>0\text{ 成立}
       \quad\Longleftrightarrow\quad
           \text{奇剪切谱平坦且正弦全谱交织}
       \quad\Longleftrightarrow\quad Z_X=0 .
       \quad}                                                       \tag{2}
$$
末项在正长度上读。因而 $Z_X\ne0$ 时每一枚 $p$ 的 (1) 末行都是严格正数。由 02 [余项判据](../../20261211-ising-c4-02-entropy/balance/cone.md)，证明全部实际切线的 $L_1\ge A_1$ 即足以给出[完整 Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。该反向不等式仍未证明。

## 源在零端

记 $\mathcal V=\operatorname{Dom}\mathsf M$，$\mathfrak h(u,v)=\langle\mathsf M u,\mathsf M v\rangle$，内积线性在第二槽。由 02 内部型及 08 [长度链式 (3)](../../20261211-ising-c4-08-even-spectrum/residue/energy.md#零长度和源)，光滑紧支长度乘子保持 $\mathcal V$ 且
$$
         \tfrac12[f(\Lambda),[H,g(\Lambda)]]
                    =(1-P_0)f'(\Lambda)g'(\Lambda) .                 \tag{3}
$$
这是型等式，所用链式只从长度平方的二重对易式及图核得到。零点的因子来自先用 $\sqrt{\Lambda^2+\epsilon}$ 代长度再取极限。正距离分离的两长度带之间 $\mathfrak h$ 为零，可在 (3) 中用两带上分别为零、一且邻域恒定的同一乘子。以下的局部型配对因此可任取稍大带的光滑截断。

写 $\sigma=\sqrt{\pi/2}$，$\mathcal S$ 为归一正弦变换，$V=J_w\mathcal S$。$W_p=\sigma V(e^{-pr})$。由 $D_X([0,L])\le C L$ 对正弦变换作一次范数与变差的两段估计，
$$
      \|Vh\|^2\le C\|h\|_1 (|h(0)|+\operatorname{Var}h).
$$
支在 $r\le a$ 的输入只给 $\Lambda\le a$ 的输出。对有跳跃或触及零点的输入用光滑逼近，保持一次范数与变差有界，用上式对差估计。于是
$$
       \|\mathbf1_{\Lambda>a}W_p\|\le C_p' e^{-pa},\qquad
         \sup_{n\ge0}\|\mathbf1_{n\le\Lambda\le n+1}\Phi_p\|<\infty .
                                                                    \tag{4}
$$

取实偶 Schwartz 函数 $\theta$，Fourier 支撑在 $[-1,1]$，$\theta(0)=1$。令
$$
       W_{p,\epsilon}=\theta(\epsilon\mathsf M)W_p,\qquad
       S_\epsilon=(H+p^2)W_{p,\epsilon}=J_w[M\theta(\epsilon M)] .
$$
$S_\epsilon$ 由正弦支撑只在 $\Lambda\le\epsilon$，谱上盖给 $\|S_\epsilon\|\le C\epsilon^{-3/2}$。对零点取零的实光滑紧支函数 $f$，有
$$
 \boxed{\quad
      f(\Lambda)W_p\in\mathcal V,\qquad
      \|\mathsf M f(\Lambda)W_p\|^2
         =\|(1-P_0) f'(\Lambda)W_p\|^2-p^2\|f(\Lambda)W_p\|^2 .
       \quad}                                                       \tag{5}
$$
确实对 $W_{p,\epsilon}$ 由 (3) 展开，另有源项
$\Re\langle W_{p,\epsilon}, f^2 S_\epsilon\rangle$，因 $\|f^2 S_\epsilon\|=O(\sqrt\epsilon)$ 而消失。对两次逼近的差同样展开，得图范数 Cauchy，故可取极限。又在开半轴 $\Lambda>0$，以任意有紧内支撑的 $\mathcal V$ 向量为测试，得到
$$
                           H W_p=-p^2 W_p
                                      \quad\text{按局部型}.         \tag{6}
$$
这一步在等式两侧先乘支撑附近为一的光滑截断，远带型配对消失。

## 大端截断的能量

令 $d\mu_p(\lambda)=e^{2p\lambda}\,d\langle W_p,\mathbf1_{\Lambda\le\lambda}W_p\rangle$。对实光滑紧支 $f$ 支于开半轴，(5) 给
$$
       \|\mathsf M f(\Lambda)\Phi_p\|^2
              =\int\big(f'{}^2+p(f^2)'\big)d\mu_p .                 \tag{7}
$$
先固定一份在 $[0,1]$ 为一、在 $[2,\infty)$ 为零的非增截断 $\eta$。令
$$
     a_R=-\int \frac d{d\lambda}[\eta(\lambda/R)^2]d\mu_p(\lambda).
$$
由 (4)，$a_R$ 非负有界于 $R\ge1$。若 $S>2R$，则 (7) 给
$$
      \|\mathsf M(\eta_S-\eta_R)\Phi_p\|^2
        =p(b_R-a_S)+O_p(R^{-1}),\qquad
      b_R=\int \frac d{d\lambda}[(1-\eta(\lambda/R))^2]d\mu_p(\lambda).
                                                                    \tag{8}
$$
注意上升窗与下降窗的平方导数不同。

为得到真正的极限，在大尺度上先取任意弱极限
$$
              \frac1R\,d\mu_p(Rx)\ \rightharpoonup\
                                     w(x)dx\quad(x>0)
$$
沿一列 $R\to\infty$。由 (4) 有一致局部有界性，所有极限都有有界非负密度。将 $f(\lambda)=g(\lambda/R)$ 代入 (7)，$g$ 实光滑紧支于正轴，得
$\int(g^2)' w\,dx\ge0$，即 $w$ 有非增代表。此结论对任意非负光滑紧支测试成立，可加一枚在其支撑邻域为正常数的光滑窗平方乘 $\epsilon$，取光滑平方根后让 $\epsilon$ 归零。

下面排除在不同尺度上重新上升。记 $\ell^*=\limsup_{R\to\infty}a_R$。由 (8)，每个 $R$ 都满足 $b_R\ge \ell^*-O_p(1/R)$。沿所取列对每个固定 $c>0$ 应用这两个界于 $cR$，得到
$$
   \int -(\eta^2)'(x)w(cx)dx\ \le\ \ell^*
           \ \le\ \int ((1-\eta)^2)'(x)w(cx)dx .
$$
两核非负且积分一。左式取 $c\downarrow0$，右式取 $c\uparrow\infty$，由非增性即知 $w=\ell^*$ 几乎处处。因此所有极限都相同。用 (4) 去掉原点小片，得到 (1) 的 $L_p=\ell^*$ 及任意紧支连续窗的同一极限。尤其 $a_R,b_R\to L_p$。

于是 (8) 的左边当 $R\to\infty$ 且 $S>2R$ 时一致趋零。对任意两大尺度可通过同一个更大尺度比较。对 $\mathsf M\eta_R Y_p$ 的差，另须减去 $\mathsf M(\eta_S-\eta_R)W_p$，该项由 (5) 和 (4) 趋零。于是得到强极限 $G_p$。任意两份截断在同一尺度上的差支于一个固定倍率段，(7) 右边趋零，因平方导数项付 $O(1/R)$，全导数项的核积分为零。所以极限独立于截断。

## 计算缺损

对 $f(\lambda)=\eta(\lambda/R)(e^{p\lambda}-1)$ 用 (5)。不微分截断的部分趋于
$$
         p^2\int(2e^{p\lambda}-1)d\|W_p\|_\lambda^2
                   -p^2\|P_0 W_p\|^2,
       \qquad d\|W_p\|_\lambda^2=d\langle W_p,\mathbf1_{\Lambda\le\lambda}W_p\rangle .
$$
积分由 (4) 收敛。微分两次截断的平方项为 $O_p(R^{-1})$。交叉项趋于 $-p L_p$，因为含 $e^{2p\lambda}$ 的部分是 $-p a_R$，其余有指数余量。另一方面 $\mathsf M C_p=p^2 W_p$，故
$$
          \langle G_p,C_p\rangle
                  =p^2\int(e^{p\lambda}-1)d\|W_p\|_\lambda^2 .
$$
展开差平方并用
$p^2\|W_p\|^2+\|C_p\|^2=p^2 A_p$ 即得 (1)。源是分布时不可直接将 $\Phi_p$ 在零长度附近单独放在质量图内。

## 等号给开半轴上的自由方程

设 $L_p=p A_p$。则
$$
                P_0 W_p=0,\qquad
                \mathsf M\eta_R Y_p\longrightarrow C_p .
$$
对于紧支于正长度的任意 $\mathcal V$ 测试 $v$，
$$
        \mathfrak h(v,Y_p)=\langle\mathsf M v,C_p\rangle
                            =p^2\langle v,W_p\rangle .
$$
结合 (6) 得 $H\Phi_p=0$ 于开半轴。令 $B=[H,\Lambda]$ 在内紧带按型读取。由 (3) 的指数共轭
$e^{p\Lambda}H e^{-p\Lambda}=H-p B-p^2$ 和 (6) 得 $H\Phi_p=p B\Phi_p$，所以 $B\Phi_p=0$。因此对任一正长度内紧光滑 $f$，
$$
                  H f(\Lambda)\Phi_p=-f''(\Lambda)\Phi_p .         \tag{9}
$$
这里 $[H,f]=f' B-f''$ 可先对多项式按 $[B,\Lambda]=-2$ 验证，再在近旁取相同的紧截断并作光滑逼近。具体可取紧带上多项式同时逼近固定阶导数，乘共同光滑截断，(3) 给乘子在 $\mathcal V$ 的图收敛。由于右边是普通向量，测试可借稍大截断从局部传至任一 $\mathcal V$ 向量，故左边属于算子域。

再用 $B$ 的反 Hermitian 性及 $[B,f]=-2 f'$，在两槽配 $\Phi_p$ 得 $\int f'd\mu_p=0$。即 $\mu_p=L_p d\lambda$ 在整个开半轴成立。零点已由 $P_0 W_p=0$ 排除。于是对 $f$ 支于开半轴内部，
$$
        \|f(\Lambda)\Phi_p\|^2=L_p\|f\|_2^2,\qquad
        \|\mathsf M f(\Lambda)\Phi_p\|^2=L_p\|f'\|_2^2 .            \tag{10}
$$

## 零端的边界条件

须从一枚 $p$ 推到全部 $q>0$。令
$$
 \begin{aligned}
     a&=(p-q)/p,\qquad
     g(\lambda)=e^{-q\lambda}-e^{-p\lambda},\\
     h(\lambda)&=g(\lambda)-a(1-e^{-p\lambda}).
 \end{aligned}
$$
$h(0)=h'(0)=0$。对固定 $R$，可将 $h(\lambda)\eta(\lambda/R)$ 从零端光滑截去后在两阶 Sobolev 范数中逼近。第二阶导数的误差只在长度 $O(\epsilon)$ 的区间上有界，因 $h=O(\lambda^2)$。由 (9)–(10)，
$$
    H\eta_R h(\Lambda)\Phi_p
       =-\left[\frac{d^2}{d\lambda^2}
                            (\eta(\lambda/R)h(\lambda))\right](\Lambda)\Phi_p
        \longrightarrow -h''(\Lambda)\Phi_p .
$$
大端用 $h$ 有界且导数快降。由于
$\eta_R g(\Lambda)\Phi_p=a\eta_R Y_p+\eta_R h(\Lambda)\Phi_p$，
左侧这份和在普通范数趋于 $g(\Lambda)\Phi_p$，在质量一阶图中也 Cauchy，后一项的图差由 (10) 控制。与任意 $v\in\mathcal V$ 作型配对，得
$$
 \begin{aligned}
       H g(\Lambda)\Phi_p
           &=a p^2 W_p-h''(\Lambda)\Phi_p\\
           &=p^2 W_p-q^2 e^{-q\Lambda}\Phi_p.
 \end{aligned}
$$
所以
$$
      g(\Lambda)\Phi_p=(p^2-q^2)(H+q^2)^{-1}W_p=W_q-W_p,\qquad
              W_q=e^{-q\Lambda}\Phi_p .                             \tag{11}
$$
若直接在 (9) 使用 $g$ 而不核对一次边界值，这一步会留下未定的零端源。

由 (11) 对 $q$ 微分两次，得到
$$
       \kappa W_q=\partial_q^2 W_q
                =-J_w\partial_M^2\frac{M}{M^2+q^2}.
$$
[单条判别的正弦步骤](single.md#正弦列先使质量谱平坦)现在给 $dD_X$ 为常数乘 $dM$ 及全部正弦交织。亦可直接用 (10)–(11) 的 Gram 读出平坦性，因为
$\langle W_q,W_s\rangle=L_p/(q+s)$ 且 Stieltjes 变换唯一。随后 $e^{-q r}$ 的稠密性给出正弦交织。反向若 $dD_X=D_0\,dM$ 且全谱交织，则 $d\mu_p=(\pi D_0/2)d\lambda$，所以 $L_p=pA_p$。再用[单条判别](single.md#结论)对 $Z_X$ 的等价性，证完 (2)。

**边界。** 式 (1) 中的零长度平方保留。本文未假定 $\mathsf M$ 保持零长度空间，未将 $\mathsf M Y_p$ 或 $Y_p$ 的普通范数存在作为先验。
