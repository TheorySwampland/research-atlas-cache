# 高质量部分在短长度区间的改进

Lacia，ising-max-02。采用[径向旋转 (1)–(4)](rotation.md)（Git blob 37d9166d811d）及其题定实际切线、零代价假设和候选前提。另用[余弦传播](../loss/threshold.md#热核给内部测试)（e1f1b28661fd）的证明。$U=J_X[(1+m^2)^{-1}]$，$p(r)dr$ 为其真实长度分布；$M$ 质量，$D=\sqrt{1+M^2}$，$J=MS$。固定实光滑紧窗 $f,g$，$F=\mu(f),G=\mu(g)$。取
$$
                 \theta=17/50,\qquad 1/3<\theta<1/2 .
$$
所有常数可在固定正长度内紧段上一致取得。若区间 $I$ 在该段内，记 $I^{+s}$ 为向两端扩大 $s$ 的区间。

## 局部范数

取实偶 Schwartz 函数 $\chi$，$\chi(0)=1$，Fourier 支在 $[-1,1]$ 内。对 $N$ 充分大，令
$$
  v_N=(1-\chi(M/N))F U,\qquad
  \rho_N(I)=N^{-1}\left(\int_{I^{+1/N}}p\right)^{1/2}.
$$
则
$$
  \boxed{\quad
    \|\mathbf1_I(\Lambda)v_N\|\le C\rho_N(I),\qquad
    \|v_N\|\le C N^{-2+\theta},\quad
    \|Dv_N\|\le C N^{-1+\theta}.
      \quad}                                                       \tag{1}
$$
同式用于 $G$。后两项由[任意横窗 (1)](../pencil/profile.md)和 $\chi(t)=1+O(t^2)$。第一项不需此图估计。

先证 $\|[\cos(t M),F]\|\le C_f |t|$。由[内部型 (1)](../review/internal.md)，$\Gamma(F)\le c_f^2$，可取 $c_f>0$。对实 $s$，
$$
          \|e^{sF} e^{-\tau M^2} e^{-sF}\|\le e^{\tau s^2 c_f^2}.
$$
确实 $e^{\pm sF}$ 保质量图，热流的加权平方范数求导用
$\Re\langle M e^{sF}u,M e^{-sF}u\rangle
=\|Mu\|^2-s^2\langle u,\Gamma(F)u\rangle$，由二次型链式得到。优化 $s$ 给 $F$ 的相隔距离 $a$ 两段间热核上盖 $e^{-a^2/(4\tau c_f^2)}$。按余弦传播稿的矩证明，余弦在 $F$ 上的传递距离至多 $c_f|t|$。以此为宽度等分 $F$ 轴，将 $F$ 换成每格中心值，代换误差至多一格。余弦的格矩阵只余至多五条对角，每一条的算子范数至多一。与阶梯乘子的对易子在每条上是该条乘一个至多两格的常数，得所需上盖。

同一余弦也在真实长度上传递至多 $|t|$。对 $|t|\le1/N$，在 $I$ 上有
$$
          \mathbf1_I\cos(tM)U=\cosh(t)\mathbf1_I U .
$$
以支在稍大固定正内带的质量一阶图向量 $w$ 测试。配对 $u(t)=\langle w,\cos(tM)U\rangle$ 满足 $u''-u=-\langle \cos(tM)w,(1+M^2)U\rangle=0$，因源只在长度零，且 $u'(0)=0$。二阶导用两槽一阶图，测试稠密性用光滑实长度截断。这给出
$$
   \|\mathbf1_I(1-\cos(tM))F U\|
       \le C\big(|t|+t^2\big)\|\mathbf1_{I^{+1/N}}U\| .
$$
对易子项中可先截输入，因 $F$ 与真长度对易。按 $\chi$ 的余弦表示积分得 (1)。

## 配对分解

令 $h$ 为实光滑窗，支在 $I$，$\|h\|_\infty\le A,\ \|h'\|_\infty\le A/d$，$0<d\le1$。有
$$
 \begin{aligned}
  \langle J F U,h G U\rangle
          &=\int h\, c_N\,p+\mathcal E_N(h),\\
    \|c_N\|_{L^2(p)} &\le C N^\theta,\qquad
    \|c_N'\|_{L^2(p)}+\sup_I|c_N|\le C N^{1+\theta},                \tag{2}\\
   |\mathcal E_N(h)|
      &\le C A \left[
           \rho^{1-\theta}(N^{-1+\theta}+\rho/d)^\theta
                   +d^{-1}\rho\left(\int_I p\right)^{1/2}\right],
         \qquad
        \rho=\min\{\rho_N(I),N^{-2+\theta}\}.                       \tag{3}
 \end{aligned}
$$
系数 $c_N$ 与 $h,I$ 无关。式 (3) 末项也可直接用 $C\rho\,\|h'\|_{L^2(p)}$。以下只用绝对值界，取系数的复共轭以符号配对为准。

低段取 $c_N$ 为 $G\chi(M/N)J F U$ 的单磁投影在 $L^2(p\,dr)$ 中的系数的复共轭。按任意横窗稿，$\|D^{-\theta}J F U\|\le C$。投影约化 $M$，$G$ 保一阶图，因此普通范数和图范数分别至多 $C N^\theta,C N^{1+\theta}$。由[完整型 (2)](channel.md)及[倒数积分 (4)](circle.md#零能密度的一致性)，得 (2) 的导数与上确界。此处不能仅用普通闭包约化。

高段把 $J$ 移至另一槽，按[径向旋转 (1)](rotation.md#长度乘子)有
$$
     \mathcal E_N(h)=\langle v_N,h J(GU)-h' B_G U\rangle .
$$
两槽均有一阶图和自旋负一阶图，移项可先作共同谱截断。末项由 $B_G$ 在 $I$ 上有界给 (3) 末项的两种版本。首项付 $C\|D^\theta(h v_N)\|$。由 (1)，$\|h v_N\|\le C A\rho$，且
$$
    \|D(h v_N)\|\le C A(N^{-1+\theta}+\rho/d).
$$
后一式可由长度乘子的梯度等式直接取得。以 $h$ 与 $(4A^2-h^2)^{1/2}$ 两项的能量相加，导数项只见 $I$，未乘导数的项由 $4A^2\|Dv_N\|^2$ 支付。插值得 (3)。交换 $F,G$ 并取复共轭，两式相减即给[径向旋转 (3)](rotation.md#条件分布)右侧的相同估计。
