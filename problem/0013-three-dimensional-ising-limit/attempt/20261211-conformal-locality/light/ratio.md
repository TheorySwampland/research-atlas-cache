# 光线剖面两侧的距离比

依赖 [02 的平衡测度与自旋判据](../../20261211-ising-c4-02-entropy/balance/spin.md)、[逐切线完整换轴式 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)及[零动量接触 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)。本页是这些候选输入下的必要条件。以下不要求不变测度有限，不用逐切线的尺度律。

## 结论

若 Comparator C 失败，按上述工作取伸缩不变的正 Radon 测度 $m$，支于应力迹非零的切线，满足 $\int b\,dm=1$ 与 $\int\sqrt b\,dm<\infty$。在内部空间的直积分中记 $\mu$ 为交换的算子值概率测度，质心为零，二阶矩 $\kappa=\Lambda^2$。在 $\Lambda>0$ 的共同谱上，把位置除以 $\Lambda$，记所得标量概率为 $\rho$。以 $Z$ 的谱测度在这些概率上取权，准确地说定义 $\sigma$ 使
$$
       \langle Z,F(\Lambda,\rho) Z\rangle
          =\int d\sigma(\rho)\int_0^\infty
                   F(\lambda,\rho)\,\frac{d\lambda}{\lambda^2}.
                                                                    \tag{1}
$$
$F\ge0$ 可测。取两次条件独立的位置，定义
$$
   \Delta_-(E)=\pi\int d\sigma(\rho)\iint_{xy<0}
       \sqrt{|xy|}\,\mathbf1_{\{\log|x/y|\in E\}}\,d\rho(x)d\rho(y).
$$
则 $\Delta_-$ 为偶的非零有限正测度。它有实解析密度，且该密度在下列开带全纯，在每个较窄的闭带有界，
$$
            |\Im z|<\pi/4.                                         \tag{2}
$$
若采用一份有限伸缩不变测度且 $B>0$，可把带宽增至 $|\Im z|<\pi/2$。另见 06 端[局部 Fourier 反演 (1)](../../20261211-c4-06-exterior-response/invariant/ratio.md)，已在无穷测度情形也达到后一带宽并给出横向衰减。特别地，正负两位置不能集中在一份固定比值表上，且距离比的未加权分布在每个正开区间均有正质量。这里只对相反符号作结论。同号时两个位置可能相同。

## 权的由来

记 $U_a$ 为物理伸缩，记质量为 $M$，整数静止自旋为 $S$，横反射为 $\mathfrak r$。采用 [02 的伸缩约定](../../20261211-ising-c4-02-entropy/balance/angular.md)，$U_a\Lambda U_a^*=\Lambda/a$，$U_a$ 固定无量纲的概率读数。$Z$ 是 $J_t1$ 在正长度上的局部向量，满足 $U_a Z=\sqrt a\,Z$，逐长度紧带理解。由 [02 的混合积分 (2)](../../20261211-ising-c4-02-entropy/balance/mixed.md)，在长度离零的每个紧段其二次范数有限。故联合谱测度在每个固定的概率事件上都按 $d\lambda/\lambda^2$ 齐次。先对矩形再对非负可测函数得到 (1)，其中 $\sigma$ 有限，且在 $\rho\mapsto\rho(-\,\cdot\,)$ 下不变。其几乎每个 $\rho$ 的均值为零、方差为一。

用 $N_p=\nu(p)Z$，$\nu(p)=I-\int e^{ipx}\mu(dx)$，$p$ 实。对任意非零 $p,q$，
$$
 \begin{split}
     B&=\Re\langle Z,\nu(1)Z\rangle
          =\frac{\pi}{2}\int d\sigma(\rho)\int |x|\,d\rho(x)>0,\\
     \langle N_p,N_q\rangle
       &=\pi\int d\sigma(\rho)\iint_{pqxy>0}
                  \min(|px|,|qy|)\,d\rho(x)d\rho(y).
 \end{split}                                                        \tag{3}
$$
第一式的正性取自 [02 的自旋稿](../../20261211-ising-c4-02-entropy/balance/spin.md)。第二式先在长度上取实部，虚部由同时反射消失。积分用 $\int_0^\infty (1-\cos u)\,du/u^2=\pi/2$，得到 $\pi(|px|+|qy|-|px-qy|)/2$。交换次序也可先在两个一次差上作 Cauchy，费用至多常数乘 $\sqrt{|pqxy|}$。均值和方差条件使每份 $\rho$ 在正负两侧均有质量。故 $\Delta_-$ 有限、非零。对换两个位置给偶性。

## 带内估计

写 $V_t=U_{e^{-t}}=e^{itL}$，则 $V_t N_{\pm1}=e^{-t/2} N_{\pm e^t}$。取 [02 逐纤维稿 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md) 的
$$
 \begin{gathered}
   X_p=\frac{p^2}{2}\kappa Z_p+
               \frac{p^2}{M^2+p^2}(v_p-2p v'_p),\qquad Z_p=Z-v_p,\\
   N_p=\mathscr R(p)X_p,\qquad
   \mathscr R(p)=\left(\frac{p-iM}{p+iM}\right)^S\mathfrak r .
 \end{gathered}                                                       \tag{4}
$$
这里先在单枚切线上把两项相加，直积分中不拆开。$X_{-p}=\mathfrak r X_p$。对单枚切线 $X$，记
$$
                     f_X(z)=e^{-z/2} X_{e^z,X}.
$$
则 $f_X$ 在 $|\Im z|<\pi/2$ 上全纯，在每个紧集有与切线无关的范数上盖。

为核实这一点，$v_p=J_t[p^2/(M^2+p^2)]-J_w[Mp/(M^2+p^2)]$ 与有理补项在 $\Re p>0$ 的紧段内均由 $C/(1+M)$ 控制其质量振幅。剪切质量测度满足 $D_X([0,A])\le C A$，故有一致的二次范数上盖。对 $\kappa Z_p$，在 $\Lambda>R$ 上沿用零动量接触稿 (3) 中正支的两个长度核，分别为 $\mathbf1_{s>R}(s^{-1}+p)e^{-ps}$ 和 $\mathbf1_{s>R}p e^{-ps}$。在该稿的显式变换中把 $a$ 换成 $p$ 是全纯延拓，因 $\Re p$ 有正下界、$|M^2+p^2|\ge c(1+M^2)$。两核在 $R\ge1$ 的变换均受 $C e^{-cR}/(1+M)$ 控制。在 $R\le1$ 直接用 $\|\mathbf1_{\Lambda>R}Z\|\le CR^{-1/2}$ 与 $v_p$ 的上盖。按长度二幂段乘 $\lambda^2$ 后一致可和，得到断言。

对实紧段 $I$，[02 自旋稿 (3)](../../20261211-ising-c4-02-entropy/balance/spin.md) 给 $\sup_{t\in I}\|f_X(t)\|\le G_I(X)$，$G_I\in L^1(m)\cap L^\infty(m)$。给定 $0<\theta<\pi/4$，取 $2\theta<h<\pi/2$。在 $|\Re z|<R,\ 0<\Im z<h$ 的矩形上，固定紧水平范围内、$0\le\Im z\le\theta$ 处底边的调和测度在 $R$ 充分大时一致超过 $1/2$。这是因为去掉两竖边后的值为 $1-\Im z/h$，竖边的影响在中部趋零，可用 $\cosh(\Re z/h)\cos((\Im z-h/2)/h)/\cosh(R/h)$ 的常数倍上盖。对各单位向量的标量配对用两常数定理，得中部
$$
          \|f_X(z)\|^2\le C\,G_{[-R,R]}(X).
$$
下半带同理。这给 $L^2(m)$ 直积分中的局部全纯性。有限测度下第一份紧集上盖即可，无须矩形插值。

## 自旋符号与反射

$P_+$、$P_-$ 分别投到 $S\ge0$、$S<0$。二者与 $L$ 强对易。在 $0<\Im z<\pi/4$，以 $p=e^z$ 代入 (4)，$|(p-iM)/(p+iM)|\le1$。故 $P_+ V_t N_1$ 向上延拓，$P_- V_t N_1$ 同理向下延拓。这里只用相应符号的有界乘子，不能把整个换轴算子作有界延拓。可先截有限自旋和质量紧带，再利用范数上盖和强连续得到边界值。对 $N_{-1}$ 取 $p=-e^z$，两个方向相反。因而对 $0<\theta<\pi/4$ 有
$$
 \begin{array}{ll}
     e^{-\theta L}P_+N_1,\ e^{\theta L}P_-N_1
        &\text{均为 Hilbert 向量},\\
     e^{\theta L}P_+N_{-1},\ e^{-\theta L}P_-N_{-1}
        &\text{均为 Hilbert 向量}.
 \end{array}                                                        \tag{5}
$$
例如先投到 $|L|\le n$，由实轴边值的唯一性，延拓恰等于受限的 $e^{izL}$ 作用在原向量上。取 $z=\pm i\theta$ 再去掉谱截断即可。有限测度下 $\theta$ 可到任意小于 $\pi/2$ 的正数。

由 (5) 和 Cauchy 不等式，复测度 $\langle N_1,E_L(d\xi)N_{-1}\rangle$ 的全变差对 $e^{\theta|\xi|}$ 可积。逐半轴逐自旋符号使用，其中一个向量即可提供所需权。因此
$$
      H(t)=\langle N_1,V_t N_{-1}\rangle
           =\int e^{-|t-u|/2}\,\Delta_-(du)
$$
在 (2) 的带内全纯。末式来自 (3)。分布意义下 $(1/4-\partial_t^2)H=\Delta_-$，遂得所述密度、带宽和闭子带上盖。实轴上的非负解析密度若在一个开区间为零，必恒零，与 (3) 矛盾。

**尚缺**　此条件允许连续分布的比例，也未排除一般依赖谱点的随机原子。关于一次取样和固定零集，另见 [06 的相位共振](../../20261211-c4-06-exterior-response/scalar/atom.md)。本页未给出 $B=0$。
