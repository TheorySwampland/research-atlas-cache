# 边缘检验的完整极限和最小范数问题

Lacia，ising-max-02。接[双零行 (1)–(6)](volterra.md)（Git blob a12f9e77ee27）、[全族判据 (1)–(5)](family.md)（0f843977）、[逆权零行 (1)–(6)](scalar.md)（8259c28c）及其实际切线与候选前提。长度取零静止自旋真交的 $R_0$，下文只用这一层。$L_s^0,N_s^0$ 是长度低空间和其中首项为零的部分，$z_s$ 为同一读数的相容代表，$F(s)=\|z_s\|^2$。可取单条切线、全族表或同一逆权。令 $q(t)=z_{|t|}/F(|t|)$。

## 半轴测试

改用倒数实参 $t$。设
$$
     \mathcal D=
        \{v\in L^2(dt;\mathcal K_0):
                 v(t)\in L_{|t|}^0,\ e^{itM}v(t)\in H_+^2\},\qquad
      (\mathscr C v)(t)=\langle z_{|t|},v(t)\rangle .
$$
$H_+^2$ 取 Fourier 支在非负半轴，所有逐点条件均按几乎处处读。用 $\mathcal D_0$ 表将 $L^0$ 换为 $N^0$ 的闭空间。取
$$
       \mathcal H_F=
        \left\{a:\ \int |a(t)|^2\,\frac{dt}{F(|t|)}<\infty,\quad
                   \operatorname{supp}\widehat a\subset[0,\infty)\right\}.
$$
支撑按温和分布读，权在无穷端和零端都只有幂的费用。则
$$
  \boxed{\qquad
      \mathscr C:\mathcal D\longrightarrow\mathcal H_F
               \text{ 是满的收缩，}\qquad
      \ker\mathscr C=\mathcal D_0 .
     \qquad}                                                       \tag{1}
$$
这里 $\mathcal D$ 的范数为普通二次范数。给 $a\in\mathcal H_F$ 定义
$$
     \mathcal N(a)=\min_{\mathscr C v=a,\ v\in\mathcal D}\|v\|^2 .
$$
总有
$$
   \boxed{\quad
      \mathcal N(a)=\|a\|_{\mathcal H_F}^2+
         \min_{\substack{w(t)\in N_{|t|}^0\\
                    e^{itM}(a(t)q(t)+w(t))\in H_+^2}}
                               \|w\|_2^2 .
           \quad}                                                  \tag{2}
$$
特别余项至少是 $\|H_-(e^{itM}a q)\|^2$。右侧的 $H_-$ 表负频率投影。这个非负项不一定是最小代价本身。

对单条切线，取 $0<u<1$，
$$
      a_u(t)=\frac{\langle \mathbf1_{M\le u}\Phi_X,v(t)\rangle}
                         {\rho_X((0,u])} .
$$
$a_u$ 的 Fourier 支在 $[-u,\infty)$，先从 $e^{itM}v\in H_+^2$ 的质量阶梯逼近得出。按 06 [短长度 (1)][short]，$u\downarrow0$ 时对每个合格的 $t$ 收敛到 $\mathscr C v(t)$，且在 $|t|\le1/u$ 有 $|a_u(t)|\le C\sqrt{F(|t|)}\|v(t)\|$。在 $|t|>1/u$ 仍用同一上盖，由磁累计和 Cauchy。故有温和分布收敛。若用表或逆权，先逐纤维作此操作，分别除以每枚 $\rho_X((0,u])$，再按给定权积分。固定 $u$ 的质量测试有共同上盖，长度上盖用 Cauchy 及 $\int F_X=F$ 即可，故得到相同支撑。点态 Cauchy 给收缩性及所述核。

为证明满射，先取单条切线。固定实偶 $\chi$ 为 $(-1,1)$ 内光滑紧窗的 Fourier 变换，$\chi(0)=1$。则
$$
              v(t)=a(t)\chi(tM)\Phi_X
$$
给一个有界右逆。确有长度支撑和所需首项，由[磁窗稿](magnet.md#固定测试)，范数用
$\|\chi(tM)\Phi_X\|\le C h_X(1/|t|)\le C'/\sqrt{F(|t|)}$。$e^{itM}\chi(tM)$ 只给非负移频，先限紧质量带按窗积分并取温和分布测试，随后由所得二次上盖撤去质量截断。因此 $v\in\mathcal D$。对一般表或逆权，记所用概率为 $\tau$。$\int h_X(1/|t|)^2d\tau$ 未必与 $1/F(|t|)$ 可比，未经修正的同一选择可直接用于下述 $a$，
$$
          \int |a(t)|^2\int h_X(1/|t|)^2\,d\tau(X)\,dt<\infty .
                                                                    \tag{3}
$$
一般 $a$ 用解析分割。令 $s_i=2^i$，$\psi(t)=(1-it)^{-1}$，$\eta_i(t)=\psi(t/(2s_i))-\psi(t/s_i)$，$i\in\mathbb Z$。则 $\sum_i\eta_i=1$ 几乎处处，$|\eta_i(t)|\le C/D_i(t)$，其中 $D_i(t)=\max(|t|/s_i,s_i/|t|)$。这些上半面有界有理因子保持非负 Fourier 支，亦可由单侧指数卷积验证。以
$$
        v_X(t)=a(t)\sum_i \eta_i(t)
                         \frac{F_X(s_i)}{F(s_i)}\chi(tM)\Phi_X
$$
作提升。每份固定 $i$ 有所需的长度和频率支撑，首项积分为 $a\eta_i$。单条估计和共同滑动幂给
$$
  \int\left(\frac{F_X(s_i)}{F(s_i)}\right)^2
            \|\chi(tM)\Phi_X\|^2d\tau
   \le C\int\frac{F_X(s_i)^2}{F(s_i)^2 F_X(|t|)}d\tau
   \le C D_i(t)^{4\delta_+}/F(|t|).
$$
最后一步分两次换尺度，分别作用于 $F_X$ 和 $F$。故在每个 $t$ 用二次范数三角不等式，$\sum_i D_i^{-1+2\delta_+}$ 共同有界，支配收敛给整个提升在二次空间收敛且有界。由收缩性将首项传至极限，证 (1)。闭核保证最小值取到，式 (2) 由逐点正交立即得到。

## 原问题中的一个普通极限

在全族表中取[同一枚输入](family.md#一枚固定磁波) $f(\xi)=\sqrt{2\xi}\,g(\xi)\chi(M/\xi)\Phi$，$g(\xi)=(\xi-i)^{-6}$，负半轴的平方根取 $-i\sqrt{|\xi|}$。置
$$
            a(t)=t^{-1}\sqrt{2/t}\,g(1/t).
$$
$e^{itM}t^{-1}f(1/t)$ 在上半面 Hardy 空间，因 $a$ 在该半面全纯，实轴在零端为 $O(|t|^{9/2})$、无穷端为 $O(|t|^{-3/2})$，且有 (3)。对 $\pi_R$ 为物理 $\mathcal A_R\ominus\mathcal Z_R^0$ 的投影，
$$
       \boxed{\quad
         \lim_{R\to\infty}\|\pi_R\mathcal G_R f\|^2
               =\mathcal N(a),\qquad
         \mathcal N(a)=\|a\|_{\mathcal H_F}^2
                       \ \Longleftrightarrow\ \mathrm C.
              \quad}                                               \tag{4}
$$
首式按[Volterra 稿 (6)](volterra.md#边缘调制)分别取两份投影，相减。酉倒数换元 $f\mapsto t^{-1}f(1/t)$ 后，两份像空间正是 $\mathcal D,\mathcal D_0$，差投影是该首项的最小范数提升。第二式按全族判据 (5)，因为 $\|a\|_{\mathcal H_F}^2=D_g$。逆权同理，右端只对应零行稿 (2) 的该份逆权几乎处处结论。

本稿将原先的下极限加强为普通极限，并识别一切正余量的最小化问题。尚未知 (4) 的普遍取等。

[short]: ../../20261211-c4-06-exterior-response/disk/short.md
