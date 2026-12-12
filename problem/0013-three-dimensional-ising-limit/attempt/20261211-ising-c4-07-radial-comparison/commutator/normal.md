# 放大样本的原子方向不损失梯度

本端 ising-c4-07，Lacia。采用伸缩不变概率、[多次取样 (1)–(7)](../wave/multiple.md)、[比值稿 (1)–(2)](slope.md)和[两种迭代极限 (1)–(2)](iterated.md)的候选前提。只用先送调和频率、再送调制频率的次序。这里 $E=\mathbb R^\times$，$\eta_v=v^2\rho|_E$，$\mathbb E_v$ 为 $Z_v$ 的平方权。任取多次稿的一条**共同子列**，$\Pi$ 是非零正 Radon 测度 $\eta$ 的控制测度。下文两个正参数 $v,p$ 分别取这同一条子列，先送 $v\to\infty$。

## 极限空间

定义
$$
 \begin{aligned}
    \mathcal X &= L^2(d\Pi),\qquad
    \mathcal Y=L^2(d\Pi(\eta)\eta(dx)),\\
    P(\eta)&=\Phi(\eta(g_1),\ldots,\eta(g_k)),\qquad
    \partial P(\eta,x)=\sum_j\Phi_j(\eta(g_1),\ldots,\eta(g_k))g_j'(x).
 \end{aligned}
$$
取 $g_j\in C_c^\infty(E;\mathbb R)$，$\Phi$ 实光滑，在原点附近为零，各固定阶导数至多多项式增长。按这些具体表达的 $(P,\partial P)$ 在 $\mathcal X\oplus\mathcal Y$ 中取闭包，记为 $\mathcal G$。不要求同一 $P$ 的所有表示有同一导数。记
$$
        \mathcal N=\{V\in\mathcal Y:(0,V)\in\mathcal G\},
           \qquad Q=\operatorname{proj}_{\mathcal N}.
$$
则
$$
 \boxed{\quad V(\eta,x)=0\quad
     \text{于 }\eta(\{x\})>0\text{ 的部分，任意 }V\in\mathcal N .
          \quad}                                                    \tag{1}
$$
换言之，$Q$ 作用在任何仅支于各份样本原子上的梯度场都给零。未断言在非原子部分也成立。

## 有限质量带的代价

记 $D_v=(1+M^2/v^2)^{1/2}$。对始端定义的柱函数，
$$
     \|P(\eta_v)Z_v\|^2\to\|P\|_{\mathcal X}^2,\qquad
     \|D_v P(\eta_v)Z_v\|^2\to\|\partial P\|_{\mathcal Y}^2 .        \tag{2}
$$
确实按多次稿 (3)、(7) 用质量二重对易子，固定 $v$ 可在有界盒内作光滑逼近。各测试支在同一离零紧集 $K$，且读数足够小时 $\Phi,\Phi_j$ 全为零。因此可直接用该稿的加权弱收敛，任意固定幂的高端由 $\sup_v\mathbb E_v\eta_v(K)^n<\infty$ 支付。导数中乘 $v^{-2}$ 的项趋零，单次余量不出现。

对任意实 $f\in C_c^\infty(E)$，令 $U_f(\eta)=\eta(f)$。这类一次读数的普通范数也可取极限，因 $\beta_2=\int\eta^{\otimes 2}d\Pi$。它与始端柱函数的普通内积同样收敛。给定实 $0\le\psi\le1$，连续且支在 $[0,C]$，$p\ge1$。对 $(P,V)\in\mathcal G$ 有
$$
 \boxed{\quad
   \limsup_v\|\psi(M/(pv))D_v U_f(\eta_v)Z_v\|
          \le \|(1-Q)V\|_{\mathcal Y}
               +\sqrt{1+C^2p^2}\,\|U_f-P\|_{\mathcal X}.
       \quad}                                                       \tag{3}
$$
理由是 $(P,(1-Q)V)\in\mathcal G$。取逼近它的始端柱函数，先固定逼近度，以 (2) 的图范数估计逼近项，以质量窗上 $D_v$ 的普通算子范数估计差。先送 $v$，再解除逼近即可。两份实测试的平方和开方也可用同一不等式，右端取相应的直和范数。

## 正规部分按样本分解

$\mathcal N$ 在乘任意有界可测的 $\eta$ 函数下不变。先取 $H(\eta)=\varphi(\eta(k^2))$，$k\in C_c^\infty(E)$ 实，$\varphi$ 光滑紧支。则
$$
       \sup_\eta\int |\partial H(\eta,x)|^2\eta(dx)
             \le 4\|k'\|_\infty^2 \sup_{s\ge0}s|\varphi'(s)|^2 .
$$
若 $P_n\to0$、$\partial P_n\to V$，则 $HP_n$ 仍是允许的表达，且 $P_n\partial H\to0$，所以 $HV\in\mathcal N$。这些 $H$ 和常数生成样本的 Borel 代数，因为平方紧窗的读数可恢复全部光滑紧窗的读数。取代数与有界逐点极限即可。故 $Q$ 与这些乘法强交换，可以按 $d\Pi$ 分解为 $Q_\eta$，每份是 $L^2(\eta)$ 上的正交投影。这里只用可分直积分，也可用一组可数稠密的光滑位置测试作逐纤维构造。

## 只保留大于给定门槛的原子

任取实 $g\in C_c^\infty(E)$。令两份测试组成的列为
$$
       f_p(x)=\frac{g(x)}{p}(\cos(px),\sin(px)),\qquad
       t_p(x)=(-\sin(px),\cos(px)).
$$
对 $\delta>0$，取光滑截断 $0\le \chi_\delta\le1$，在 $[0,\delta]$ 为零，在 $[2\delta,\infty)$ 为一。取 $0\le k\le1$ 光滑，支在 $[-1,1]$，在零点附近为一。对小 $\epsilon>0$ 记
$$
 \begin{aligned}
   m_\epsilon(\eta,x)&=\int k((z-x)/\epsilon)\eta(dz),\\
   P_{p,\epsilon}(\eta)&=\int f_p(x)
                           \chi_\delta(m_\epsilon(\eta,x))\,\eta(dx).
 \end{aligned}
$$
对每个固定 $p,\epsilon,\delta$，有 $(P_{p,\epsilon},V_{p,\epsilon})\in\mathcal G$，其中
$$
 \begin{aligned}
 V_{p,\epsilon}(\eta,z)
      &=\partial_z\big(f_p(z)\chi_\delta(m_\epsilon(\eta,z))\big)\\
      &\quad+\int f_p(x)\chi_\delta'(m_\epsilon(\eta,x))
                   \epsilon^{-1}k'((z-x)/\epsilon)\eta(dx).
 \end{aligned}
$$
第一行只在函数的支撑附近使用。说明逼近。先把 $k((z-x)/\epsilon)$ 在略大的离零盒上连同一阶导数一致逼近为有限光滑紧张量，$x$ 槽只须在 $g$ 的支撑邻域一致。此时 $m_\epsilon$ 由有限个读数与光滑位置函数组成。再把外侧的 $x$ 积分写成柱函数的极限，例如将 $f_p(x)\chi_\delta(m_\epsilon(\eta,x))$ 在固定位置盒上作 Fourier 展开，乘稍大的紧截断，截断频率后每个系数都是光滑的有限读数函数。全部读数充分小时这些系数在原点邻域恒零。逐项微分后所得两行即上式。对固定张量逼近，任意给定阶 Fourier 衰减只付样本在大盒上质量的固定多项式，乘积各项至少含一次样本积分或相应梯度的 $\eta(dx)$ 积分。故可用多次稿的矩上盖取图极限。再解除张量逼近，对所需一阶导数有统一的同类多项式上盖。于是
$$
 V_{p,\epsilon}
    =g(z)t_p(z)\chi_\delta(m_\epsilon(\eta,z))
                       +O_{\epsilon,\delta,g}(1/p)
                                  \quad\text{在 }\mathcal Y\oplus\mathcal Y .
                                                                    \tag{4}
$$

## 使用迭代极限

记 $\eta^a$ 为原子部分，$m(\eta,x)=\eta(\{x\})$。对 (3) 用 $f_p$ 的两槽，固定 $p$ 时先取 $v\to\infty$。再令 $p$ 沿前述共同子列趋于无穷。由[迭代稿 (1)–(2)](iterated.md)，(3) 左端的直和范数平方趋于
$$
              L_C=\int\!\!\int |g(x)|^2
                       \psi(m(\eta,x)^{-1/2})^2\,\eta^a(dx)d\Pi .
                                                                    \tag{5}
$$
确实两实槽相加等于正负调制的平均。$D_v^2/p^2=p^{-2}+M^2/(p^2v^2)$，第一项靠普通范数上盖趋零，第二项在任意固定比值紧带用 (1)，即把普通范数权 $m$ 消去。关键是 $C$ 此时仍固定，未对无限质量比端取下界。

对 (3) 右端的值差，其平方乘 $p^2$ 有极限
$$
        \int\!\!\int |g(x)|^2 |1-\chi_\delta(m_\epsilon(\eta,x))|^2
                                    m(\eta,x)\,\eta^a(dx)d\Pi .
                                                                    \tag{6}
$$
这是将两槽的和写成 $\cos(p(x-y))$。严格异点部分的测度由 $\beta_2$ 的相应部分控制，经[比值稿](slope.md)在离零盒上有可积密度，故 Riemann–Lebesgue 消去。精确相等项给 (6)。先令 $\epsilon\downarrow0$，再令 $\delta\downarrow0$，(6) 趋零，因 $m_\epsilon\to m$ 且二次矩有限。对固定 $C$，这也消去 (3) 的第二项。

对 (4) 首项，可在送 $p$ 之后按同一次序将 $\chi_\delta(m_\epsilon)$ 换成 $\mathbf1_{m>0}$。误差由 $\mathcal Y$ 的支配收敛控制，与 $p$ 无关。记
$$
           V_p^a(\eta,x)=g(x)t_p(x)\mathbf1_{m>0},\qquad
                L=\int\!\!\int |g(x)|^2\eta^a(dx)d\Pi .
$$
由 (3)–(6) 得
$$
               \sqrt{L_C}\le\liminf_p\|(1-Q)V_p^a\|
                                     \le\sqrt L .
$$
将 $\psi$ 递增至一，$C\to\infty$，得 $\|QV_p^a\|\to0$。两次极限的次序必不可少。若没有在 (4) 中先去掉非原子梯度，最后的上界会是全部单次保留量。

## 从调制到每枚原子

先将 $V_p^a$ 进一步限在 $m\ge\delta$ 的原子，误差在 $\mathcal Y$ 一致随 $\delta\downarrow0$ 趋零。每个样本上固定盒内这样的大原子只有有限个。用 $e_x=\mathbf1_{\{x\}}/\sqrt{m(\eta,x)}$ 表相应单位向量，展开 $Q_\eta$ 的平方范数，两实槽相加的异点项带有 $\cos(p(x-y))$。对这份带系数的测度，变分受 $C_g\delta^{-1}\beta_2$ 控制，因为矩阵元模至多一且 $\sqrt{m_xm_y}\le\delta^{-1}m_xm_y$。故异点项再由可积密度消失。余项是
$$
            \int\sum_{x:\,m_x\ge\delta}
                 |g(x)|^2 m_x\,\|Q_\eta e_x\|^2\,d\Pi,\qquad m_x=\eta(\{x\}) .
$$
令 $\delta\downarrow0$，此非负量趋零。取可数份紧窗覆盖 $E$，即知 $\Pi$ 几乎每个 $\eta$ 上，$Q_\eta$ 消灭每个原子方向，证 (1)。

**范围。** (1) 限制的是成对闭包中值为零的方向。若一列测试的非原子梯度不受控制，不能仅凭其原子梯度收敛就直接用 (1)。后续对抽样位置的应用见[极限读数](sample.md)。
