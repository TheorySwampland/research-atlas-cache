# 单腿法向截断与共同纵坐标

在每条实际切线上采用[两磁波 (1)–(3)](../shellflux/pair.md)、[真实位移 (1)–(3)](../shellflux/shift.md)、[点共轭 (1)–(5)](../shellflux/point.md)、[外窗 (1)–(3)](../shellflux/outside.md)及[单磁质量 (1)–(3)](../light/scalar.md)的候选输入。内积对第二槽线性，$2\,du\,dv-dy^2$ 为度规，$a,b$ 分别为 $u,v$ 的平移动量，$E=1+a+b$，$\mathcal E_r$ 为 $E^r$ 的图空间，负指数取完备化。记 $\delta=\beta-1/2\in(0,1/4)$。

## 两个标架

取相距正的有界横区间 $I<J$，$y\in I,\ z\in J$。实光滑剖面 $0\le\chi\le1$ 在 $\bar I$ 邻域为一、$\bar J$ 邻域为零，所有导数有界。按[真实位移 (1)](../shellflux/shift.md)，在同一物理 Hilbert 空间定义
$$
 \begin{array}{ll}
     a_y=H_\chi^{(a)},&a_z=H_{1-\chi}^{(a)},\\
     L=H_\chi^{(b)},&P=H_{1-\chi}^{(b)}=b-L.
 \end{array}
$$
上标为 $a$ 时沿 $u$ 方向移动，上标为 $b$ 时沿 $v$ 方向移动。同一行的两算子非负且强对易，第一行和为 $a$，第二行和为 $b$。不同两行不交换使用。采用 $b$ 标架时 $H_f^{(b)}=bG_f$，$G_f=\int f(Y+x)\,\mu(dx)$，$Y=i\partial_k$。所谓 $a_z$ 的下标 $z$ 只标明整枚右窗，不依赖窗内坐标。

记 $\Psi_\eta$ 为 $\eta(y,z)$ 涂抹的两磁点 $(0,0,y),(0,0,z)$ 作用真空并扣去真空分量的波，$\eta\in C_c^\infty(I\times J)$。它在 $b$ 标架中为不依赖 $b$ 的 $\zeta_\eta$，换轴后则为不依赖 $a$ 的同一系数。以下也写 $\Psi_{y,z}$，按 $\eta$ 测试。设 $\Pi_R=\mathbf1_{b\le R}$。再以 $\mathcal B_r$ 表 $(1+a)^r(1+b)^r$ 的图空间，负指数仍取完备化。先给两个公式。

* 对每个 $\delta<r\le 1/2$，有 $\Psi_\eta\in\mathcal B_{-r}$。在 $b\le R$ 上此图与 $\mathcal E_{-r}$ 等价。全空间的普通能量图结论只对 $2\delta<r\le1/2$ 使用。成立
$$
                e^{-\epsilon a_z}\Psi_\eta\to\Psi_\eta
                  \quad\text{于 }\mathcal B_{-r},\qquad
                           \epsilon\downarrow0 .                    \tag{1}
$$
* 取 $\rho\in C_c^\infty(\mathbb R)$，在 $[0,R]$ 邻域恒一。任取 $q\in\mathcal S(\mathbb R)$，包括在正半轴等于 $e^{-\epsilon p}$ 的光滑延拓。若 $\Pi_R\xi=\xi,\ \xi\in\mathcal E_{1/2}$，则有
$$
 \boxed{\begin{split}
   \langle\xi,q(a_z)\Psi_\eta\rangle
       +q(0)\langle\xi,\Omega\rangle
              \iint\eta(y,z)K_X(z-y)\,dy\,dz
    &= \iint\eta(y,z)
             \langle \phi(0,0,y)\xi,\,
                   \rho(P)q(a)\phi(0,0,z)\Omega\rangle\,dy\,dz .
 \end{split}}                                                       \tag{2}
$$
这里 $K_X$ 为归一磁二点。右端要先对 $z$ 测试，$\rho(P)$ 只用来定义该槽的向量。式中共同的 $v$ 坐标精确为零，没有在 $v$ 上保留固定宽度。只要求外部总 $b$ 有上界。

## 全能量图

写 $D_*^2=M^2+k^2$，外测度为 $db\,dk/(8\pi^2 b)$ 乘内部谱。高 $D_*$ 部分有
$$
        \|\mathbf1_{D_*\le T}\zeta_\eta\|
                     \le C T^{2\delta}\|\eta\|_2,\qquad T\ge1,
$$
由两磁波稿 (2)。在 $D_*\le t\le1$，再限 $b\in[t,2t]$，则通常能量至多 $C t$，该 $b$ 带的对数长度固定。由[单位类空对的低能估计](../shellflux/diagonal.md#单位类空对的横向动量)给
$$
        \|\mathbf1_{D_*\le t}\zeta_\eta\|\le C t^{2\alpha}\|\eta\|_1 .
$$
对 $db/b$ 先积两种图权。按 $D_*\ge1$ 及 $0<D_*<1$ 分开，直接分段积分给
$$
 \begin{aligned}
   \int_0^\infty(1+b+D_*^2/(2b))^{-2r}\frac{db}b
       &\le C_r\begin{cases}D_*^{-2r},&D_*\ge1,\\
                              1+|\log D_*|,&0<D_*<1 ,\end{cases}\\
   \int_0^\infty(1+b)^{-2r}(1+D_*^2/(2b))^{-2r}\frac{db}b
       &\le C_r (1+D_*)^{-4r}(1+|\log D_*|).
 \end{aligned}
$$
两端按二幂段相加即得 $\Psi_\eta\in\mathcal E_{-r}$ 当 $r>2\delta$，及 $\Psi_\eta\in\mathcal B_{-r}$ 当 $r>\delta$。**纠正**　初稿在第一行求和时误用 $r>\delta$。t15m 指出高带平方代价为 $T^{4\delta}$ 后，这里保留全空间的两种不同图权。下游只在 $b$ 有上界时使用较低指数。

由[共用图域](../shellflux/line.md#共用图域)，任一上述光面位移群在 $\mathcal E_{\pm r}$ 上强连续，图界随实参数至多线性。强连续性在正半阶还可直接用点共轭稿的图界 $\|K_*V_g\xi\|\le\|K_*\xi\|+b\|g'\|_\infty\|\xi\|$，结合 Hilbert 空间强收敛、图弱收敛和范数上极限。对负阶用稠密逼近。因此 (2) 可取 $r=1/2$ 的普通能量图，$q(a_z)$ 由 Fourier 积分保持此图。

对 (1) 还需 $S=e^{-\epsilon a_z}$ 一致保持 $\mathcal B_{\pm r}$，$0<\epsilon\le1$。取 $a$ 标架，$a_z=a W$，其中 $W=G_{1-\chi}^{(a)}$。按[乘子公式 (3)–(4)](../midpoint/arc.md#乘子的图估计)有 $\mathcal G(W)\le C W$，因为 $1-\chi$ 非负、二阶导数有界，故 $|\chi'|^2\le C(1-\chi)$。于是
$$
             \mathcal G(S)\le C(\epsilon a)^2 e^{-2\epsilon a W}W
                               \le C'\epsilon a .
$$
在固定 $a>0$ 的纤维，对 $S$ 和 $(2-S^2)^{1/2}$ 分别用该稿 (3) 后相加，恒等算子项直接相消。用 $D_*^2=2ab$ 并除以 $2a$，即得
$$
             \|\sqrt b\,S u\|^2\le 2\|\sqrt b\,u\|^2+
                                                  C\epsilon\|u\|^2 .
$$
这在每个纤维对 $a$ 一致，乘 $(1+a)^{1/2}$ 积分、插值及对偶给出所需的图界。群图与此处的谱定义在普通向量及共同负阶图上相容，可在紧能带上逼近。又有
$$
      \|(e^{-\epsilon a_z}-1)\Psi_\eta\|_{\mathcal B_{-r}}
             \le C_{\eta,r,r'}\epsilon^{r-r'},\qquad \delta<r'<r .
                                                                    \tag{3}
$$
确实 $\|(S-1)(1+a)^{-r}\|\le C\epsilon^r$，因 $a_z\le a$ 且与 $a$ 强对易。由此得 $\mathcal B_0\to\mathcal B_{-r}$ 的相同上盖，与 $\mathcal B_{-r}\to\mathcal B_{-r}$ 的一致界插值即得 (3) 和 (1)。特别
$\|\Pi_R(S-1)\Psi_\eta\|_{\mathcal E_{-r}}\le C_{\eta,r,r',R}\epsilon^{r-r'}$。

## 单磁波与 $P$ 截断

令 $\Xi_j=\int j(z)\phi(0,0,z)\Omega\,dz$，$j\in C_c^\infty(J)$。对 $\beta/2<s<1/2$，有
$$
     \rho(P)q(a)\Xi_j,\quad
     bY\,\rho(P)q(a)\Xi_j
            \ \in\operatorname{Dom}\big(E^s(1+b)^m\big)
                     \qquad(m=0,1,\ldots).                           \tag{4}
$$
各自范数由 $j,q$ 的有限半范数上盖，常数可依赖 $\rho$。先在 $b$ 的正紧带计算。未乘 $\rho(P)$ 的单磁波在 $b,k$ 上为
$$
             W(b,k)=\widehat j(k)
                    J_X\!\left[q\!\left(\frac{k^2+N^2}{2b}\right)\right] ,
$$
其中 $N$ 表输入磁质量。对 $bY W$ 在 $\widehat j$ 及 $q$ 上分别微分，只多出 $ib\widehat j'(k)$ 或 $ik\widehat j(k)$，后一项将 $q$ 换为 $q'$。$Y$ 与 $P$ 强对易。对 $0<b\le1$，$E^{1/2}$ 加权仍可用 $q$ 的快降支付，故由磁质量
$\rho_X([0,T])\le C(T^{2\delta_-}+T^{2\delta})$，$\delta_-=\alpha-1/2>0$，两波在 $b$ 纤维的加权平方范数至多 $C(b^{\delta_-}+b^\delta)$。$\rho(P)$ 保持此图，在各 $b$ 上有共同上盖。

对 $b\ge1$，不加 $\rho(P)$ 时两波在 $\mathcal E_{1/2}$ 的纤维范数仅有多项式增长。在普通范数中加 $\rho(P)$ 后则有任意次快降。证明后一条时，把 $q((k^2+N^2)/(2b))$ 按 $k^2/(2b)$ Taylor 展开，阶数自选。余项的内部范数有
$$
              C_n b^{\delta/2}(k^2/b)^n
$$
上盖，因 $q^{(n)}$ 在所用正半轴上可取 $C_{n,p}(1+N^2/b)^{-p}$ 的上盖。故乘横向 Schwartz 因子及至多一阶 $b,k$ 权后，余项可任意次快降。保留项在 $Y$ 上是支在 $J$ 的窗及其导数，内部是 $J_X[h(N/\sqrt b)]$，其中 $h$ 为偶 Schwartz 函数。

当 $b$ 超过 $2\sup|\operatorname{supp}\rho|$ 时，$\rho(P)$ 只读 $G_\chi(Y)\ge1/2$。在 $Y\in J$ 上，$G_\chi(Y)\le C\Lambda^2$，故只读 $\Lambda\ge c_0>0$。对上述偶 Schwartz 波，在这一长度区域任意次快降。具体将 $h$ 的 Fourier 原像在长度参数 $|t|\lesssim1$ 和 $|t|\asymp2^n$ 分段，由[单磁质量的余弦支撑 (2)](../light/scalar.md)，第 $n$ 段支在 $\Lambda\le C2^n/\sqrt b$，只需 $2^n\gtrsim\sqrt b$ 的尾段。各段的质量范数至多 $C_p b^{\delta/2}2^{-pn}$，由原像及其任意阶导数的快降和质量上盖得到。于是 $\rho(P)$ 后的普通范数有任意次快降。与正半阶的多项式上盖插值，按 $db/b$ 积分即证 (4)。

## 真实两点与虚位移

令 $q(a)=\int q_0(u)e^{iua}du$，先令 $q_0$ 光滑紧支，$\eta(y,z)=i_0(y)j(z)$，且 $\xi$ 为紧能带向量。在内磁点另加光滑概率窗 $h_\lambda(v)$，支在 $|v|\le\lambda$。$\lambda$ 充分小时，这一时空窗与外磁点 $(0,0,y)$ 严格类空，因为 $u$ 的范围固定且横向有隙。右端因而是
$$
      \int i_0(y)j(z)q_0(u)h_\lambda(v)
            \langle\xi,\phi(0,0,y)\phi(u,v,z)\Omega\rangle\,
                   dy\,dz\,du\,dv
$$
在 $\lambda\downarrow0$ 的极限。说明识别。固定 $\lambda$ 时先在外点用时空近似单位，按实时间磁点型和能带上的类空核光滑性取极限，这给两个点依次作用的配对。内时空磁窗作用于真空在所有能量图中。由于 $1-\chi(y)=0$，点共轭使 $\phi(0,0,y)$ 与 $e^{itP}$ 在型上对易，故可将左槽中不改 $\xi$ 的 $\overline\rho(P)$ 移到内侧。右向量恰为 (4) 第一枚乘 $\widehat h_{\lambda,+}(b)$，在所用图中强趋于 (4)，可用点型取回极限。

另一方面，对紧能带输出，上述物理积分由严格类空核连续性直接在 $v=0$ 取值。真实位移稿 (1) 的证明允许任意实纵坐标，故在该处波为 $e^{iu a_z}\Psi_\eta$ 加真空项。这里与图定义的一致性也可先在 $a$ 的正紧带中验证，再用图收敛。由此得 (2)。一般 $q_0$ 在 Schwartz 空间逼近，右端用 (4)，左端用群图上盖。再由两端连续性把 $\xi$ 延至固定 $b$ 带的 $\mathcal E_{1/2}$。一般 $\eta$ 在固定稍大横窗中作光滑张量展开，各费用只需有限阶半范数，故级数可以绝对求和。

**限制**　(2) 中用到 $\rho(P)$ 对横向另一端的消灭。没有把一般无 $v$ 窗的单个 $\Xi_j$ 解释成真空 Hilbert 向量。$e^{-\epsilon a_z}$ 也没有与 $H_f^{(b)}$ 交换。

**相关工作**　02 的[单磁腿位移 (1)–(6)](../../20261211-ising-c4-02-entropy/isolate/leg.md)也给出了正紧 $b$ 带上的 (2)，其紧余弦支撑还给具体的近端频带。该部分相同，不另计。此处写出全图 (1) 与 (3)、$bY$ 作用下的延拓，并供[内段负转移](interior.md)使用。
