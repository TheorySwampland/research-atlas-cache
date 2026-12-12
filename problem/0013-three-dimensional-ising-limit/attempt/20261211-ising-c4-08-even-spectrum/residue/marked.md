# 转角热波上的整份位置概率

本端 ising-c2-08，Lacia。取[复预解首项 (3)–(4)](arrival.md#转过任意内角)的任一实际磁切线和增广网。另采 02 [内部质量型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)在奇空间的版本及 03 [变形整锥 (1)–(5)](../../20261211-ising-c4-03-even-channel/outgoing.md)、[任意次采样的链式](../../20261211-ising-c4-03-even-channel/action.md#任意次条件采样)和各自候选上游。与 03 [速度稿](../../20261211-ising-c4-03-even-channel/velocity.md)及 07 [形状稿](../../20261211-ising-c4-07-radial-comparison/metric/shape.md)的关系是采用相同的静止角概率，下面测的是指定切线上的**转角单磁热波**，不取伸缩平均。

## 结论

设 $|\phi|<\pi/2,\ C=\cos\phi,\ \theta=\pi/2+\phi,\ c>0$，
$$
       H=M^2,\quad h=\Lambda^2,\qquad
       \chi(t)=\chi_c^\phi(t)=
           e^{e^{i\phi}h/(4t)}J_X[e^{-e^{-i\phi}(t-c)m^2}]
                                        \qquad(t>c).
$$
内部位置概率为 $\mu(dx)$，一阶矩零，二阶矩 $h$。全部读数强交换。记 $\mu_t$ 为把其中的 $x$ 除以 $2t$，$\nu$ 为把 $x$ 除以 $\Lambda$，零长度处 $\nu=\delta_0$。对概率 $\sigma$ 写 $r_*\sigma$ 表把位置乘正数 $r$ 后的概率。令 $\nu_\infty$ 为下一节的静止概率，作用在 03 [标准重数空间](../../20261211-ising-c4-03-even-channel/support/inner.md#模群坐标) $\mathcal N$ 上。

对任一有界连续函数 $\Psi$，其变量为非负实数和两份带弱拓扑的概率，有
$$
 \boxed{\begin{aligned}
    &\lim_{t\to\infty}
        \langle\chi(t),\Psi(\Lambda/(2t),\mu_t,\nu)\chi(t)\rangle\\
       &\quad=\int_0^\infty e^{-2Cc m^2}
             \langle a_\theta(m),\Psi(m,m_*\nu_\infty,\nu_\infty)
                             a_\theta(m)\rangle\,\frac{dm}m,\\
       &a_\theta(m)=a(\log m+i\theta).
 \end{aligned}}                                                       \tag{1}
$$
无标准磁部分时右端为零。这里 $\Psi$ 由共同谱演算读出，重复采样均来自同一个随机概率。即便只在固定自旋空间工作，也不将多次采样换成均匀角概率的乘积。

## 标准部分的静止概率

在 $2du\,dv-dy^2$ 中用 $b,k,m$，$\alpha=(k^2+m^2)/(2b)$。按 03 变形整锥稿取 $g(w)=d(w)F(\omega(w))$，其中 $n(w)=(1,w^2/2,w)_{u,v,y}=d(w)(1,\omega(w))$。只需 $g\in C_c^\infty(\mathbb R)$ 实值，对应 $F$ 连续。则在正质量标准部分
$$
       \mathcal E(F)=b\int g((k+m y)/b)\,\nu_\infty(dy),\qquad
       \nu_\infty(dy)=\frac{2}{1+y^2}
              \varepsilon\!\left(d\left(\frac{y^2-1}{1+y^2},
                                           \frac{2y}{1+y^2}\right)\right).
                                                                    \tag{2}
$$
第二式按换元测度读，$\varepsilon$ 是静止系角能量除以总质量。说明为何可在指定切线上使用 03 速度稿的计算。只在标准部分平凡化，模伸缩 $e^{itD_+}$ 代替其几何伸缩。由 03 变形整锥稿 (1)–(2)，$\mathcal E$ 与全部平移强交换，在该模伸缩下乘 $e^t$，Lorentz 群按光向的一次齐次延拓作用。按 $b,k,m$ 分解，将各动量的能量概率搬到静止系。先用 $b,k$ 的零旋转和推进，再用模伸缩平移 $\log m$，在标准坐标中没有附加重数酉。故搬回的概率与 $b,k,m$ 无关。可先对可数稠密群参数及可数连续角窗用平移不变性取得常值代表，不需对零测的静止点取值。

静止系能量概率的总量一、空间一阶矩零，旋转由静止自旋实施。对旋转关系可同[速度稿的静止系论证](../../20261211-ising-c4-03-even-channel/velocity.md#角能量的静止系)先对群参数和动量同时取几乎处处，再由连续性得到任意旋转。固定方向无原子，因压在每个固定自旋上都是均匀角测度，随后用正性和可数直和。由 $b'=m(1-\omega_1)/\sqrt2$ 在静止系的表示，剥去总 $b=m/\sqrt2$ 得第二式，零旋转把横向速度加 $k/b$，得首式。$\nu_\infty$ 的零、一、二阶矩依次为 $1,0,1$。单磁向量 $a_0$ 在静止自旋零中，其开带延拓仍在这一闭空间，按解析唯一性即可。因此
$$
   \langle a_\theta(m),\nu_\infty(dy)a_\theta(m)\rangle
               =\|a_\theta(m)\|^2\frac{2\,dy}{\pi(1+y^2)^2}.
                                                                    \tag{3}
$$

## 转角热流的存在极限

取 $\Phi_t=\prod_{j=1}^n\mu_t(g_j)$，$g_j$ 为实光滑紧窗。记 $\mathfrak h(v,w)=\langle Mv,Mw\rangle$。有
$$
 \boxed{\begin{aligned}
       \chi'(t)&=-e^{-i\phi}H\chi(t)+\tfrac1{4t}[H,h]\chi(t),\\
       \frac{d}{dt}\langle\chi(t),\Phi_t\chi(t)\rangle
                       &=-2\Re\big(e^{-i\phi}\mathfrak h(\Phi_t\chi(t),\chi(t))\big).
 \end{aligned}}                                                       \tag{4}
$$
首式按质量和长度公共型域的配对理解。先说明正指数的合法性。对 $v=J_X[e^{-e^{-i\phi}(t-c)m^2}]$，$v,Hv$ 乘 $e^{C h/(4t)}$ 及任意固定次长度幂均为普通向量，按[指数域分片](critical.md#热波的域)，在 $t>c$ 的紧段一致。对实光滑长度截断 $D$ 用
$$
       \|M Dv\|^2=\Re\langle Hv,D^2v\rangle
                        +\|\mathbf1_{\Lambda>0}D'v\|^2
$$
及[长度链式 (3)](energy.md#零长度和源)。将 $e^{e^{i\phi}h/(4t)}$ 的实虚部分别作大端截断，差乘子代入上式，第一项用 $\|D Hv\|\|D v\|$ 上盖。故 $\chi(t)$ 在质量图中存在并局部连续。普通向量导数由分片直接给出。计算在紧长度测试上的导数，记 $p=e^{i\phi}/(4t)$，由 $\tfrac12[h,[H,h]]=4h$ 得
$$
      e^{p h}H e^{-p h}=H-p[H,h]-4p^2 h .
$$
按紧带指数共轭使用此式，导数中的 $p' h$ 与 $4 e^{-i\phi}p^2 h$ 抵消，得 (4) 第一行。用光滑长度带穷尽传给所需测试。具体对 $\chi$ 可用刚证的图收敛，对 $\Phi_t\chi$ 另用 $\Phi_t$ 保图并与长度强交换，$[H,h]$ 是公共型域上的连续型。

由 03 的采样链式，
$$
       \Gamma_{\Phi_t}=\tfrac12[\Phi_t,[H,\Phi_t]]\le C_g t^{-2},
           \qquad \partial_t\Phi_t=-\tfrac1{4t}[\Phi_t,[H,h]] .
$$
因此漂移项与显参数导数恰好相消，得到 (4) 第二行。取 $\Phi_t=1$ 有
$$
     2C\int_{t_0}^\infty\|M\chi(t)\|^2dt
                     \le\|\chi(t_0)\|^2,\qquad t_0>c .
$$
由二重项和酉共轭估计，$\|M\Phi_t v\|\le C_g(\|Mv\|+t^{-1}\|v\|)$。可把固定谱段上的恒等函数用光滑紧支函数的 Fourier 反演表示。于是 (4) 第二行绝对可积，证明这些读数都存在极限。对同一 $t$ 的两枚不同 $c,d$ 用极化，同一结论成立。极限在 $c,d$ 的实正紧段上连续，因为转角稿 (3) 前的全纯族有局部一致范数上盖，且乘子一致有界。对窗的一致范数连续性直接由概率性得到。

## 变形图识别读数

依 03 的[精确抛物线切口](../../20261211-ising-c4-03-even-channel/outgoing.md#精确的抛物线切口)，在 $S$ 面将光面剖面从 $y^2/(2S)$ 改为
$$
   \frac{y^2}{2S}+g_S(y/S),\qquad
          g_S(v)=\sup_w\{g(w)-S(w-v)^2/2\}.
$$
则递增区域为 $O_F\cap\{u<S\}$，$\|g_S-g\|_\infty\le\|g'\|_\infty^2/(2S)$。取一组支在 $V_+$ 内的实紧磁窗，在固定支撑下只取足够小的 $g$，使各窗同在 $O_F$ 内。图收敛仍用[转角稿 (3)](arrival.md#转过任意内角)的 $\theta/(2\pi)$ 次幂，因实窗半次幂上盖相同。标准部分投影不变。以下列出相对于原图点波配对仅有的附加乘子。

* 楔侧的 $Z_S$ 增加 $e^{-i H_{g_S(\cdot/S)}}$，与 $Q$ 强交换。作 $\theta$ 的虚推进，两槽配对的额外乘子为
$$
                 \exp\{2Cb\,\mu(g_S(w_0+x/S))\},
                 \qquad w_0=Y/S.
$$
同[中线稿 (4)](midline.md#左端的内部热波)按该生成元的有界谱带作实轴唯一延拓即可。在 $b$ 紧段剖面荷有界。去带时该因子的上盖 $e^{2Cb\|g\|_\infty}$ 由点窗的时状余量支付，余下 $b,w_0$ 支配与原稿相同。可先将 $g_S$ 换成 $g$，再以 $t=S/(2b)$ 用上节极限，位置参数就是 $w_0+x/(2tb)$。有限乘积读数的存在性以指数幂级数传给这里的指数。
* 整锥侧按 03 变形整锥稿 (1)，模酉在标准部分上为 $e^{i(1-e^\tau)\mathcal E(F)}e^{i\tau D_+}$。按 $\mathcal E(F)$ 有界谱带作 $\tau=i\theta$ 的延拓，配对的附加因子为
$$
           e^{2C\mathcal E(F)}=
             \exp\left\{2Cb\int g(w_0+m y/b)\,\nu_\infty(dy)\right\},
                      \qquad w_0=k/b .
$$
同样由 $e^{2Cb\|g\|_\infty}$ 控制，亦可先在有界 $b$ 段识别。其余部分为 [中线稿 (5)](midline.md#右端的标准磁谱)的转角版本。

说明如何从两点配对去掉外坐标。点坐标取 $(u,v,y_0),(u',v',y_0')$，先固定 $u=u'>0$，$v=v'$ 取充分大的任意数，$y_0=y_0'$ 在零附近取任意小实数。两端核均连续，因上段一致支配和上节极限连续，故可由实光滑窗取到该组点。两侧公共因子均为
$$
                e^{-2Cb(v+u w_0^2/2-y_0 w_0)}\,db\,dw_0 .
$$
先用 $v$ 上的 Laplace 唯一性，连续性给每个 $b>0$。再在 $y_0$ 上用双边 Laplace 唯一性，因 $w_0$ 上有 Gaussian 权，两边的积分关于该参数全纯。于是对每个 $w_0$ 得到内核相等。取 $b=1,\ u=2c,\ w_0=0$，令 $g$ 为任意有限光滑紧窗的充分小实线性组合，在零参数处求导，得到
$$
   \lim_{t\to\infty}\langle\chi(t),\Phi_t\chi(t)\rangle
        =\int_0^\infty e^{-2Cc m^2}
           \left\langle a_\theta(m),
               \left(\prod_j\int g_j(m y)\nu_\infty(dy)\right)a_\theta(m)
           \right\rangle\frac{dm}m .
                                                                    \tag{5}
$$

## 同时读取长度和形状

为在 (5) 中同时读 $\Lambda/(2t)$，把 $t,c$ 改为 $t+u,c+u$，$u>0$。原始 $v$ 不变，两个正指数的差在配对中给乘子
$$
          \exp\left\{-2Cu\frac{t}{t+u}\big(\Lambda/(2t)\big)^2\right\}.
$$
$\Phi_{t+u}$ 可按一致范数改回 $\Phi_t$，因各 $g_j$ 连续紧支。故得 $e^{-2Cu m^2}$ 加权下的全部 (5)。在 $[0,\infty]$ 上由这些乘子及常数生成稠密代数。长度的普通极限见[转角稿 (4)](arrival.md#转过任意内角)，无零点及无穷点质量。

$\nu$ 的二阶矩至多一，$\mu_t$ 的二阶矩正是 $(\Lambda/(2t))^2$。故当该长度比限制在任一正紧段，两种概率均属于二阶矩有固定上盖的弱紧集，且 $\nu$ 从长度比和 $\mu_t$ 作连续反向伸缩得到。光滑紧窗乘积在此紧集上分点，加常数后构成稠密代数。由此得到 (1)，先在正紧长度比上逼近，再撤去两端。此论证同样适用于 $\rho_\theta$ 为零的情形，因左边全部读数均由总质量上盖。
