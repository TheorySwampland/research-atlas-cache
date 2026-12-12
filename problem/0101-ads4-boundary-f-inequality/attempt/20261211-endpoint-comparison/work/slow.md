# 传播体诱导的有限距离边界流

针对[题设](../../../problem.md)中有传播体的情形，这里给出一条条件性的首阶比较。连续边界角可以改变球振幅。例如带轴异常的费米子，旋转角度可能与规范场接触项相关。若规范场是动力学变量，不能只对相位取模或独立平移 Chern–Simons 系数。以下局部计算给出可检验的首阶限制，适用于边界没有独立守恒应力张量的情形。

设 $\eta$ 是无量纲体参数，$\eta=0$ 时有一族共形边界 $B(u)$。每一条要比较的边界轨迹上，$\eta>0$ **始终固定**。只在比较不同数据的渐近展开时对 $\eta$ 求导。假设

* 共形族的真实切向变分为 $\delta u^{i}\int d^{3}x\,O_{i}$，$O_{i}$ 是维三厄米标量初级场，$\langle O_{i}(x)O_{j}(0)\rangle=G_{ij}(u)/|x|^{6}$。去掉冗余方向后 $G$ 正定。
* 体作用的一阶变分为 $\eta\int\sqrt{g}\,\Phi$，$\Phi$ 含适当的 $L$ 次幂，在体内的重整化与 $u$ 无关。以下取实插入。端点相对有限部允许在共同调节下求参数导数，先取 $a\downarrow 0$ 的局部重整化，再取 $\epsilon\downarrow 0$ 的有限部。要求这一导数由体插入、边界共形算符插入及题设允许的局部减除给出，没有额外的有限领圈响应或全局扇区跳变。这是参数变分的附加条件，单独的端点存在性不保证它。
* 已处理所有横向诱导耦合，在尺度本征基中，切向维三项给出全部首阶慢流。初始严格相关方向和两端存在性需在 $\eta>0$ 时另行核验。

在平直代表上写 $a(u)=\langle\Phi\rangle_{B(u)}$。用

\[
  \Phi(z,x)=a(u)\mathbf{1}+\cdots+z^{3}b^{j}(u)O_{j}(x)+\cdots
\]

固定体边界展开系数。AdS 等距群和上式固定混合关联函数。体插入在 $z>0$，与边界变分无碰撞。于是

\[
\begin{aligned}
 \partial_{i}a
  &=-\int_{\mathbb{R}^{3}}d^{3}x\,\langle\Phi(z,0)O_{i}(x)\rangle_{\mathrm{c}}\\
  &=-G_{ij}b^{j}\int_{\mathbb{R}^{3}}d^{3}x\,
              \frac{z^{3}}{(z^{2}+|x|^{2})^{3}}
   =-\frac{\pi^{2}}{4}G_{ij}b^{j}.
\end{aligned}
\]

另一方面，积分 $\epsilon<z<1/\mu$ 的维三项产生 $\eta L^{4}b^{i}\log(1/(\mu\epsilon))\int O_{i}$。在固定裸数据下，$\beta^{i}=\mu\,du^{i}/d\mu=\eta v^{i}+o(\eta)$，其中 $v^{i}=-L^{4}b^{i}$。这是边界处对数项的系数，低维项的幂发散要先用临界面调谐处理。类似的二维体诱导计算见 [Fredenhagen–Gaberdiel–Keller，式 (2.12)](https://arxiv.org/pdf/hep-th/0609034#page=5)。

在 $\eta=0$ 时，$\partial_{i}F$ 由球上初级场的一点函数给出，实部为零。两端若在同一连通族内且沿途归一化保持，零阶差为零。端点对 $\eta$ 的一阶导数也没有来自边界非恒等初级场的一点贡献。纯几何边界减除只有 $\epsilon^{-3+2k}$ 的幂次，公共体减除在两端相消。用题设的测地截断，

\[
  \operatorname{FP}\operatorname{Vol}(H^{4}_{L})
  =2\pi^{2}L^{4}\operatorname{FP}
    \int_{\epsilon}^{2}\frac{(1-z^{2}/4)^{3}}{z^{4}}\,dz
  =\frac{4\pi^{2}L^{4}}{3}.
\]

因此令 $f(u)=4\pi^{2}L^{4}a(u)/3$，有 $\Delta F=\eta[f(u_{\mathrm{UV}})-f(u_{\mathrm{IR}})]+o(\eta)$，其中 $u_{\mathrm{UV}},u_{\mathrm{IR}}$ 是两端在 $\eta\downarrow 0$ 时的极限坐标。非端点处只用这个定义，不需要给非临界球自由能选一个单调方案。两种响应合起来给出

\[
  \boxed{\partial_{i} f=\frac{\pi^{4}}{3}G_{ij}v^{j}.}
\]

若两端在 $\eta\downarrow 0$ 时趋于一条非平凡轨线的两端，轨线按 $s=\eta\log(\mu_{0}/\mu)$ 参数化且满足 $du^{i}/ds=-v^{i}$，则

\[
  \Delta F=\eta\,\frac{\pi^{4}}{3}
          \int_{-\infty}^{\infty}G_{ij}v^{i}v^{j}\,ds+o(\eta).
\]

右边的积分由首阶轨线两端的 $f$ 值之差确定，不需要将高阶误差在无限 RG 时间上逐项积分。$u$ 的位移可以是有限角度。若 $v$ 沿整个方向消失、流离开这族边界、参数导数有非局域跳变或轴旋转实际改变了固定的体数据，这个结论不能用于判号。

## 首次非零项较晚出现的情形

有一个逐阶版本。设 $\beta^{i}=\eta^{n}v^{i}+O(\eta^{n+1})$，$n\geq 2$。额外要求调好的整族边界 $B(u,\eta)$ 在模 $\eta^{n}$ 意义下满足共形 Ward 恒等式、物理切向初级场条件和尺度本征分解，且真实端点到此阶都由这族边界给出。体作用的导数 $\Phi_{\eta}$ 要有正则的参数展开。下述结论只关于形式系数，除非已控制余项。

在模 $\eta^{n}$ 的族上做独立的无穷小体变分 $d\eta$。这里对 $\beta$ 求导须先在完整展开上做，再截断。具体地，记边界耦合嵌入为 $q(u,\eta)$，完整边界向量场为 $\mathcal{B}(q,\eta)$，令 $P$ 为切向投影坐标映射，$P\,\partial_{u}q=1$。假定 $\mathcal{B}(q(u,\eta),\eta)=O(\eta^{n})$，$\beta=P\mathcal{B}$。链式法则给

\[
 \frac{d\beta}{d\eta}
 =P(\partial_{\eta}\mathcal{B})_{q}
   +P(D_{q}\mathcal{B})\,\partial_{\eta}q
   +\frac{dP}{d\eta}\mathcal{B}.
\]

第二项在截断内为零，因为切向是线性化 $\beta$ 的零方向，且其在物理尺度本征基中对两点内积自伴。第三项在截断阶外。第一项由同一无穷小体插入的对数项决定，故 $\Phi_{\eta}$ 的维三切向展开系数 $b_{\eta}^{i}$ 满足

\[
  -L^{4}b_{\eta}^{i}=\partial_{\eta}\beta^{i}
   =n\eta^{n-1}v^{i}\pmod{\eta^{n}} .
\]

对 $\Phi_{\eta}$ 的混合两点函数逐阶用上述积分，得

\[
 \partial_{i}\left(\frac{4\pi^{2}L^{4}}{3}\langle\Phi_{\eta}\rangle\right)
  = n\eta^{n-1}\frac{\pi^{4}}{3}G_{ij}(u,0)v^{j}
    \pmod{\eta^{n}} .
\]

故较低阶的体一点函数与 $u$ 无关。在两条真实端点分支上先取自由能的参数导数、相减再从零积分，$n$ 的因子消去。因此在同样的轨线假设下，端点差公式中 $\eta$ 换成 $\eta^{n}$，慢时间也换成 $s=\eta^{n}\log(\mu_{0}/\mu)$。只知道某个算符的反常维数迟至第 $n$ 阶才出现，不能保证整族满足上述逐阶条件。

## 旋量检验

单个自由四分量 Dirac 场取欧氏算符 $\gamma\cdot\nabla+m$ 和 $\eta=mL\in(0,1/2)$，不耦合动力学规范场。定义 $P_{\pm}=(1\pm\gamma^{z})/2$。两项渐近系数 $\chi_{\pm}$ 的幂分别为 $3/2\mp\eta$。取混合条件 $\chi_{-}=i\kappa\gamma^{5}\chi_{+}$，$\kappa>0$。边界双线性算符维数 $3-2\eta<3$，$\tan(\theta/2)=\kappa\mu^{-2\eta}$ 给出 $\beta_{\theta}=-2\eta\sin\theta$，从交替的 $\theta=0$ 流向标准的 $\theta=\pi$，与 [Laia–Tong，第 3.1 节，式 (3.6)–(3.7)](https://arxiv.org/pdf/1108.2216#page=11) 的零动量参数化一致。

在 $\eta=0$，边界条件由 $e^{i\theta\gamma^{5}/2}$ 旋转。取平直半空间传播子 $S_{0}(x)=\gamma\cdot x/(2\pi^{2}|x|^{4})$。$\theta=0$ 时加上镜像项 $-S_{0}(x-\bar y)\gamma^{z}$，满足 $P_{-}\Psi=0$。镜像项在重合点为 $-\mathbf{1}/(16\pi^{2}z^{3})$。取负迹、恢复共形因子并旋转两端，得

\[
  \langle\bar\Psi\Psi\rangle_{\theta}
   =\frac{\cos\theta}{4\pi^{2}L^{3}}
   \quad\text{模与角度无关的体减除},\qquad
  f(\theta)=\frac{\cos\theta}{3}+\mathrm{const}
\]

其中 $\Phi=\bar\Psi\Psi/L$。同一镜像传播子给出 $\langle\chi_{+}(x)\bar\chi_{+}(0)\rangle=\gamma\cdot x\,P_{-}/(\pi^{2}|x|^{4})$。无质量轴旋转的边界生成元为法向轴流的一半，即在零角处为 $\pm i\bar\chi_{+}\gamma^{5}\chi_{+}/2$，符号由法向约定决定。Wick 收缩给 $G_{\theta\theta}=1/(2\pi^{4})$，旋转后不变。因此 $\partial_{\theta} f=-\sin\theta/3$ 正好等于 $\pi^{4}G_{\theta\theta}v^{\theta}/3$。独立的旋量行列式 [Giombi–Helfenberger–Khanchandani，式 (2.23)](https://arxiv.org/pdf/2110.04268#page=12) 在四维给出

\[
   \Delta F=\frac{2}{3}\int_{0}^{\eta}du\,
       \cos(\pi u)\Gamma(2+u)\Gamma(2-u)
      =\frac{2\eta}{3}+O(\eta^{3})>0 .
\]

检验涉及有限角度的整个流。这个无规范场例子没有检验含动力学轴异常系统的额外端点条件。
