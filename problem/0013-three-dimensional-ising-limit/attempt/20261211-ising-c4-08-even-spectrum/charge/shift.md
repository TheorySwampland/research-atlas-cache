# 一次抛物线模位移和一次光向平移的磁相关

Lacia，ising-c2-08。固定[入口](../ATTEMPT.md)的题定模型和完整 C，使用 t16w 的[磁质量与长度支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[长度截断 (3)–(5) 及一处等号](../../20261211-conformal-locality/escape/length/upper.md)、[单条切线选择](../../20261211-conformal-locality/light/selection.md)和[中点回归选择](../../20261211-conformal-locality/escape/length/README.md)的候选输入，特别包括 02 的[端点平衡 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)及 07 的[排除慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。一切读数先在单枚实际切线上取。无需预设单枚切线有尺度律、质量谱有密度或真实抛物线荷等于有界剖面的二阶矩。

## 一次比较

令 $K_X(1)=1$，坐标 $2\,du\,dv-dy^2$，平移相位 $au+bv-ky$。右楔取 $u<0<v$，$Q$ 为沿 $v$ 方向、剖面 $y^2$ 的真实截锥模差，规范同[本端抛物线](../parabola.md)，内部表示
$$
     2ab=k^2+M^2,\qquad Q=b(Y^2+\Lambda^2),\qquad Y=i\partial_k.
$$
在有界算子的叙述中取[磁场网](../../20261211-ising-kac-fold/modular/energy.md)自身的模差。按[本端标准实空间](../net.md#局部实空间)，增广只另加翻号偶的应力真空波。翻号保持两种网的实空间，故两种 Tomita 图在奇空间上相同，模差在奇空间也相同。以下全部单磁读数均在此空间。
$\phi$ 为磁场。取单位磁点波
$$
       \psi_X=e^{-a-b/8}\phi(0)\Omega_X,\qquad
       L_X(\lambda)=\langle\psi_X,e^{-\lambda Q}\psi_X\rangle .
$$
点波通过正虚时间定义。设存在一个共同的实数 $\lambda>0$，使每枚实际切线都有
$$
 \boxed{\qquad
       L_X(\lambda)\le
       \langle\psi_X,e^{-\lambda b/4}\psi_X\rangle
                   = K_X\big(\sqrt{1+\lambda}\big).
        \qquad}                                                     \tag{1}
$$
则完整 Comparator C 成立。只须在非固定切线上检验同一 $\lambda$。可特别取 $\lambda=1$，比较 $K_X(\sqrt 2)$。下文给出真实楔的解释、严格反向余量和回归证明。**尚未从物理网推出 (1)。**

在 $\psi_X$ 上，$Q$ 和 $b/4$ 是两枚对易非负荷，比较只用它们在一处的 Laplace 变换。$Q$ 的外部份 $bY^2$ 在此态给固定因子 $(1+\lambda)^{-1/2}$，故还可以只测内部 $b\Lambda^2$，
$$
      \langle\psi_X,e^{-\lambda b\Lambda^2}\psi_X\rangle
          \le \sqrt{1+\lambda}\,K_X(\sqrt{1+\lambda}).
                                                                    \tag{2}
$$
右边正是一份概率平均。取概率 $2\pi e^{-m}d\rho_X(m)$，其中 $\rho_X$ 为磁质量测度，则右边为 $e^{-(\sqrt{1+\lambda}-1)m}$ 的均值。

## 实楔上的读法

令 $\Delta,J_W$ 为右楔模算子、模共轭，$V_\lambda=e^{i\lambda Q}$，$U_\lambda=e^{i\lambda b/4}$。对右楔内的有界自伴 $A$，由[楔模几何](../../20261211-ising-kac-fold/modular/wedge.md)及正模差的仿射关系，
$$
  \begin{aligned}
        \langle J_W A\Omega,V_\lambda A\Omega\rangle
                 &=\langle\Delta^{1/4} A\Omega,
                               e^{-\lambda Q}\Delta^{1/4} A\Omega\rangle,\\
        \langle J_W A\Omega,U_\lambda A\Omega\rangle
                 &=\langle\Delta^{1/4} A\Omega,
                               e^{-\lambda b/4}\Delta^{1/4} A\Omega\rangle .
  \end{aligned}                                                     \tag{3}
$$
事实上写 $B=-\log\Delta/(2\pi)$，$e^{itB}Qe^{-itB}=e^t Q$，$b$ 同样。将 $e^{itB}V_\lambda A\Omega=e^{i\lambda e^tQ}e^{itB}A\Omega$ 延到 $t=i\pi/2$，右侧第一份算子在条带内为收缩，另一份由 Tomita 域给出。左边也有此延拓，因 $V_\lambda$ 保真空且向内。再用 $\Delta^{1/2} A\Omega=J_W A\Omega$ 即得首式，次式相同。

对右楔点 $p=(-1,1/8,0)$ 取实紧支时空近似单位得到磁窗 $A$，右端的 $\Delta^{1/4} A\Omega$ 在磨光撤去时趋于 $\psi_X$。具体地，绕楔棱的推进把 $(u,v,y)$ 送到 $(e^{-t}u,e^t v,y)$。实窗先按磁波表示推进，$0<\Im t<\pi$ 时两份纵坐标的虚部均正，给出管内延拓。在 $t=i\pi/2$ 附近，窗支在 $p$ 的紧邻域内使两份虚部有共同正下界。故可在 Hilbert 范数中撤去窗。实磁窗在真空上属于楔的标准实空间，由[实时间磁场的局域性](../../20261211-ising-kac-fold/modular/energy.md)也可先取闭场的有界截断同时逼近真空及伴随真空，再取实部。对固定窗这给 $\Delta^{1/2}$ 图逼近，因而给 $\Delta^{1/4}$ 图逼近。于是 (1) 就是 (3) 左边的比较，先取有界代表的极限，再撤去磁窗。两项可分别写成镜磁窗和 $V_\lambda A V_\lambda^*$ 或 $U_\lambda A U_\lambda^*$ 的真空相关。镜点为 $(1,-1/8,0)$，平移一项的类空距离为 $\sqrt{1+\lambda}$。全程无需对无界点场作楔代数中的算子断言。

## 截断余量的 Laplace 变换

暂去掉 $X$。比较维数取任意 $D>1/2$，置 $\delta=D-1/2$。记 $J:L^2(\rho)\to\mathcal K$ 为内部标量等距嵌入，
$$
         f_c(m)=e^{-cm^2},\qquad
         h(t)=\|f_{t/2}\|^2,\qquad c,t>0 .
$$
取 t16w [截断稿 (3)–(5)](../../20261211-conformal-locality/escape/length/upper.md#任意参考维数下的长度截断)的尾 $G_{c,T}$。其 Laplace 变换为
$$
 \begin{aligned}
   \int_0^\infty e^{-zT}G_{c,T}(m)\,dT
     &=\frac{f_c(m)-B_c(z,m)}{z},\\
   B_c(z,m)&=(1+4cz)^{-\delta}
                      \exp\left[-\frac{cm^2}{1+4cz}\right]
                               \qquad(\Re z>0).
 \end{aligned}
$$
这是将该稿的长度平方密度从 $T$ 积到无穷再换序。可逐 $m$ 计算，再由该稿 (4) 的二次可积性读入 $L^2(\rho)$。真长度的尾与参考尾有
$$
        \|\mathbf1_{\{\Lambda^2>T\}} J f_c\|^2
               =\|G_{c,T}\|^2-\|W_{c,T}\|^2,\qquad
        W_{c,T}=\mathbf1_{\{\Lambda^2\le T\}}J G_{c,T}
$$
于几乎处处 $T>0$。令 $\alpha>0$，$d\gamma(y)=dy/(\pi(1+y^2))$，$z_y=\alpha(1+iy)/2$。则
$$
 \boxed{\begin{aligned}
    \langle J f_c,e^{-\alpha\Lambda^2}J f_c\rangle
     &= 2\langle f_c,B_c(\alpha)\rangle
         -\int\|B_c(z_y)\|^2\,d\gamma(y)
         +\int_0^\infty \alpha e^{-\alpha T}\|W_{c,T}\|^2\,dT .
 \end{aligned}}                                                     \tag{4}
$$
内积在 $L^2(\rho)$ 中。证明是用谱分解把左边写成 $\|f_c\|^2$ 减去按 $\alpha e^{-\alpha T}$ 加权的真尾。对 $e^{-\alpha T/2}G_{c,T}$ 作 Plancherel，参考尾的加权平方积分等于 $\int\|f_c-B_c(z_y)\|^2d\gamma(y)$。对每个 $m$，$B_c(z,m)$ 在右半平面有界全纯，$\int B_c(z_y,m)d\gamma(y)=B_c(\alpha,m)$，可用 Poisson 公式，或在长度积分中用 Cauchy 特征函数。平方项有限由同一 Plancherel 等式和三角不等式得到，故交叉项换序合法。展开即得 (4)。

## 一个严格的有限差分式

令
$$
 \begin{aligned}
     s_0&=\tfrac12\log(1+\lambda),&
     s&=\tfrac12\log\frac{1+2\lambda}{1+\lambda},\\
     \ell(y)&=s_0+\tfrac12\log\left(1+
                   \frac{\lambda^2 y^2}{(1+\lambda)^2}\right),&
     F_D(x)&=e^{2Dx} K(e^x).
 \end{aligned}
$$
有 $0<s<s_0\le\ell$，以及
$$
                 \int\ell\,d\gamma=s_0+2s.                           \tag{5}
$$
事实上 $\int\log(1+q^2y^2)d\gamma=2\log(1+q)$ 于 $q\ge0$，对 $q>0$ 微分并积分有理函数即可。对每个 $D>1/2$，
$$
 \boxed{\quad
       (1+\lambda)^D L_X(\lambda)
             =2F_D(-s)-\int F_D(-\ell(y))\,d\gamma(y)
                         +\mathcal W_{D,\lambda}(X),\qquad
       \mathcal W_{D,\lambda}(X)\ge0 .
        \quad}                                                      \tag{6}
$$
若 $X$ 非固定则余量严格为正。

核对常数。在外测度 $db\,dk/b$ 中，$\psi_X$ 的截面为
$$
         e^{-b/8-k^2/(2b)}J f_{1/(2b)} .
$$
对 $e^{-\lambda bY^2}$ 作 Gaussian 积分，外部权为 $(1+\lambda)^{-1/2} d\omega(b)$，其中
$$
      d\omega(b)=\sqrt\pi\, b^{-1/2}e^{-b/4}\,db,\qquad
      \int h(c'/b)\,d\omega(b)=\sqrt{c'} K(\sqrt{c'}) \quad(c'>0).
$$
末式由 $K(r)=(2\pi/r)\int e^{-rm}d\rho(m)$ 得到。将 (4) 用于 $c=1/(2b),\ \alpha=\lambda b$，第一项中的质量热时为 $e^{-2s}/b$，标量因子为 $(1+2\lambda)^{-\delta}$。第二项中的质量热时为 $e^{-2\ell(y)}/b$，标量因子为 $|1+\lambda+i\lambda y|^{-2\delta}$。用 $d\omega$ 积分后，连同外部的 $(1+\lambda)^{-1/2}$，两份因子分别变成 $(1+2\lambda)^{-D}$ 和 $|1+\lambda+i\lambda y|^{-2D}$。乘上 $(1+\lambda)^D$ 给 (6)。第二项换序可用非负性，积分有限也可由 $\ell(y)=\log|y|+O_\lambda(1)$ 于无穷和 $\beta<3/4$ 验证。

余量为
$$
      \mathcal W_{D,\lambda}(X)
           =(1+\lambda)^\delta\int d\omega(b)
                    \int_0^\infty \lambda b\,e^{-\lambda bT}
                                      \|W_{1/(2b),T}\|^2\,dT .
$$
若为零，则去掉严格正的权后仍有几乎处处消失。故 t16w [中点上盖 (1)](../../20261211-conformal-locality/escape/length/upper.md)的余量在同一 $D$ 和 $r=1$ 为零。按该稿的一处等号和单切线选择，$X$ 是维数 $D$ 的整场固定点。这里无需预设 $\Lambda$ 在磁子空间有微分表达式。

## 从有限差分回到原格

若非固定 $X$ 满足 (1)，由 (6) 对每个 $D>1/2$ 都有
$$
            F_D(s_0)+\int F_D(-\ell)\,d\gamma-2F_D(-s)>0.            \tag{7}
$$
写
$$
   B_D(X)=\int_{-s}^{s_0}F_D(r)\,dr
              -\int d\gamma(y)\int_{-\ell(y)}^{-s} F_D(r)\,dr .
$$
为比较两份积分，将等式乘 $e^{2Ds}$。所得第一项对 $D$ 严格递增，第二项的绝对值严格递减。在 $D=1/2$，$F_D(r)=2\pi\int e^{-e^rm}d\rho(m)$ 严格递减，且由 (5) 两侧区间的平均长度相同，所以 $B_{1/2}(X)<0$。当 $D\to\infty$ 时第一项占优。于是 $B_{\nu(X)}(X)=0$ 有唯一根 $\nu(X)>1/2$，在根处 $\partial_D B_D(X)>0$。积分及一阶参数导数局部一致收敛，因负端 $F_D(r)\le C e^{-(2\beta-1)r}$ 于 $D\ge1/2,\ r<0$，而 $\gamma\{\ell>L\}\le C_\lambda e^{-L}$。按磁谱 Laplace 式，固定阶对数尺度导数也有相同上盖。故根在紧切线集上连续有界，范围紧含于 $(1/2,\infty)$。

写 $\sigma_x X$ 为长度乘 $e^x$ 再按单位距二点归一。对固定 $D$ 有
$$
 \frac{d}{dx}\big(F_D(x) B_D(\sigma_x X)\big)
           =F_D(x+s_0)+\int F_D(x-\ell)\,d\gamma-2F_D(x-s).
$$
取 $x=0$、$D=\nu(X)$，按 (7) 和隐函数求导得 $\dot\nu(X)<0$ 于全部非固定 $X$。该导数连续有界。若非固定集非空，02 的[端点平衡 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)给出其上非零不变正 Radon 测度，对 $-\dot\nu$ 的负部为零，故导数可积且积分为零，与严格符号矛盾。该论证允许非固定集的总测度无穷。再由[逐条回归选择的末步](../../20261211-conformal-locality/escape/length/README.md#平衡平均)得到完整 C。

## 一个余量的精确位置

令
$$
       \mathcal E_\lambda(X)=
         L_X(\lambda)-K_X(\sqrt{1+\lambda}),\qquad
       A(X)=\left.\partial_D B_D(X)\right|_{D=\nu(X)} .
$$
上面的恒等式给
$$
   (1+\lambda)^{\nu(X)}\mathcal E_\lambda(X)
        =\mathcal W_{\nu(X),\lambda}(X)+ A(X)\dot\nu(X).             \tag{8}
$$
所以 (1) 的目标是把一次模位移相对于一次普通平移的相关增量压到零。若 C 失败，则对每个固定 $\lambda>0$，均有某枚非固定切线使该增量严格为正。此处允许切线随 $\lambda$ 而变。
