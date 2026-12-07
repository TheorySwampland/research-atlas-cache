# 完整切面交叉配对的严格谱上界

在原临界无限自由态取法向 $n=e_3$、平移方向 $q=e_1$，令 $\gamma=\sinh(2\beta_c)/4$。
原余项为 $\mathcal D_R^{\rm flat}=\mathcal C_R-rN_R$，其中 $0<r<1$，
$N_R=\gamma R\sum_{x\in\Gamma}\langle P_x F_f F_g\rangle$，
$P_x=\sigma_x^-\sigma_{x+q}^+-\sigma_{x+q}^-\sigma_x^+$。
将两种交叉配对之和记作 $N_R^{\rm pair}$，将四点累积量之差记作 $N_R^{\rm conn}=N_R-N_R^{\rm pair}$。
两者是在原四、六次得分已经按精确恒等式收回切面后定义的。[切面系数](flat-flux-calibration.md) · [全平面配对](flat-flux-exhaustion.md)

对具有非负可分离法向窗形的镜像磁源，交叉配对在几乎每个切向动量上的裸谱权至多为接触谱权的 $r_1$ 倍，其中
$$
 r_1=\langle e^{-2\beta_c\sigma_0\sigma_n}\rangle,\qquad 0<r_1<1.      \tag{1}
$$
取原带电尺度上的下窗，上窗取其法向镜像再切向平移充分小而固定的正宏观距离 $\alpha$。两窗仍有原来的正法向间隙。有与尺度无关的 $c>0$ 使沿同一无穷子列
$$
 \mathcal C_R(\alpha)-rN_R^{\rm pair}(\alpha)\ge c\alpha,\qquad
 \mathcal D_R^{\rm flat}(\alpha)+rN_R^{\rm conn}(\alpha)\ge c\alpha.   \tag{2}
$$
这里没有使用 $\chi_R/R^2\to0$。若平面匹配成立，真实切面四点累积量差须给出严格正的阶一裸读数。对于原来 $1.5q$ 的大平移，下面只使用逐动量上界与已证的接触下界。

## 单磁自旋的转移谱矩

在有限周期横截面、法向无限的圆柱上，写层转移 $T=DKD/\lambda_{\max}$，$T\Omega=\Omega$。$D$ 是同层正对角权，$K$ 为法向单键矩阵的张量积。$Z_x$ 乘以站自旋，$X_x$ 翻转该自旋。单键矩阵正比于 $e^{\eta X}$，其中 $\tanh\eta=e^{-2\beta_c}$，故 $\sinh(2\eta)=1/\sinh(2\beta_c)$。有限截面的 $T$ 可逆。直接计算得
$$
 \begin{split}
 &\langle Z_x\Omega,T^{-1}Z_y\Omega\rangle-
                   \langle Z_y\Omega,TZ_x\Omega\rangle\\
 &=\langle\Omega,[TZ_xT^{-1},Z_y]T\Omega\rangle
 =\mathbf1_{x=y}\frac{2}{\sinh(2\beta_c)}
                   \langle\Omega,DX_xD^{-1}T\Omega\rangle .
 \end{split}
$$
最后一个矩阵元等于圆柱原态的 $r_{1,\mathrm{cyl}}$，因为 $DX_xD^{-1}T=DX_xKD/\lambda_{\max}$ 只把一根切面键的配分权乘以 $e^{-2\beta_c\sigma_x^-\sigma_x^+}$。有限体积的单键翻号高温展开给 $r_{1,\mathrm{cyl}}\le(1-t^4)/(1+t^4)<1$，$t=\tanh\beta_c$。沿恰含此键的方格翻四边，配对相反号的无源图，两图权比介于 $t^4,t^{-4}$。先以有限时间长度作配对，再取时间极限。正下界 $r_{1,\mathrm{cyl}}\ge e^{-2\beta_c}$ 直接来自自旋表达式。

令 $p=(p_1,p_2)\in[-\pi,\pi]^2$，$dp_*=dp/(2\pi)^2$。无限体积的一格磁自旋有联合转移谱
$$
 G(x+hn)=\int e^{ip\cdot x}\lambda^{|h|}\,d\nu_p(\lambda)\,dp_*,
 \qquad
 \int_{(0,1)}(\lambda^{-1}-\lambda)\,d\nu_p(\lambda)
                     \le \frac{2r_1}{\sinh(2\beta_c)}
                     \quad\hbox{几乎处处}.                            \tag{3}
$$
这里 $x$ 在切向格上。先取圆柱的离散均匀动量测度，用截面站数平方根归一单自旋 Fourier 态。由换序式，在每个动量都有 (3) 的等号，右端用 $r_{1,\mathrm{cyl}}$。所有圆柱的联合概率谱测度支撑在紧集 $\mathbb T^2\times[0,1]$。由临界态唯一性局部耗尽，Fourier–幂矩收敛至无限格 $G$，唯一确定弱极限 $\nu$。以截断乘子 $\min(M,\lambda^{-1}-\lambda)$ 对非负连续动量测试求弱极限，再令 $M\to\infty$，得到带权动量边缘测度不超过右端常数乘以 $dp_*$，这同时排除了 $\lambda=0$ 的原子。$\lambda=1$ 的总权为 $\lim_{h\to\infty}G(hn)=0$。在 $0<\lambda<1$ 乘子严格正，故动量边缘关于 $dp_*$ 绝对连续，可写为 (3) 的核。[原格二点衰减及圆柱耗尽](flat-flux-exhaustion.md)

## 两条配对磁腿与接触

取下窗的切向权 $u(x)$ 与法向权 $b_h\ge0$ 相乘，$h$ 从下切面层往下数，$u$ 包含 $A_R^{-1}$。上窗为其法向镜像再切向移 $m\in\mathbb Z$ 格。对固定 $R$，置
$$
 F(\lambda)=\sum_{h\ge0}b_h\lambda^h,\qquad
 A=\int F\,d\nu_p,\quad B=\int\lambda F\,d\nu_p,\quad
 H=\int\lambda F^2\,d\nu_p .
$$
下窗到近层与远一层的 Fourier 腿为 $\widehat u A,\widehat u B$。接触用 $H$，因为两深度间距为 $h+h'+1$。完整切面对两个偏移作差给
$$
 \begin{split}
 \mathcal C_R(m)&=R\int\sin p_1\sin(mp_1)|\widehat u|^2H\,dp_*,\\
 N_R^{\rm pair}(m)&=R\int\sin p_1\sin(mp_1)|\widehat u|^2
                               H_{\rm pair}\,dp_*,\qquad
 H_{\rm pair}=2\gamma(A^2-B^2).                                      \tag{4}
 \end{split}
$$
两条近层腿相乘给正号，两条远层腿相乘给负号。严格求和时先写为近远差腿与和腿的卷积，再作切向 Fourier 变换。对固定窗，每个根深的非负单格层差的平面和一致有界，因此法向差腿在切面绝对可和。和腿有界且其动量密度可积。这样无需假设近层腿单独平方可和。[单格层差的平面质量 (4)](flat-displacement-order.md)

有逐动量的严格系数界
$$
                         0\le H_{\rm pair}(p)\le r_1 H(p).             \tag{5}
$$
设两个谱值满足 $0<l\le s<1$，由于法向权非负，$a=F(l)\le b=F(s)$。则
$$
 (s/l-ls)b^2+(l/s-ls)a^2-2(1-ls)ab\ \ge\ 0 .
$$
当 $b=a$ 时左端为 $a^2(s/l+l/s-2)$。对 $b\ge a$ 其关于 $b$ 的导数非负，因为 $s/l\ge1$。对 $d\nu_p(l)d\nu_p(s)$ 的对称积分由此给
$$
        A^2-B^2\le
        \left[\int(\lambda^{-1}-\lambda)\,d\nu_p\right]
                  \int\lambda F^2\,d\nu_p .
$$
结合 (3) 与 $2\gamma=\sinh(2\beta_c)/2$ 即得 (5)。两种交叉配对都已计入，乘回原通量的系数为 $r$。

## 固定正窗的缺额

取[原带电位移检验](flat-flux-calibration.md)中的下窗，两个切向 bump 与一个法向 bump 均可取为独立因子。在原上窗位移 $m_0=3R/2$ 及该文选择的 $R=2^d+2$ 子列上有 $\mathcal C_R(m_0)\ge c_0$。置 $d\mu=|\widehat u|^2H\,dp_*$。由 $|\sin(m_0p_1)|\le m_0|\sin p_1|$ 得
$$
      T_R=R^2\int\sin^2p_1\,d\mu\ge(R/m_0)c_0 .
$$
还有 $R^4\int|p_1|^4d\mu\le C$。事实上用 $|p_1|\le(\pi/2)|e^{ip_1}-1|$，只须控制切向两次格差乘 $R^2$ 后所得磁源的反射范数平方。该格差有固定宏观紧支包络。按 $A_R^2=R^3\chi_R$ 归一的两窗二点质量一致有界。同理可控一次格差。

取最接近 $\alpha R$ 的整数 $m$，其中 $0<\alpha<1$。对 $m\ge1$，
$$
 |\sin p_1|\,|\sin(mp_1)-m\sin p_1|\le C m^3|p_1|^4 .
$$
故 (4) 的两个读数分别为 $(m/R)T_R+O((m/R)^3)$ 与 $(m/R)T_R^{\rm pair}+O((m/R)^3)$。后者用 $H_{\rm pair}$ 代 $H$，且 $0\le T_R^{\rm pair}\le r_1 T_R$。对严格固定的宏观位移 $\alpha q$，上窗切向权与整数格平移权相差一个 $O(R^{-1})$ 的固定光滑包络，差值的磁态范数为 $O(R^{-1})$。在 (4) 的双线性形式中将 $R\sin p_1$ 留在原下磁态，用 Cauchy–Schwarz、一次格差界与 (5)，可知接触与交叉配对的舍入误差各为 $O(R^{-1})$。全连通读数始终取严格固定的原测试。

综上，$\mathcal C_R(\alpha)-rN_R^{\rm pair}(\alpha)\ge\alpha(1-rr_1)(2c_0/3)-C\alpha^3-O(R^{-1})$。固定充分小的 $\alpha>0$ 即得 (2)。这里两窗的切向投影可以交叠，它们的法向支撑相隔固定宏观距离。余下的数值问题是
$$
 r N_R^{\rm conn}(\alpha)
          =\mathcal C_R(\alpha)-rN_R^{\rm pair}(\alpha)+o(1).
$$
式 (2) 确定了右端在带电尺度上的正下界。原平面 Ward 匹配仍须对左端的真实四点累积量差作带符号估计。
