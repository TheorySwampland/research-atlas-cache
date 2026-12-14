# 任意慢变耦合逐点制备轨道，允许增长观测窗

采用[重建及条件次高斯](tracebalancegibbs.md)、[换坐标公式](tracebalancemap.md)、[熵体积公式](entropyjumpvolume.md)及其候选条件。全篇仍取实际非固定、局部伸缩信息有限的分支。以下为纸面候选。不同于单一球的常数作用，这里同一份位形的各处可设置不同的局部尺度，也允许剖面穿过零。

## 1　逐点估计

给定非负紧支 Lipschitz 函数 $u$，令 $u_R(y)=u(y/R)$，$R\ge 2$，在整份固定端磁律上置
$$
 A_R[u]=\sum_a\mathcal O_a(g_a(u_R)),\qquad
 P_R[u]=\log E_Q e^{A_R[u]},\qquad
 d\nu_R[u]=e^{A_R[u]-P_R[u]}\,dQ .
$$
这里 $g_a(r)=c_a r^{3-k_a}/(3-k_a)$。存在唯一的归一化概率倾斜由[压力上盖 (2)](entropyjumppressure.md)保证。记 $\chi(P,Q)=\|dP/dQ-1\|_{2,Q}$，平方即 Pearson 散度，下式中的律均只读 $B(x,l)$ 的**全部**磁资料。若 $1\le l$，$l^{4-\alpha}\le cR$，则
$$
 \boxed{\quad
 \chi(\nu_R[u],\mu_{u_R(x)})+\chi(\mu_{u_R(x)},\nu_R[u])
        \le C\left(\frac{l^{4-\alpha}}{R}\right)^{\alpha/4}.
 \quad}                                                             \tag{1}
$$
常数仅依赖 $u$ 的上盖与 Lipschitz 常数及候选输入，$x$ 任意。总变差同阶，两向 KL 上盖为右边的平方。更强地，仅需在 $B(x,L)$ 内有指定剖面，$L=(R l^\alpha)^{1/4}$。其外可用任意非负 $Q$ 外权，只要求归一化有限且正。

证明先给一般局部估计。设 $1\le l\le L/2$，内作用的各系数在 $B=B(x,L)$ 中距常值 $g_a(r)$ 至多 $\delta$，$r$ 在固定有界段。给定球面 $\mathcal S$，基准内律 $\rho$ 是 $\mu_r$ 的条件律，变形核相对它为 $D=e^U/E_\rho e^U$，$U$ 为作用差。由[条件次高斯 (3)](tracebalancegibbs.md)及有限表，
$$
       \log E_\rho e^{t(U-E_\rho U)}
                  \le C t^2 b^2,\qquad b=\delta L^{3-\alpha}.
$$
若 $b\le C_0$，对任意固定 $p\ge1$，
$$
      \|D-1\|_{p,\rho}\le C_p b,\qquad E_\rho D^{-p}\le C_p .
$$
用 $|e^z-1|\le |z|e^{|z|}$、归一化对数至多 $C b^2$ 即得。条件到 $B(x,l)$ 两项仍真，由 Jensen。由[远壁控制 (2)](tracebalancegibbs.md)，这份小球上 $\rho$ 相对无条件 $\mu_r$ 的密度在 $\exp(\pm C(l/L)^\alpha)$ 之间。故变形后小球相对 $\mu_r$ 的密度 $J$ 满足
$$
       \|J-1\|_{p,\mu_r}\le C_p(b+(l/L)^\alpha),\qquad
                  E_{\mu_r}J^{-p}\le C_p .
$$
任意允许的球面混合仍然如此。用 $p=4$ 及
$\chi(\mu_r,J\mu_r)^2=E_{\mu_r}(J-1)^2/J$ 即得双向估计。取 $r=u_R(x)$，因 $3-k_a>1$，可用 $\delta\le C L/R$，取所述 $L$ 即得 (1)。

## 2　用共形图匹配一阶空间变化

若 $u$ 有有界 Lipschitz 一阶导数，且 $u_R(x)=r\ge r_*>0$，令 $b=\nabla\log u_R(x)/2$。取局部图
$$
          \phi(x+z)=\frac{z-b|z|^2}{1-2b\cdot z+|b|^2|z|^2},
      \qquad \lambda(x+z)=\frac{1}{1-2b\cdot z+|b|^2|z|^2}.
$$
以 $K$ 表[换坐标稿 (1)](tracebalancemap.md)的带磁权拉回。若 $l^{5-\alpha}\le cR^2$，则
$$
 \boxed{\quad
   \chi(\nu_R[u],K\mu_r)+\chi(K\mu_r,\nu_R[u])
        \le C\left(\frac{l^{5-\alpha}}{R^2}\right)^{\alpha/5}.
 \quad}                                                             \tag{2}
$$
在 $B(x,L)$ 取 $L=(R^2l^\alpha)^{1/5}$，有 $L/R$ 小，图和逆图一致双 Lipschitz，且 $|u_R-r\lambda|\le C(L/R)^2$。由换坐标稿 (1)–(2)，转到像球后作用与 $g_a(r)$ 的系数误差至多 $C(L/R)^2$。像球半径 $\asymp L$，内观测支撑于半径 $O(l)$ 且距球壁 $\gtrsim L$ 处，故上一节局部估计仍成立，得 (2)。当 $R$ 有界可缩小常数 $c$。这里给的是整份局部概率律的控制。它不声称已经分辨出 $R^{-1}$ 阶的线性修正。

## 3　体积压力与两份剖面的相对熵

对任意两份非负紧支 Lipschitz 剖面 $u,v$，有
$$
 \boxed{\begin{aligned}
  R^{-3}P_R[u]&=-\frac{c_0}3\int_{\mathbb R^3}u(z)^3\,dz
                                          +O(R^{-\alpha/4}),\\
  R^{-3}{\rm KL}(\nu_R[u]\Vert\nu_R[v])
      &=\int_{\mathbb R^3}D(u(z),v(z))\,dz+O(R^{-\alpha/4}).
 \end{aligned}}                                                     \tag{3}
$$
常数还可依赖支撑半径。$D$ 是[熵体积公式 (1)](entropyjumpvolume.md)的正函数，故异剖面的费用严格为体积阶。两份律定义在全空间，这里没有漏掉支撑外的边界项。

对任意单位立方 $C$ 内支撑、模至多一的实可测 $f$，(1) 及低场在固定球上一致二次矩给
$$
        E_{\nu_R[u]}\mathcal O_a(f)
          =m_a\int f(y)u_R(y)^{k_a}\,dy+O(R^{-\alpha/4}).
$$
这里用 $\mu_r$ 下的均值密度为 $m_a r^{k_a}$，且 $k_a>1$，将立方中心值换至各点只付 $O(1/R)$。对 $\theta u$，$\theta\in[0,1]$，误差一致。按 $\theta$ 微分 $P_R[\theta u]$ 并沿单位立方求和，一阶导数测试为 $c_a\theta^{2-k_a}u_R^{3-k_a}$。固定 $R$ 的微分由有限表将 $A_R[\theta u]$ 写成 $\theta$ 各幂乘固定随机变量及次高斯界即得。代入均值，主项
$\sum_a c_a m_a\,\theta^2\int u_R^3=-c_0\theta^2\int u_R^3$。积分得首式。再对 $A_R[u]-A_R[v]$ 直接用均值式，加两份对数归一化之差，给次式。

同样的局部估计还允许在整份剖面下读经验均值。固定有界局部磁柱 $F$，$\tau_y$ 表平移，$\psi$ 为紧支连续函数。则
$$
 R^{-3}\int\psi(y/R)\tau_yF\,dy
       \ \longrightarrow\ \int\psi(z)E_{\mu_{u(z)}}F\,dz
                   \qquad\text{于 }\nu_R[u]\text{ 的均方意义}.
$$
均值由 (1) 直接给出。相距 $>2 R^{1/4}$ 的读数对，以第一个读数为心取 $R^{1/4}$ 的球。给定其全部外资料时 (1) 的局部证明仍然适用，故协方差 $O_F(R^{-\alpha/4})$。近对直接用有界性。这就证明所述收敛。

以上对每一处局部选择**任意**非负慢变尺度。因而这一分支若存在，仅凭对每个局部条件核的可积性、跨开集相容性及体积熵正性，并没有立即的矛盾。还须用真实格上相同微观操作对不同位置耦合所施加的额外限制。
