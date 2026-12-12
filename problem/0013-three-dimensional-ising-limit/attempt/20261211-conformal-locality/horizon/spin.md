# 反向零旋转消去换轴相位后的紧质量角尾

固定 02 [全轨道自旋判据](../../20261211-ising-c4-02-entropy/balance/spin.md)与[质量联合 (1)–(6)](../../20261211-ising-c4-02-entropy/review/joint.md)的同一伸缩不变测度 $m$，允许总质量无穷，取 $0<B<\infty$。采用各自候选前提及本目录[相位校正 (1)–(3)](carrier.md)、[一次对数 (1)–(2)](threshold.md)。本页在翻号偶扇区，$M$ 表内部质量，$S$ 是整数静止自旋。始终先应用每条切线上的结果，再按 $m$ 积分。未假设各切线有伸缩对称。

## 结论

记 $\mathcal K$ 为按 $m$ 直积分的内部 Hilbert 空间，包含任意重数。取 $q>0$，定义如 02
$$
 \begin{aligned}
        N_q^\circ&=\nu(q) Z,\qquad
        Y_q^\natural=\mathscr R(q)N_q^\circ,\qquad
        \mathscr R(q)=
            \left(\frac{q-iM}{q+iM}\right)^S\mathfrak r,\qquad
        L_q=-\frac{2MS}{q^2+M^2},\\
        P_R&=\mathbf1_{\{M\in I,\ cR\le |S|\le C R\}},
             \qquad 0<c<C<\infty .
 \end{aligned}
$$
$\mathfrak r$ 为内部横反射，$I$ 为正质量紧段。以下 $J\Subset(0,\infty)$ 是横动量段，$\chi\in C_c^\infty(J)$。取
$$
                 F_R(q)=\sqrt R\,\chi(q)P_R Y_q^\natural
$$
并在 $q$ 轴补零。则
$$
 \boxed{\begin{aligned}
  &\sup_{\tau\in\mathbb R}
       \left\|\int e^{i\tau\log(q^2+M^2)} F_R(q)\,dq\right\|
                                                 \longrightarrow0,\\
  &\int_{|\ell|\ge K\log R}\|\widehat F_R(\ell)\|^2d\ell
                                                 \longrightarrow0
                         \quad\text{对某个 }K<\infty .
 \end{aligned}}                                                      \tag{1}
$$
第一式的算子相位作用在被积波上，第二式是通常的 $q$ Fourier 变换。特别地，高自旋输出中每一枚**固定的**参数平均都为 $o(R^{-1/2})$。在每条切线上 $Y_q^\natural$ 可换成 $q^2\kappa Z_q/2$ 后再作投影并积分，因为两式只差自旋 $\pm2$ 的真实剪切项，见[两光线式 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md#结论)。在无穷测度下须先投影。

令 $\beta$ 为上述[质量联合 (1)](../../20261211-ising-c4-02-entropy/review/joint.md#纯角尾)中按位置取样得到的原子权分布。若 $\beta((0,1))>0$，则**存在**一枚正质量紧段 $I_*$ 及 $0<c<C<\infty$ 使
$$
   \boxed{\qquad
     \sqrt R\,\left\|
      \mathbf1_{\{M\in I_*,\ cR\le |S|\le C R\}}
                  \left.\partial_q Y_q^\natural\right|_{q=1}
                    \right\|\longrightarrow\infty .
          \qquad}                                                   \tag{2}
$$
所以只需对所有这些固定紧段与固定比例的自旋带取得 $O(R^{-1/2})$ 导数上盖，甚至只需上盖沿各自的一列 $R\to\infty$ 成立，就能排除此种正原子权。已有的[总导数范数](../../20261211-ising-c4-07-radial-comparison/wave/speed.md)本身不蕴含所需带估计。即便排除此种原子，也还要处理 $\beta(\{0\})=1$ 的情况。

## 从固定物理源取标记读数

写 $b=P\cdot n_0$，$a=P\cdot d$，$k$ 为横动量，沿用[相位校正稿](carrier.md)的零轴。外部测度取 $db\,dk/b$，$Y=i\partial_k$。表示改成 $Y$ 后位置概率为 $Y+x$，其中 $x$ 按内部概率 $\rho$ 取样。对膨胀空间的位置变量用 $X$，等距膨胀为 $\iota$。给内部膨胀向量 $H$ 写
$$
           (P_v^\circ H)(\rho)=\int e^{ivx}H(\rho,x)\,\rho(dx).
$$
这个压缩对全部 $v$ 都是收缩。$U_{1/\delta}$ 是内部单位换元，改变量纲为 $M\mapsto\delta M$ 于被搬运波，$W_\delta$ 还把 $k$ 变为 $\delta k$。外动量 $k$ 上的酉因子为 $\delta^{-1/2}$。在源、目标之间，按 $m$ 换元只重新标记切线。

给 $f\in C_c^\infty(\mathbb R^\times)$ 和 $\alpha\in C_c^\infty(0,\infty)$，考虑目标中的以下外动量波，横动量记为 $q$，
$$
      V_\delta(b,q)= b\alpha(b)\chi(q)
               U_{1/\delta} P^\circ_{q/\delta}(f(X)\iota Z).
$$
它可由一批固定物理源的归一窄角响应 $w_\delta$ 逼近，按 $m$ 的整体范数先取 $\limsup_{\delta\downarrow0}$ 后误差任意小。确实 $f(X)\iota Z$ 是二次向量，先将 $Z$ 限在正长度紧段及有限中心测度片得 $Z_*$，由[接触波 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/zero.md#质量波及边界项)为普通向量。膨胀二次误差直接控制上述近似误差。取源
$$
                  \psi(b,Y)=\alpha(b) f(-Y) Z_* .
$$
用 $g$ 的酉 Fourier 变换 $\chi$，作 $w_\delta=\delta^{-1/2}H_{0,g}W_\delta\psi$。逆换元后为 $\delta^{-1/2} b \int g((Y+x)/\delta)\rho(dx)\psi(b,Y)$。再作外动量 Fourier 变换与单位换元，变 $Y=-x+\delta z$，两份 $\delta^{-1/2}$ 正好抵掉 $dY$ 的因子。得
$$
     w_\delta(b,q)=\frac{b\alpha(b)}{\sqrt{2\pi}}\,U_{1/\delta}
       \int e^{iqx/\delta}
          \int e^{-iqz}g(z) f(x-\delta z)\,dz\,\rho(dx)\,Z_* .
$$
把 $f(x-\delta z)$ 换回 $f(x)$，由逐 $\rho$ 的 Cauchy 和 $q$ 上 Plancherel，范数误差至多
$C\|\alpha\|_{L^2(b\,db)}\|Z_*\|\,\|z g\|_2\,\delta\|f'\|_\infty$。

上述源没有预先截质量及横动量，使用[横窗上界 (3)](compact.md#一次读出全部横频)的证明即可。具体对 $H_g$ 用 $|H_g|^2\le b^2p(|g|^2)$，在源上对 $Y$ 先取逐重数平方上确界，有
$$
           \|w_\delta\|\le C \|g\|_2
                          \|b(1+k^2)^{1/2}\psi\| .
$$
故这些截断在固定源的图中可解除。对共同紧带源先逐切线应用[相位校正 (2) 末段](carrier.md#移动谱窗)，任取随 $\delta$ 选择的一列有界 $b$ 乘子与谱窗。再以刚给出的可积平方上盖使用支配收敛。对[一次对数 (1)](threshold.md)亦同，常数只取决于目标 $a$ 带和 $J$。因此两式均转给 $V_\delta$，后式只对未乘 $b$ 相位的波主张。

## 高自旋和换轴

由 02 [角窗平移 (4)](../../20261211-ising-c4-02-entropy/review/joint.md#在慢变输入上平移总动量)，
$$
    P^\circ_v(f(X)\iota Z)=-\mathscr R(v) f(L_v)Y_v^\natural+o(1)
                                  \qquad (v\to+\infty)
$$
在普通范数中成立。令 $\delta=1/R$，$v=q/\delta$，在 $q\in J$ 上一致。$U_{1/\delta}$ 将 $\mathscr R(v),L_v$ 共轭到 $\mathscr R(q),\delta L_q$，将 $Y_v^\natural$ 搬到 $\delta^{-1/2}Y_q^\natural$。于是
$$
          V_\delta(b,q)= -b\alpha(b)\chi(q)\sqrt R\,
                  \mathscr R(q) f(L_q/R)Y_q^\natural+o(1).           \tag{3}
$$
对指定的 $I,J,c,C$，$L_q/R$ 在 $P_R$ 支撑上的绝对值有一致上下正界，故可选固定 $f$ 在相应区间及其反射上恒一。$P_R$ 与 $\mathscr R(q)$ 交换，也是质量与静止自旋绝对值的谱投影，因而与全部 Poincaré 酉强交换。所以上一节的两份谱窗结论也适用于
$$
                   b\alpha(b)\mathscr R(q) F_R(q).
$$

用 07 [自旋的物理实现 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md#半阶估计)与[两标架的换元](../../20261211-ising-c4-07-radial-comparison/global/angle.md#内部表示)。在 $b$ 适配标架中，反向零旋转有 $N=i(q\partial_b+a\partial_q)+MS/b$，其中 $a=(q^2+M^2)/(2b)$。改为 $a$ 适配标架，测度为 $da\,dq/a$，乘上 $\mathscr R(q)$ 使
$$
              N\big(\mathscr R(q)u(a,q)\big)
                      =\mathscr R(q)i a\partial_q u(a,q).
$$
这是因为 $N$ 保持 $a$，在 $d$ 适配标架实施横向动量平移。代数上 $\partial_q\mathscr R(q)=2iMS\mathscr R(q)/(q^2+M^2)$，恰消去内部项。此式可先在质量、自旋紧带的光滑波上验证，再由换标架的群酉得谱投影。自旋取向随上述换标架系数固定，另见 06 [方向核对](../../20261211-c4-06-exterior-response/light/first.md#固定符号)。

限 $1\le a\le2$，预先选 $\alpha$ 使 $b\alpha(b)$ 在 $b=(q^2+M^2)/(2a)$ 的所需正紧带恒一。于是 $N$ 的谱就是 $q$ Fourier 对偶变量乘以有号的 $a$。由[一次对数 (1)](threshold.md)即得 (1) 第二式。乘上 $b^{i\tau}$ 后，在此标架得到
$$
                 (2a)^{-i\tau} e^{i\tau\log(q^2+M^2)}F_R(q).
$$
由[相位校正 (2)](carrier.md#移动谱窗)的末段，后一个因子关于 $q$ 的 Fourier 变换在 $[-1,1]$ 上的二次范数趋零，沿任意 $\tau=\tau_R$ 均成立。因 $F_R$ 有固定紧支和一致二次范数上盖，其 Fourier 变换及乘相位后的 Fourier 变换都有共同 Lipschitz 常数。故在零点范数也趋零，得到 (1) 第一式。

## 必要的导数增长

先说明 $\partial_q Y_q^\natural$ 在 $\mathcal K$ 中存在。由 02 [可积包络 (3)](../../20261211-ising-c4-02-entropy/balance/spin.md#具有可积包络的增量)，在任一正紧段上 $\|Y_{q,X}^\natural\|$ 有 $G(X)\in L^1(m)\cap L^\infty(m)$ 的上盖。各切线上的二阶参数导数有一致常数上盖，见该端[接触波 (3)](../../20261211-ising-c4-02-entropy/balance/zero.md#单纤维尾界的核验)的指数尾逐项微分，短长度端用 $Z_q=Z-v_q$，显式有理项按真实质量增长估计。具体在长端 $\Lambda\asymp L\ge1$，两次导数多出至多固定的 $L$ 幂，由 $e^{-qL/2}$ 支付。于稍大紧段取原上盖后，在每个点用长度 $\min(c_0,\sqrt{G(X)})$ 的一阶差商加二阶余项，得一阶导数至多 $C\sqrt{G(X)}$，零包络处直接为零。因此可按 $m$ 积分平方后强微分。

若 $\beta((0,1))>0$，由[质量联合 (2)](../../20261211-ising-c4-02-entropy/review/joint.md#纯角尾)，可选正质量紧段 $I_0$ 及 $0<c<C$ 使
$$
          \liminf_{R\to\infty} R\,
              \|\mathbf1_{\{M\in I_0,\ cR\le |S|\le CR\}}
                                  Y_1^\natural\|^2>0 .
$$
确实先将 $w=(1+M^2)^{-1}$ 限在 $\beta$ 正质量的内部紧段，在 $|L_1|/R$ 的一枚固定正紧带应用联合极限，再按 $M\in I_0$ 比较 $|L_1|$ 与 $|S|$。取 $J=(1/2,2)$，$I$ 为包含所有 $q I_0$ 的正紧段，$I_*$ 包含所有 $q^{-1}I$，$q\in J$。由 $Y_q^\natural=\sqrt q\,U_{1/q}Y_1^\natural$，取非零 $\chi$ 得
$$
                     \liminf_R\|F_R\|_{L^2(dq)}^2>0 .
$$
另一方面 (1) 首式在 $\tau=0$ 可用 $\chi(q)e^{-i\ell q}$ 代 $\chi(q)$。所以 $\widehat F_R$ 在每个固定紧段趋零于二次范数，由逐点收敛和一致上盖即可。故 $\|\partial_q F_R\|_{L^2(dq)}\to\infty$。导数落在 $\chi$ 的项由 (3) 的同一上盖有界。对另一项使用
$$
           (\partial_q Y^\natural)_q
                        =q^{-1/2} U_{1/q}(\partial_q Y^\natural)_1 ,
$$
这是对 $Y_{qt}^\natural=\sqrt q\,U_{1/q}Y_t^\natural$ 在 $t=1$ 取导数。积分后得 (2)。此论证的紧质量段在求导前后有所放宽，未断言对每个未经放宽的锐带逐一成立。
