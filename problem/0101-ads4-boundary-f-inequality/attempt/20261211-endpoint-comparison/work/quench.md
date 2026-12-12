# 双圈间的光滑关源

目标是把[半侧模包含](inclusion.md)式 (6) 用在真实边界流的两个严格嵌套圆切和一个体内紧支方向上。这里给出一个条件转递定理。关键是把同一条边界时间带夹在两组空间切片之间。通过一张中间切口，每一次熵比较都在**同一动力学的几何区域**上完成。真实态在整张 UV 楔上可以不正规，辅助态也不必在去掉时间带时收敛。

下面使用物理的共形边界。若所需结论是在固定有限径向墙上，单纯改变该墙的耦合不会把截墙几何改成未截断 UV 楔，末节单列这一差别。

## 圆柱坐标和活动片

取 $L=1$，用全局共形圆柱的未来锥。北极在共形边界。以 $\theta$ 表示到北极的球面距离，$a=(n,q)\in S^2_+$ 表示出射方向，$|n|^2+q^2=1$。有

$$
\begin{aligned}
 z&=q\sin\theta,\qquad
 ds^2=z^{-2}(-dt^2+d\theta^2+\sin^2\theta\,d\Omega_a^2),\\
 (T,X,Z,W)&=z^{-1}(\sin t,\sin\theta\,n,\cos\theta,\cos t).
\end{aligned}
$$

原锥为 $N=\{t=\theta\}$。切口 $S_f$ 为 $t=\theta=r_f(a)=\operatorname{arccot} f(n)$。在 $N$ 上，$T=1/q$、$X=n/q$、$W=Z=f/q$。这里 $f$ 用[半侧模包含](inclusion.md)的闭圆盘记号，对应[一阶转递](transport.md)中的 $h(y)=y_0 f(n)$。区域 $A_f$ 取北极一侧，$f$ 增大时区域收缩。

设 $h,H$ 是正的几何方向，在**闭**圆盘上 $H-h>0$，且 $b\ge0$ 光滑、支集紧含于开圆盘。于是两角图 $r_H<r_h$ 在远离 $0,\pi/2$ 的带内，间隔有正下界。$b$ 是唯一要测试的体内位移。取 $\lambda(q)$ 光滑、近零为一、离开边界领圈即为零，$0\le\lambda\le1$。记

$$
 l=\lambda^2,\qquad \chi=1-l .
$$

要求 $\operatorname{supp}b$ 与 $\operatorname{supp}l$ 有正间隔。$\chi$ 是体内紧支函数。在 $\operatorname{supp}b$ 附近，后面所有比较切片在两角图之间都用原来的 $N$。

## 第一组切口

用 $\sigma=+1$ 表示小区域 $f=H$，$\sigma=-1$ 表示大区域 $f=h$。令 $j=0,1$ 表示活动片移动前后。$B_\beta$ 是保持 $W$ 不动的物理 dS 等距变换，在 $T,Z$ 上作正号 boost。对随角度改变的 $\beta$，$B_\beta S_F$ 只表示逐点给出一个新切面。此参数化不改变 $a$，因为 $(X,1)$ 不变，且

$$
 t_\beta(F)=\arctan\frac{\cosh\beta+F\sinh\beta}{F},
 \qquad
 \theta_\beta(F)=\operatorname{arccot}(F\cosh\beta+\sinh\beta).
\tag{1}
$$

特别地，$\left.\partial_\beta(t_\beta-\theta_\beta)\right|_0=1$，与 $F$ 无关。

先选足够大的固定 $A>0$，再取小的正 $\epsilon$。定义真实切口 $P$ 和 UV 辅助切口 $Q$，

$$
\begin{aligned}
 P_{\sigma,j}&=B_{\sigma\epsilon l}
  S_{f-\sigma A\epsilon\chi+j\epsilon b},\\
 Q_{\sigma,j}&=S_{\widetilde f+j\epsilon b},\qquad
 \widetilde f=f-\sigma A\epsilon .
\end{aligned}
\tag{2}
$$

两个 $\widetilde f$ 仍是正的几何方向且 $\widetilde H-\widetilde h\ge0$。在 $l=0$ 处 $P=Q$。在 $l>0$ 处 $b=0$，记 $\theta_P$ 为相应切角，$u_P=t_P-\theta_P$。由 (1) 直接得到

$$
\begin{aligned}
 u_P&=\sigma\epsilon l\,(1+O_A(\epsilon)),\\
 \theta_Q-\theta_P
 &=\sigma\epsilon l\left(\frac{A+1}{1+f^2}+O_A(\epsilon)\right).
\end{aligned}
\tag{3}
$$

除掉 $\epsilon l$ 后的系数经光滑延拓到 $l=0$，有任意固定有限阶的相同估计。靠墙的两个真实切口分别在 $N$ 的正侧、负侧。只把它们沿 $N$ 分开，会留下沿同一边界生成线的零间隔。

### 为何不用移动墙锚点的连续性

把**整个真实切口**作常数快度 $-\sigma\epsilon$ 的保墙等距变换，精确得到

$$
 B_{-\sigma\epsilon}P_{\sigma,j}
 =B_{-\sigma\epsilon\chi} S_{f+\epsilon(-\sigma A\chi+j b)} .
\tag{4}
$$

右侧是从未扰动的几何圆出发的两条**固定紧支方向**。记 $\mathcal G=\mathcal S-\mathcal Q$，其中 $\mathcal Q$ 是与体应力配对的局域视界项。差分只在活动片上取，允许共同的局域减除。若真实态及其比较约定保持上述 dS 等距变换，且原圆上对紧支的 $(\delta F,\delta\beta)$ 有线性的一阶变分，则

$$
 \mathcal G_\gamma(P_{\sigma,1})-\mathcal G_\gamma(P_{\sigma,0})
   =\epsilon\,\mathcal G'_{\gamma,f}(b,0)+o(\epsilon).
\tag{5}
$$

两条直线的一阶差消掉了共同的横移。只需这两条直线的差商给出 (5)。这不要求非圆切处导数连续，也不需要对临界球以外的非紧支墙运动求导。若只知沿 $N$ 的导数，(5) 仍要核查。另一种充分条件是将 (2) 的 $\sigma\epsilon l$ 改为 $\sigma\eta l$，其中 $0<\eta=o(\epsilon)$，并在原圆上有允许 $o(\epsilon)$ 紧支横向误差的方向导数。下文使用 $\eta=\epsilon$。

若 $\mathcal Q$ 只在零面上定义，可仅对熵用 (4)。$\Delta\mathcal Q$ 的支集在活动片上，那里始终用 $N$，单独以配对的零面变分取极限即可。无需先规定它在任意非零切面上的绝对值。

## 共同切片和中间切口

先只在包含所有边缘及活动条带的一圈固定角带上工作。它的闭包位于 $0<\theta<\pi/2$。写 $\theta_\pm=\theta_{P_{\pm,0}}$，将 $u_{P_{\sigma,0}}/(\sigma\epsilon l)$ 的光滑延拓记作 $c_\sigma(a)$。取

$$
\begin{aligned}
 D(\theta,a)&=c_+(a)
     -\frac{c_+(a)+c_-(a)}{\theta_-(a)-\theta_+(a)}
      (\theta-\theta_+(a)),\\
 g(\theta,a)&=\theta+\epsilon l(a)D(\theta,a).
\end{aligned}
$$

第一图 $\Gamma=\{t=g\}$ 穿过所有 $P_{\sigma,j}$。因 $\partial_\theta D\le-\kappa<0$ 且 $|\nabla_a l|^2\le C l$，

$$
 |\nabla g|^2=(\partial_\theta g)^2+
           \sin^{-2}\theta|\nabla_a g|^2
 \le 1-2\kappa\epsilon l+O_A(\epsilon^2 l).
\tag{6}
$$

取 $\omega(l)=\exp(1-1/l)$ 于 $l>0$，在 $l=0$ 取零。后图为 $\Gamma^+=\{t=g^+\}$，

$$
 g^+=g+\epsilon^3\omega(l).
$$

它也满足 (6)。在共形边界两图之间的时间宽度正是 $\epsilon^3$。后图上的中间切口 $R$ 定义为

$$
 \theta_{R_{\sigma,j}}=\theta_{P_{\sigma,j}}+\sigma\epsilon l,
 \qquad t_R=g^+(\theta_R,a).
\tag{7}
$$

因此 $\theta_P\le\theta_R\le\theta_Q$ 对小区域成立，大区域的次序反转。下面验证角度的顺序确是可用于 SSA 的包含。

### 从 $P$ 到 $R$

取固定光滑上升函数 $m$，在 $s\le0$ 为零、$s\ge1$ 为一。在 $l>0$ 上作图

$$
 t=g(\theta,a)+\epsilon^3\omega(l)\,
   m\!\left(\frac{\sigma(\theta-\theta_{P_{\sigma,0}})}{\epsilon l}\right).
\tag{8}
$$

在 $l=0$ 延为 $g=\theta$。因 $\omega$ 在零处平坦，每个固定 $\epsilon$ 下此图光滑，新增项的一阶梯度为 $O_A(\epsilon^2 l)$，不会破坏 (6)。图 (8) 同时经过这一侧的两个 $P$ 和两个 $R$。$\omega$ 的平坦性很有用，若在 $l\downarrow0$ 处直接把后图取为相距固定时间的图，靠近活动片时会失去类空间隔。

### 从 $R$ 到 $Q$

在 $l>0$ 处取

$$
 \mu_\sigma(a)=
  \frac{g^+(\theta_{R_{\sigma,0}},a)-\theta_{R_{\sigma,0}}}
       {\theta_{Q_{\sigma,0}}-\theta_{R_{\sigma,0}}}.
$$

分子和分母都含 $\sigma\epsilon l$。约掉后，分子趋于一，分母趋于 $(A+1)/(1+f^2)-1$。先固定大 $A$，再取足够小的 $\epsilon$，得正的光滑延拓，在所用角区间上有 $\mu_\sigma\asymp A^{-1}$ 以及 $|\nabla_a\mu_\sigma|=O(1/A)$。再乘一个固定平方截断，在 $\operatorname{supp}l$ 附近为一，在 $\operatorname{supp}b$ 附近为零，所得函数记为 $\nu_\sigma$。有 $|\nabla_a\nu_\sigma|^2\le C\nu_\sigma/A$。取

$$
 t=\theta+\nu_\sigma(a)(\theta_{Q_{\sigma,0}}(a)-\theta).
\tag{9}
$$

它穿过这一侧的两个 $R$ 和两个 $Q$。径向梯度平方为 $(1-\nu_\sigma)^2$，角向贡献至多 $C\nu_\sigma/A$，故仍是无时序图。特别地，这个估计没有把偏心圆的 $\nabla_a f$ 当成零。

### 图的全局延拓

上述各图都可以留出边缘外的缓冲角带，再平滑延拓为全局无时序图。对 (6)，在北侧将 $lD$ 接到一个较大的角向常数函数 $N-\theta$，在南侧接到一个较小的 $-N-\theta$。用只依赖 $\theta$ 的单调分割，使分割导数项对 $\partial_\theta(lD)$ 的贡献非正。过渡中角梯度平方仍由负径向导数的常数倍控制。靠极点用光滑的斜率介于零和一的函数代替 $\theta$，在南侧可于 $\pi/2$ 前把时间接到常数。对后图同时把新增量平滑接到 $\epsilon^3$，保持边界时间差。对 (8)、(9) 也可用同一构造，先在固定角带中处理所有边缘。这样 $\Gamma$ 在一个固定宽度的边界邻域满足 $|\nabla g|\le1-\kappa'\epsilon$，而所有用于比较的图都在活动区保留共同的零片。

若只读一个 $P$ 或 $R$ 的熵，可以进一步把相应图在体内做成严格类空。在包含零片的角带内加小量 $\eta\,\xi(a)^2(\theta_{\rm edge}(a)-\theta)$，其中 $\xi$ 在 $l$ 很小处为一，离开体内后为零。新增的负径向导数支配角向误差，取 $\eta$ 足够小即可。这一操作保留所读的边缘及原来的边界时间。多切口的 SSA 要在共同的无时序图上使用，仍需理论允许相应的零面比较。

## 一次关源，两次 SSA

在 $\Gamma$ 与 $\Gamma^+$ 的**边界**图之间选光滑的耦合历程。令所有耦合在 $t\le g_\partial+\epsilon^3/3$ 时等于真实流的耦合，在 $t\ge g_\partial+2\epsilon^3/3$ 时等于 UV 耦合，中间按物理理论允许的方式接合。时空依赖的耦合、诱导项和源反项都按同一动力学处理。假设这一光滑问题存在，并允许从任一 Cauchy 面传递状态。取关源前的真实态。后图的态用 UV 动力学向两个时间方向延拓，记为 $\omega_\epsilon$。

按因果性，$P$ 的熵可以在关源前读出，$R$ 的熵可以在关源后读出。在活动片以及 $\operatorname{supp}b$ 上两个切口之间的整个紧支条带，关源前后的局域态一致。事实上，该条带坐落在 $\Gamma$ 与 $\Gamma^+$ 重合的零片上，离物理边界有固定正距离。任一从它到边界的空间最短路，都要经过固定宽度上斜率至多 $1-\kappa'\epsilon$ 的带，因而与边界图的光程余量至少为常数乘 $\epsilon$，大于关源时间厚度。对每个固定 $\epsilon$，还可取足够小的时空开邻域。

记 $\Delta \mathcal G(P_\sigma)=\mathcal G(P_{\sigma,1})-\mathcal G(P_{\sigma,0})$，其余类似。对随 $j$ 增大而收缩的区域，若小区域与大区域在活动片附近一致，删去同一片时小区域的熵差不大于大区域的熵差。第一次对 (8) 用混合理论的 SSA，第二次对 (9) 用 UV 动力学中 $\omega_\epsilon$ 的 SSA。局域视界荷和配对减除在共同面片上消掉。于是

$$
\begin{aligned}
 \Delta\mathcal G_\gamma(P_+)
 &\le\Delta\mathcal G_{\omega_\epsilon}(R_+)
 \le\Delta\mathcal G_{\omega_\epsilon}(Q_+),\\
 \Delta\mathcal G_\gamma(P_-)
 &\ge\Delta\mathcal G_{\omega_\epsilon}(R_-)
 \ge\Delta\mathcal G_{\omega_\epsilon}(Q_-).
\end{aligned}
\tag{10}
$$

中间切口的作用是让每一次 SSA 都发生在真实的几何区域上。只把一个子代数同构地塞进另一个子代数，不自动给出 (10)。这里也没有把两切之间的零片当成独立的张量因子。

## 紧支混合模荷

在 UV 楔的几何与半侧模包含假设下，若 $\omega_\epsilon$ 是相应的正规态且在所用楔上相对熵有限，[半侧模包含式 (6)](inclusion.md)给

$$
 0\le \Delta D_{\omega_\epsilon}(Q_+)
           -\Delta D_{\omega_\epsilon}(Q_-).
$$

只需要下列**一个混合组合**的上界。设 $s=f(n)$ 是 $N$ 上的仿射参数，$d\nu=d^2\mathbf y/y_0$ 为横面积，$y_0=1/q$。要求

$$
\begin{aligned}
 &\Delta (D+\mathcal G)_{\omega_\epsilon}(Q_+)
       -\Delta (D+\mathcal G)_{\omega_\epsilon}(Q_-)\\
 &\qquad\le 2\pi\int d\nu\int_0^{\epsilon b}d\zeta
       \int_{\widetilde h+\zeta}^{\widetilde H+\zeta}
        \langle T_{ss}^\gamma\rangle\,ds+o(\epsilon).
\end{aligned}
\tag{11}
$$

若 UV 单侧模荷有标准仿射通量表达式，并且真空归一化与视界项一致，这一步有直接核对。对 $k_x(s)=(s-x)_+$，有

$$
 k_{\widetilde H+\delta}-k_{\widetilde H}
    -k_{\widetilde h+\delta}+k_{\widetilde h}
 =\int_0^\delta
     \mathbf1_{\widetilde h+\zeta<s<\widetilde H+\zeta}\,d\zeta .
\tag{12}
$$

所以无穷端的通量在核中精确消失。剩下的正是关源带的因果补中已匹配的活动条带。此处不能用全模生成元的线性公式直接替代单侧模荷。若有非局域加项，或非圆切的真空常数未能配对，则 (11) 仍要独立证明。

由 (5)、(10)、(11) 并令 $\epsilon\downarrow0$，得到

$$
 \mathcal G'_{\gamma,H}(b,0)-\mathcal G'_{\gamma,h}(b,0)
 \le 2\pi\int d\nu\, b\int_h^H \langle T_{ss}^\gamma\rangle\,ds .
\tag{13}
$$

右侧正是[流原函数](primitive.md)的体项一阶差。其余只依赖墙足迹的赋值对紧支方向无贡献。因此 (13) 等价于 $K_H(b)\ge K_h(b)$，即[一阶转递](transport.md)所用的体内方向。所有随 $\epsilon$ 改变的辅助态只在各自固定的正 $\epsilon$ 上使用。没有在这些态上交换极限与熵导数。

### 只用几何圆的一阶式

另可在 (2) 中把 $j\epsilon b$ 同时改为 $j\tau b$，先保持 $\epsilon$、关源过程及后态固定，让 $\tau\downarrow0$。$b$ 的支集与 $l$ 分离，所有比较图和关源方案不需要随 $\tau$ 改变。这样 (11) 只需在两个几何圆上对 $\tau$ 的一阶式，右侧除以 $\tau$ 后为

$$
 2\pi\int d\nu\, b\int_{\widetilde h}^{\widetilde H}\langle T_{ss}^\gamma\rangle\,ds.
$$

代价是最后让 $\epsilon\downarrow0$ 时，(5) 应换成真实圆附近体内紧支形变的熵率传递。它只涉及真实流，仍不要求辅助态收敛。两种极限的输入不能混用。[Faulkner 等](https://arxiv.org/pdf/1605.08072#page=16)对平直半空间的一阶分析和[Koeller 等](https://arxiv.org/pdf/1702.00412#page=5)对一般双叉视界列出的附加条件，并未直接证明本题任意 UV 辅助态的单侧混合式。

## 正规态与有限值

有限能量本身在这里不被当成所有局部 Araki 相对熵有限的定理。有一条近似路线可把有限值要求改成固定 $\epsilon$ 时局域量的传递。

设辅助态由 UV 表示中的单位向量 $\Phi$ 给出，$\Phi\in\operatorname{Dom}(1+H_{\rm g})^m$，其中 $H_{\rm g}\ge0$ 是 UV 全局时间生成元，真空为 $\Omega$。设最大楔 $M_{\widetilde h}$ 的因果补中有一个小开集 $O$，在整个短时间平移区间内仍在因果补中，并有 $\mathcal A(O)\Omega$ 稠密。则存在归一化的 $\Phi_n=X_n'\Omega$，$X_n'\in M_{\widetilde h}'$ 有界，使 $\Phi_n$ 在上述图范数中趋于 $\Phi$。

确实，先用支集趋于零的紧支光滑时间平均 $f_\delta(H_{\rm g})$，其中 $f_\delta$ 是归一化近似恒等的 Fourier 变换。它在固定 $\delta$ 时将 Hilbert 范数有界地映入图范数，且 $f_\delta(H_{\rm g})\Phi$ 在图范数中趋于 $\Phi$。再以 $X\Omega$ 逼近 $\Phi$，$X\in\mathcal A(O)$。因真空不变，$f_\delta(H_{\rm g})X\Omega$ 是时间平均后的有界对易代数元作用于真空。对角取列并归一化即可。对所有 $A\in M_{\widetilde h}$，

$$
 \|A\Phi_n\|^2\le\|X_n'\|^2\,\|A\Omega\|^2 .
$$

所以相对熵由 $\log\|X_n'\|^2$ 控制，在全部四个子区域上都有限。若 (11) 在这些有限值读出上成立，且紧支通量及 $\Delta\mathcal G(Q_\pm)$ 能在固定 $\epsilon$ 的图范数极限下传递，则可先对 $\Phi_n$ 用半侧模包含，再将所得熵上界传到 $\Phi$。不需要 $\|X_n'\|$ 一致有界。紧支通量的连续性可由相应的能量界给出。熵增量还需自己的论证，例如在[熵率估计](collar.md)的共同切割、受控生成元和积分条件下传递。

## 有限墙向无墙转递

### 双侧局域读出

这里有一个能用于不同表示的引理。以 $c$ 标记趋于无穷的物理墙。设 $\mathcal A_c,\mathcal A$ 及其对易代数具有相应的循环分离单位向量 $\xi_c,\xi$，所在 Hilbert 空间可以不同。假设极限中有两组有界算符，分别强星生成 $\mathcal A,\mathcal A'$，每个生成元有同侧的一致有界近似 $L_c$ 或 $R_c$。所有固定有限字的向量期望趋于极限，包含伴随和两侧混合字。则对两侧的局域读出，模虚次幂的矩阵元收敛。特别地，对固定有限个自伴乘积 $L_c R_c$，[无迹模矩阵元](collar.md#无迹的模矩阵元)的熵率趋于极限熵率。

证明时把字向量 $W_c\xi_c$ 视为 $W\xi$ 的对应序列。内积由假设收敛。称一列向量收敛于给定向量，若能用这些对应的有限线性组合在极限及所有充分大的 $c$ 上任意精确地逼近。左侧 Tomita 图有核心 $(L\xi,L^*\xi)$，与之实正交的图有核心 $(-R^*\xi,R\xi)$，后者用对易代数上的 Tomita 算符为前者的伴随。两侧可限于所取生成元的星代数，因为有界强星逼近在两个图范数中给所需稠密性。两类核心各有落在相应有限墙图及正交图内的对应序列。于是对任意收敛的二元向量，先以这两类核心之和逼近，再用投影范数至多为一，得图投影也保持收敛。

投影的左上块为 $(1+\Delta_c)^{-1}$。对其作多项式逼近得到有界连续函数的收敛，极限在端点零和一都没有谱原子，再作截断即可处理 $\Delta_c^{is}$。这证明模矩阵元结论。条带上一致界和解析正规族给导数结论，如[有限因子上的识别](collar.md#有限因子上的识别)。若需要积分熵差，还要有物理熵率与这些读出的识别，以及积分参数上一致可积的逼近误差。只知道一侧局域关联函数，或极限中另一侧只生成真对易代数的一个真子代数，均不满足此证明。

因此可以先在固定 $\epsilon$ 把有限墙上关源后的 $R$ 熵增量传到 UV 极限，再用 (10) 的第二次比较。也可以只在原几何圆上传递固定体内紧支的一阶形变，把无墙的 (13) 用于极限。这两个版本都需要各自的物理读出条件。

### 中间层的求和

固定体内紧支上的转递不足以直接处理[一阶转递](transport.md)中随 $c$ 扩大的测试。以下把[相切圆的角窗](collar.md)改为适合所有中间尺度的版本。选择非增 $\chi_0$，在 $[0,1/3]$ 为一，在 $[1/2,\infty)$ 为零。令 $d_j=2^jD$，$c/2<d_J\le c$。对 $r=|\mathbf y|$ 有正分解

$$
 1=\chi_0(r/D)+
 \sum_{j=0}^{J-1}\left[\chi_0(r/(2d_j))-\chi_0(r/d_j)\right]
 +1-\chi_0(r/d_J).
$$

在圆参数 $v$ 处把同一分解用于 $v r$。中间各项取 $d=d_j$，顶层取 $d=c$。对固定 $1\le v\le w$ 取快度

$$
 \beta_v=\operatorname{arcosh}d-\log v,\qquad
 p_d=\sqrt{1-d^{-2}} .
$$

沿用[墙局域化](collar.md)的重心坐标，但 $U=W/d$。原来的 $y_0=(d/v)U_v,\ r_\parallel=(d/v)J_v$，现在

$$
\begin{aligned}
 A_v&=\frac v d\cosh\beta_v,\qquad C_v=\frac v d\sinh\beta_v,\\
 U_v&=A_v x_0+C_v x_1,\qquad J_v=C_v x_0+A_v x_1,\\
 U_v-U_1&=\tfrac12(v^2-1)(1-p_d)(x_0-x_1)\ge0 .
\end{aligned}
\tag{14}
$$

最后一式在整张锥上成立，无需把 $W=d$ 当作真实墙。$J_v^2=U_v^2-v^2(1+Y^2)/d^2$ 与 $d\nu=dU_v\,dY/J_v$ 仍成立。一项的径向权写成 $\lambda(v r/d)$，在该层的单片测试即

$$
 \psi_v=U_v J_v\,\zeta(Y)
   \lambda\!\left(\sqrt{U_v^2-v^2/d^2}\right)
$$

并取同样的正分支和上端截断。中间层支在 $v r/d\in[1/3,1]$，远离真实墙。顶层在 $v r/c\ge 1/6$ 才可能有支集，直到实际活动区末端。所有层的测试在固定大小模板上有一致光滑界，$\psi_v-\psi_1=O_w(d^{-2})$。单片前因子是 $2\pi d/v^2$。由 (14) 可以用包在外面的 $U_1+t\theta(x)(x_0-x_1)$ 比较，$t=O_w(d^{-2})$，$\theta$ 在测试附近为一。

假设[熵率估计](collar.md)所需的界在各层按 $d^\gamma$ 增长，$0\le\gamma<1/2$，其余条带界至多按 $d$ 的多项式增长，并对 $c\ge d$ 一致。还假设固定补片上的局域响应系数与所需光滑界为 $O(d^\alpha)$，$\alpha<1$。压力项在中间层用

$$
 G_{c,d}(U)=d\int_{dU}^{c} P'(z)\,\frac{dz}{z}
$$

在固定的内部测试带上取同样的分布界，顶层仍按[墙运动](collar.md#原函数)消掉公共接触。则第 $d$ 层对总导数差的下界损失至多

$$
 C_w\big[d^{-1+2\gamma}(1+\log d)+d^{-1+\alpha}\big].
\tag{15}
$$

这是把单片的熵率连续模及局域响应各自乘以 $O_w(d)$ 所得。对二进层求和，界为 (15) 中 $d$ 换成 $D$ 后的常数倍，与 $c$ 无关。其他一致可求和的误差估计同样足够。

若固定 $D$ 时，真实圆的紧支一阶响应可先取 $c\to\infty$，且在 $v\in[1,w]$ 上可积分传递，则分解的第一项在极限中由 (13) 和[一阶转递式 (3)](transport.md)控制。其余各项用 (15)，最后取 $D\to\infty$。结果是

$$
 \liminf_{c\to\infty}
 \big[E_c(w)-E_c(1)-(1-1/w)E'_c(1)\big]\ge0 .
$$

这里未要求有限墙有 UV 的半侧模包含。对各层只知无速率的 $o(1)$ 单层损失，不能推出二进和趋零。

## 范围

这一方法消掉了对真实墙移位的连续性、两端整楔态的相等以及非圆切处形状导数的连续性。它保留以下物理输入。

* 真实圆上的紧支一阶比较 (5)，以及在同一动力学中对共同无时序切面的 SSA 和局域配对。
* 对每个固定 $\epsilon$ 确实能实施此光滑关源，产生所需的 UV 正规态与有限相对熵，或有上面的有限值近似和传递。若有约束、扇区或附加场，关源路径和共同切割必须保留这些数据。
* UV 紧支的混合模荷 (11) 及其与实际体应力、改进项和视界项的识别。

文中的 $\epsilon$ 是本地构造的形变参数，与原题测地定义函数的截断无关。若先把同样的几何用于有限径向墙，必须另证关源后的模型及其动量、时间切口与未截断 UV 楔的匹配，或把体内紧支比较在去墙后传回所需极限。仅靠光滑球配分函数的假设没有实现这些步骤。
