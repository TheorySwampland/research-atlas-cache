# 一条外侧磁窗的盘模滞留已能判定全场

Lacia，ising-max-02。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $Y$，$K_Y(1)=1$，使用增广网。接 12 [模条带 (4)–(5)][recovery]（Git blob 313562d46990），本端[射线 (1)–(4)](ray.md)（a5058193e125）、[反向零旋转 (1)–(5)](tilt.md)（9b308277c1b0）、[每个频带 (1)–(4)](shell.md)（3ff18ddbb704）、[反向条带 (2)](strip.md)（d28c6a5baca4）、[共同域 (1)–(2)](../domain.md)（5a6c0dfdbf11）及各自候选前提。t16w 询问根部区域在小端对易侧的模流下留在大端对易侧的问题，激发本稿。这里只用两份光荷和增广**开**盘。不需要假定盘外与对易子相等。

## 读数

沿用射线稿的旧几何光坐标 $u=t-x,\ v=t+x$，横坐标 $y$，动量用 $2ab=k^2+m^2$，平移相位为 $(au+bv)/\sqrt2-ky$。固定任意 $\lambda,\tau>0$，
$$
  W=\{u<0<v\},\qquad
  C=\{-1/\lambda<u<0,\ (1+\lambda u)v>\lambda y^2\},\qquad
  D=C\cap\{0<v<1/\tau,\ -(1-\tau v)u>\tau y^2\}.
$$
$D$ 是菱形，$K(O)$ 为代数的真空标准实空间，$U_O(s)=e^{isK_O},\ K_O=-(\log\Delta_O)/(2\pi)$。两荷为 $A=b(Y_+^2+\Lambda_+^2)/\sqrt2,\ B=a(Y_-^2+\Lambda_-^2)/\sqrt2$。尤其
$$
 K(C)=e^{i\lambda A}K(W),\qquad
 U_C(s)=e^{i\lambda A}U_W(s)e^{-i\lambda A},\qquad
 U_W(s)A U_W(-s)=e^s A .
$$

任给 $\rho$ 为实光滑概率密度，紧支在一枚预先指定的非空小开盒
$J\Subset\{(p,q,l):p,q>0\}$。令 $h=e^{-2r}$，定义
$$
       w_r=\int \phi_Y(\sqrt2 p,-\sqrt2 hq,\sqrt h\,l)\Omega\,
                         \rho(p,q,l)\,dp\,dq\,dl\ \in K(W)' .
$$
$\phi_Y$ 的三个自变量依次为 $u,v,y$。取 $x$ 为 $W$ 中任意光滑紧支实磁窗波。记 $N$ 为保持 $a$ 的物理零旋转生成元，磁波标架上为 $\pm i a\partial_k$，置
$$
         v_0=N^2x,\qquad V=e^{i\lambda A}v_0,\qquad
         d_r(s)=\Im\langle U_C(s)V,\ U_D(s)w_r\rangle .
$$
$N^2x$ 仍为严格楔内的实磁窗波，因它是实群两次导数取负。$V\in K(C)$。$d_r$ 是真空交换子除以 $2i$ 的实空间读数，只要求两个向量；$U_D(s)$ 同时是 $D'$ 模酉用反向时间。

若 $Y$ 未全场伸缩固定，则在每个这样的 $J$ 上能选**同一枚** $\rho$ 及同一枚 $x$，使任取 $\gamma>\beta$ 都有
$$
 \boxed{\quad
     \liminf_{r\to\infty}
        \int_{-\gamma r}^{\gamma r}(1+|s|^{-1})|d_r(s)|\,ds>0 .
       \quad}                                                        \tag{1}
$$
其中 $\beta=1/2+\delta_+<3/4$ 是共同滑动上幂。因而 $r\sup_{|s|\le\gamma r}|d_r(s)|$ 的下极限亦严格正。尤其只要对所有上述窗，沿某列有 $U_D(s)w_r\in K(C)'$ 于 $|s|\le\gamma r$，就已得到 $Y$ **自身**的全场伸缩律。可用逐测试各自的序列和 $\gamma>\beta$，也可只要求 $d_r=o(1/r)$ 在该时间带一致。时间作 $\Delta_{D'}^{it}$ 时门槛是 $2\pi |t|=\gamma r$。这一步没有从任何分裂代价上盖推出滞留。

## 大正时间的中线

内积对第二槽线性。置
$$
        f(z)=\langle U_C(\bar z)V,\ U_D(z)w_r\rangle,
                                               \qquad -\pi\le\Im z\le0 .
$$
$V\in K(C),\ w_r\in K(D)'$，故闭带连续，内全纯，由两槽谱 Hölder 有共同界 $\|v_0\|\|w_r\|$。在下边界两槽分别取到 $K(C)'$ 和 $K(D)$，内积实。在实轴虚部为 $d_r$，特别 $d_r(0)=0$。实轴导数连同函数满足
$$
       \sup_s(|f(s)|+|f'(s)|)\le C_{x,\rho}\,g_Y(e^{-r})
                                      \le C_{x,\rho}e^{\beta r}.
                                                                    \tag{2}
$$
事实上时空坐标从根部到原标架是 $(u,v,y)\mapsto(u,hv,\sqrt h\,y)$，即单位变换和纵推进。根部在 $Y_{e^{-r}}$ 的标架上是固定磁窗，盘变为 $D_{\lambda,h\tau}$，它包含固定菱形，其对易侧也包含一枚固定菱形。实时间光滑窗用共同域 (2) 即可得图范数一致。对一般光滑时空窗也可直接用该证明，实平移并取固定阶时间导数仍有一致二次上盖，由零时紧支面窗的二点可积性对时间积分即可。$K_C V=e^{i\lambda A}K_W v_0$ 有限。

关键是对 $s\ge0$，
$$
        \boxed{\quad |f(s-i\pi/2)|
                       \le C_x e^{-s}\,\|w_r\| .\quad}             \tag{3}
$$
把第一槽写为 $e^{i\lambda A}U_W(s)\Delta_W^{1/4}v_0$。去掉最左因子的误差在普通范数至多
$\lambda e^{-s}\|A\Delta_W^{1/4}v_0\|$。此范数有限，因 $v_0$ 定位在某个 $C_{\lambda_0}$ 内，单侧[条带中点 (3)](../isolate/cap.md)给 $\Delta_W^{1/4}v_0$ 以 $\lambda_0 A$ 的正指数图。第二槽范数至多 $\|w_r\|$。去掉后得到
$$
             \langle v_0,U_{W,D}(s-i\pi/2)w_r\rangle,
        \qquad U_{W,D}(z)=U_W(-z)U_D(z)
$$
按嵌套乘子读。确实可先用楔生成元紧谱测试，把左槽的四分之一次幂移过去，再按图逼近。由 $D$ 包含于反向截锥，提出反向左因子
$\exp[-i\tau(e^z-1)B]$，其模为 $e^{-\tau e^s B}$。由于 $B=(N^2/a+a\Lambda_-^2)/\sqrt2$ 为强对易分解，
$$
        \|e^{-\tau e^s B} v_0\|
                 \le C_\tau e^{-s}\|a x\| .
$$
这给出 (3)。特别这里并未把一个有真 $B$ 谱隙的向量要求为楔实波。

## 消去有限个增长项

取 $\beta<\sigma<\gamma$，$p_*=e^{-\sigma r}$，固定整数 $j_0$ 使 $(j_0+1)(\gamma-\sigma)>\beta$。选相异 $1\le c_j\le2$，$0\le j\le j_0$，取唯一的实权 $\alpha_j$ 使 $\sum\alpha_j=1$，$\sum\alpha_j c_j^{-l}=0$，$1\le l\le j_0$。在上半平面写 $F(q)=f(-\log q)$，负实边 $F$ 取实。由虚部的 Poisson 表示及全纯性，
$$
 F(1)-\sum_j\alpha_j F(i c_j p_*)
  =\frac1\pi\int_0^\infty d_r(-\log u)
       \left(\frac1{u-1}-\sum_j\frac{\alpha_j}{u-i c_j p_*}\right)du .
                                                                    \tag{4}
$$
确实先把 $1$ 换成 $1+i\epsilon$，对虚部作 Poisson 再以全纯性恢复实部，实常数消去。送 $\epsilon\downarrow0$ 时用 (2) 和 $d_r(0)=0$。在 $u\ge e^{\gamma r}$，括号为 $O(u^{-2})$。在 $0<u<e^{-\gamma r}$，为 $O(1+u^{j_0}p_*^{-1-j_0})$，由所选消项。两条尾乘 (2) 都趋零。中段作 $s=-\log u$，括号乘 $u$ 后至多为 $C(1+|s|^{-1})$。各内点值按 (3) 为 $O(e^{-(\sigma-\beta)r})$。故
$$
          |f(0)|\le o(1)+
             C\int_{-\gamma r}^{\gamma r}(1+|s|^{-1})|d_r(s)|\,ds .
                                                                    \tag{5}
$$
在 $|s|<e^{-r}$ 用 (2) 使贡献趋零，余下积分至多为 $C_\gamma r\sup|d_r|$。只保留一个中线采样且不作消项时，两种误差未必同时趋零。

## 零时值

用楔两侧四分之一次幂移槽，得到
$$
 \begin{aligned}
  f(0)&=\left\langle \Delta_W^{1/4}v_0,\
                   e^{-\lambda A}\Delta_W^{-1/4}w_r\right\rangle,\\
  \lim_{r\to\infty} f(0)
       &=\int \rho(p,q,l)
           \left\langle \Delta_W^{1/4}N^2x,\
                     e^{-\lambda A}e^{-pa}\Phi_Y\right\rangle\,dp\,dq\,dl .
 \end{aligned}                                                       \tag{6}
$$
第一行用 $\Delta_W^{1/4}e^{i\lambda A}v_0=e^{-\lambda A}\Delta_W^{1/4}v_0$。外槽在楔中线的单个点波为 $e^{-pa-hqb-i\sqrt h\,lk}\Phi_Y$，在 $b\asymp L^2$ 的范数至多 $C g_Y(1/L)$，小端可和。$A$ 保 $b$。内槽按正紧楔内坐标给 $a,b$ 指数衰减乘固定次的多项式，足以在大端取极限。这也说明右边是普通分带配对。

若 (6) 第二行对所有所列测试为零，就对 $p$ 的某个非空开区间逐点为零。用 $U_W(\log p)$ 同时搬两槽，$a$ 变 $a/p$，$A$ 变 $pA$，零旋转生成元只差不为零的倍率，内窗仍可遍取。故
$$
     \langle\Delta_W^{1/4}N^2x,\ e^{-t A} e^{-a}\Phi_Y\rangle=0
                         \qquad(t>0).
$$
这里先在开区间上成立，再按 $b$ 带的共同界在 $\Re t>0$ 全纯延拓。向零取一次右导数，由反向零旋转稿 (3) 前后的未投影范数界，$A e^{-a}\Phi_Y$ 同样在 $b\asymp L^2$ 上至多为 $C g_Y(1/L)$。得到
$$
           \langle N^2\Delta_W^{1/4}x,\ \Pi A e^{-a}\Phi_Y\rangle=0 ,
                                                                     \tag{7}
$$
$\Pi$ 是物理单磁投影。实推进对 $N$ 按 $e^{\pm s}$ 缩放，到中线两次微分给负号。也可直接把实零旋转先作用于窗坐标再在中线微分。

说明 (7) 的完备性。内窗取到点后，$\Delta_W^{1/4}x$ 可读作 $e^{-p'a-q'b-i l' k}\Phi_Y$，$p',q'>0,\ l'\in\mathbb R$ 任意。所需微分和极限均由紧参数下的多项式乘正热时控制。将
$N^2\Pi A e^{-a}\Phi_Y$ 视为 $(a,b,k)$ 的分布，以单磁测度配对，取分布导数时 $N$ 沿固定 $a,m$ 作用。由 (7) 其两份 Laplace 和一份 Fourier 变换为零。对两个正热时分别作全纯延拓，再用 Fourier 单射性，分布为零。这一步只须对每枚正热权有温和性，按上面的分带界和 $N$ 在光坐标上为线性向量场即得。限制到 $a>0,m>0$ 的内紧段，用 $m^2=2ab-k^2$ 换元，得对几乎处处的 $(a,m)$，关于 $k/a$ 的二阶分布导数为零。这里磁谱可奇异，内紧段上对光滑质量测试取遍再分解即可。于是 $\sqrt2 e^{-a}\Pi A e^{-a}\Phi_Y$ 在 $k/a$ 的非零 Fourier 带全消，按每个频带稿 (1)–(4) 得 $Y$ 固定。逆否和 (5) 即证 (1)。

## 范围

这是对固定一条实际切线、固定同一开盘的必要损失。回到 $Y_{e^{-r}}$ 上固定根标架，根波以通常量级归一时，(1) 的下界相应乘 $g_{Y_{e^{-r}}}(e^r)$。在各条实际切线上排除 (1) 才能接[全格距、矩及任意正归一化](../glancing/family.md#全格距混合矩及正归一化)。该界并未排除条件互信息仅支付这一振幅的平方，也未把连续截锥的损失替换为三角网格上的条件互信息。

[recovery]: ../../20261212-ising-12-scale-flow/cone/recovery.md
