# 管外磁特征线的相对误差

采用[越过单侧管 (2)–(5)](crossing.md)、[临界枝的相对范数 (2)](branch.md)、10 [两份角宽 (3)–(5)][sector]与 05 [梯度四次远尾 (2)][tail]及其候选前提。以下在任一实际切线 $Y$ 上，记 $g=g_Y$，$Z_h=e^{(1-h)P}v$，$a=\lambda_Y/2$，$b=b(Y)$。先加强管外方程中非齐次项，再沿复特征线比较两枚同一磁质量尺度的读数。全篇不要求磁幅度非零。

## 全水平动量的角宽

沿[越管稿 (2)–(3)](crossing.md)的全纯约定，能量为 $A$，位置为 $Q$。若 $r>0$ 小、$D\ge1$、$Dr\le1/8$，
$$
   \Re t\ge c r,\qquad 1-\Re\theta+\Re t\ge c r,\qquad
                       |1-\theta|+|t|\le D r ,
$$
则对共同常数 $c_0>0$ 和有限 $N$，
$$
       \boxed{\quad
        |\mathcal R(\theta,t)|
             \le C D^N r^{3/4}g(r)\|Z_{c_0 r}\|.
        \quad}                                                       \tag{1}
$$
$c>0$ 为固定常数，$c_0$ 可缩小。这里没有将 $\|Z_{c_0 r}\|$ 换成粗上盖。

按越管稿选实 $w\ge0$，$w=O(Dr)$，$\Re(t)-w\ge c' r$，$\Re(\theta)-w\le1-c' r$。两槽为 $\psi=e^{wP}e^{-\bar tA}\xi(0)$、$\chi=e^{(\theta-w)P}v$。写
$$
     F_\psi=\widehat{D_{\rm face}\psi},\qquad
     G_\psi=\nabla_{\mathbf p} F_\psi,\qquad
     p=|\mathbf p|,\qquad \varphi=\arg\mathbf p .
$$
$D_{\rm face}$ 表真面梯度。用水平旋转的协变标架。在磁波端有
$$
 \begin{aligned}
   \int e^{-c_1p\varphi^2}\|F_\psi\|^2 d^2\mathbf p
                       &\le C D^N r^{-1/2} g(r)^2,\\
   \int e^{-c_1p\varphi^2}\|G_\psi\|^2 d^2\mathbf p
                       &\le C D^N r^{3/2} g(r)^2.                  \tag{2}
 \end{aligned}
$$
$c_1>0$ 固定。证明时如越管稿的两槽延拓，换到 $r$ 为一的单位，磁点提出 $g(r)$，新水平变量为 $\mathbf p'=r\mathbf p$，磁波及其水平旋转导数都是 Schwartz 测试，所需半范数至多 $C D^N$。平方范数中 $F,G$ 各自换元另得 $r^{-1},r$。对这两份固定单位的场及其协变角导数，去掉共同常数后，均有
$$
       \int (1+|\mathbf p'|^{-1/2})\|\mathcal F(\mathbf p')\|^2
                                              d^2\mathbf p'\le C .
$$
确实其逆 Fourier 场在 $|y|>R$ 的二次范数至多 $C/R$，由 05 远尾给梯度的 $C/R^2$ 再乘至多一次位置，按环带求和。全范数由能量和同一远尾控制。对 $0<l<1/2$，切去 $|y|>1/l$，其余一次范数在每个二幂环至多常数，故 $|\mathbf p'|\le l$ 的二次范数至多 $C l(1+|\log l|)$。按小频带求和即得负半阶平方权。角导数先在磁波上取，旋回标架使用 10 稿 (4) 的协变角导数论证。圆周一阶 Sobolev 给逐半径角上确界，角权积分至多 $C(r/|\mathbf p'|)^{1/2}$，得 (2)。这一步兼顾低动量，不用在小盘假定点态有界。

令 $\chi_0=e^{\Re(\theta-w)P}v$。按 10 稿 (5) 的逐半径三列 Gram 比较，取充分小的 $c_1>0$ 得
$$
      \int e^{c_1p\varphi^2}
        (\|G_{\chi_0}\|^2+r\|F_{\chi_0}\|^2)d^2\mathbf p
                          \le C\|Z_{c_0 r}\|^2 .
$$
$p\ge1$ 的权指数取 $c_1p$，因为本来就在每一半径比较 Gaussian 权，$p<1$ 时权有界。无权上盖由虚移本征式实部和范数单调性。虚部只添 $i(\Im\theta)e_1 F_{\chi_0}$ 的梯度项，故换为 $\chi$ 仍可，常数乘固定的 $D$ 幂。越管稿 (3) 的 $Q$ 项现由两份 $G$ 付 $r^{3/4}$，$wJ$ 项用 $|w| F_\psi$ 与 $G_\chi$ 付同一次幂，$w^2 A$ 项用两份 $F$ 付 $r^{5/4}$。这证明 (1)。

## 两根光动量的初值

取固定 $1/2<a\le a_0<3/4$，只要求上端间距一致。取 $\omega_0>0$ 充分小，令
$$
         \sigma\downarrow0,\qquad s=\sigma^{2-\omega_0},\qquad
         U=\sigma^{1-\omega_0},\qquad
         L_s=s^a g(\sqrt s)\|Z_s\| .
$$
$N_+=(A+P)/2,\ B_-=A-P$。存在 $\eta>0$，使对[光向测试](light.md)中每组固定窗，
$$
 \boxed{\quad
  W(\sigma,U;f,D_0)
       =b\,c_f D_0(0)+O_{f,D_0,g_0}\big(\sigma^\eta(L_s+|b|)\big),
       \quad
  c_f=\frac{\int_0^\infty e^{-x}f(x)x^{a-1}\,dx}{2^a\Gamma(a)} .
       \quad}                                                       \tag{3}
$$
这把[长段输运](hyperbola.md)初端的绝对误差换为相对误差。

先删去横窗 $g_0(\sqrt s\,k)$。在 $x=\sigma N_+$ 的固定紧支撑上有 $P\le C/\sigma$。若 $|k|\ge c/\sqrt s$，则 $p-P\ge c'/U$，因为该差关于 $P$ 递减。在 $e^{(1-\sigma)P}$ 中提出径向 $e^{(1-\sigma/2)p}$ 后有 $e^{-c''/U}$ 及 $e^{-\sigma p/2}$。用[径向指数矩 (2)](tube.md)和磁点的负水平图，误差任意幂小。这里 $L_s\ge c s^{a-\alpha/2}$，足以相对化。

用 $f(x)=\int \widehat f(y)e^{-iyx}dy$ 及[质量窗 (1)](light.md)的 $D_0(z)=\int\chi(h)e^{-hz}dh$。不必把 $N_+$ 换成 $P$ 再作 Taylor。被积配对为
$$
       \sigma^a H(\theta_*,t_*),\qquad
       t_*=\sigma(H_0+iy/2),\qquad
       \theta_*=1-\sigma+\sigma(H_0-iy/2),\qquad
       H_0=h U/\sigma .
$$
因为磁槽约定反线性，先将实乘子写到第二槽再展开。可只留 $|y|\le\sigma^{-\omega_0}$，$\sigma^{\omega_0}\le h\le\sigma^{-\omega_0}$。外部尾用 $\chi$ 两端及 $\widehat f$ 快降，$e^{-hU B_-}$ 收缩，$e^{-iy\sigma N_+}$ 酉且与水平图对易。故余量任意幂小。

## 变常数式中的统一相对费用

沿[越管稿 (5)](crossing.md)用 $q=q(\theta)$，$\rho=t+q$，$\nu=t^2-q^2$，$\mathcal Y=\rho^a H(\theta(q),t)$。令 $D=2+H_0+|y|$，初点满足
$$
 \rho_*=\sigma(1+iy)+O(\sigma^2 D^2),\quad
 t_*-q_*=\sigma(2H_0-1)+O(\sigma^2 D^2),\quad
                        |\nu|\le C\sigma^2 D^2.
$$
因 $H_0\ge1$，两个实部均至少 $\sigma/2$。故可用越管稿的同一路径，先沿 $\rho=u\rho_*$ 走到 $u=C_1D^2$，再竖直到正实数 $\rho_1=C_1D^2\Re\rho_*$，最后沿正实轴到固定小 $T$。前两段符合 (1) 的 $r=\sigma$、常数倍 $D^3$ 的范围。最后一段 $|\nu|/\rho^2$ 足够小。

简写 $B_\sigma=g(\sigma)\|Z_s\|$，$m_0=a+3/4<2$。以下 $D^N$ 允许扩大有限次数，先定这些幂再选 $\omega_0$。越管稿 (5) 写成 $d\mathcal Y/d\log\rho=b_\nu\mathcal Y+e_\nu$。前两段由 (1) 得
$$
     |b_\nu|\le C D^N\sigma,\qquad
     |e_\nu|\le C D^N\sigma^{m_0} B_\sigma .
$$
用到 $c_0\sigma>s$。在最后一段，(1) 取 $r=\rho$，因 $c_0\rho\ge s$，在 $|\nu|/\rho^2$ 的固定小圆盘有
$$
 \begin{aligned}
      |b_\nu|&\le C\rho,& |e_\nu|&\le C \rho^{m_0} B_\sigma,\\
      |b_\nu-b_0|&\le C|\nu|/\rho,&
      |e_\nu-e_0|&\le C|\nu|\rho^{m_0-2} B_\sigma .
 \end{aligned}
$$
第二行用参数 Cauchy，$g(\rho)\le C g(\sigma)$。

参考枝从 $\rho=0$ 取 $\mathcal Y_0(0)=2^{-a} b$。在 $0<\rho\le \rho_1$ 用
$$
    \rho^a\|Z_{c_0\rho}\|
                   \le C\max(s,\rho)^a\|Z_s\|,
       \qquad
    g(\rho)\le C g(\sigma)\max(1,(\sigma/\rho)^\beta).
$$
前者来自[临界枝 (2)](branch.md)和范数单调性。因此 (1) 沿该枝的非齐次项对 $d\rho/\rho$ 积分至 $\rho_1$ 至多 $C D^N\sigma^{m_0}B_\sigma$，零端关键用 $3/4-\beta>0$。在 $[\rho_1,T]$ 还得
$$
             |\mathcal Y_0(\rho)|
                   \le C\big(|b|+D^N \rho^{m_0}B_\sigma\big).
$$
两枝在 $T$ 处的差为 $O_T(|\nu|)$，由固定管内解析。比较线性方程，$|e_\nu-e_0|$ 的积分至多 $C |\nu|\rho_1^{m_0-2}B_\sigma$，$|b_\nu-b_0||\mathcal Y_0|$ 的积分至多 $C D^N|\nu|(|b|/\rho_1+B_\sigma)$，用 $m_0>1$。各齐次因子有共同上盖。再走回前两段，吸收对数长度，得到
$$
 \mathcal Y(\rho_*)=2^{-a}b+
              O\big(D^N(\sigma |b|+\sigma^{m_0} B_\sigma)\big).
$$
此处 $|\nu|=O(\sigma^2D^2)$ 被后一项吸收。最后
$$
      \frac{\sigma^{m_0} B_\sigma}{L_s}
          \le C \sigma^{3/4-a+\omega_0(a-\beta/2)} .
$$
$D\le C\sigma^{-2\omega_0}$，故可取充分小的固定 $\omega_0$ 留出正幂。乘 $(\sigma/\rho_*)^a$ 只需把其主项换为 $(1+iy)^{-a}$，误差至多 $C\sigma D^2$。按两窗积分，$(1+iy)^{-a}$ 的 Gamma 积分正好给 (3)。

[sector]: ../../20261211-ising-c4-10-replica-coupling/orbit/sector.md
[tail]: ../../20261211-ising-c4-05/energy/tube.md
