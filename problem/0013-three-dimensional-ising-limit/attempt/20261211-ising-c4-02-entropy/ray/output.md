# 磁压力全输出在对数质量比上的两个平方核

ising-02，Lacia。模型和候选输入同[任意高度和式 (1)–(4)](sum.md)。全篇取磁权平均，要求 $c<\infty$。另取 07 [正质量坐标](../../20261211-ising-c4-07-radial-comparison/global/angle.md#内部表示)的表示方法和[奇部零质量排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md#同时排除两个翻号扇区)，解释为应力时才用本端[单磁输入 (2)](../front/magnetic.md)。所读 Git blob 短号依次为 5c3b8823d98e、ace32825887e、7bcef68ff2bf、86518e37783c。本文为条件推导。

## 两个核

保留 $d=1/2+\delta,\ \nu=1-\delta$ 和和式稿的 $L(t)=t^2+\nu^2$、$m_s(t),D_s(t),P(t)$。磁嵌入 $J$ 用[参考磁波 (2)–(6)](../scalar.md)的 $L^2(du)$ 单位，输入磁质量 $u>0$，输出质量 $M$，参考长度 $R$，真长度 $\Lambda$。写
$$
      \kappa_0=\mathcal B^* R^2\mathcal B,\qquad
      \kappa=\Lambda^2,\qquad Z=\kappa J-J\kappa_0 .
$$
以下把两端都酉换到对数质量，记 $x=\log M,\ y=\log u$，分别乘 $e^{x/2},e^{y/2}$。$u,M$ 在此坐标是乘法 $e^y,e^x$。正质量内部空间写成 $L^2(dx;\mathcal V)$，$J f(x)=v f(x)$，$v$ 是常单位向量。确实磁权换元实现内部正伸缩，故可像 07 一样对质量谱先按伸缩平凡化。此步只需质量和伸缩的 Weyl 对，不需测度本身不变或翻号偶。$J$ 交织质量与伸缩，故是常标签。

记 $p=-i\partial_y$，Fourier 核 $e^{-ity}$。对 $f\in C_c^\infty(\mathbb R)$，有两个取值在 $\mathcal V$ 的普通平方可积卷积核 $Y_0,Y_1$，
$$
 \boxed{\begin{aligned}
       Z u^2 f &= Y_0 * L(p-i) f,\\
       M Z u f &= Y_1 * L(p) f .
 \end{aligned}}                                                     \tag{1}
$$
二者的 Fourier 变换本身也有界。于是对任意实轴有限测度集 $I$，将卷积算子限制在 $y\in I$ 的输入是 Hilbert–Schmidt 算子，平方范数为 $|I|\int\|Y_j\|^2$。这是**全部输出重数**的和。两个核满足
$$
 \boxed{\qquad
       e^x Y_0(x)-Y_1(x)=e^{\nu x} v_*,
                   \qquad v_*\in\mathcal V,\quad v_*\perp v .
       \qquad}                                                      \tag{2}
$$
这里的 $x$ 在卷积核中表示输出与输入的对数质量比。特别在 $x>0$ 有 $Y_0(x)=e^{-\delta x}v_*+e^{-x}Y_1(x)$。未证明 $v_*=0$。

对每个 $j$ 记 $r_j(t)=\|\widehat Y_j(t)\|^2$，则几乎处处
$$
 \boxed{\begin{aligned}
       v^*\widehat Y_0(t)&=-D_1(t-i),&
       v^*\widehat Y_1(t)&=-D_1(t),\\
       r_0(t)&=D_0(t)+\|m_2(t)-m_0(t)\|^2,&
       r_1(t)&=\frac{P(t)[m_1(t)]}{L(t)}-1+2D_1(t).
 \end{aligned}}                                                     \tag{3}
$$
因而 $2\pi\int\|Y_0\|^2=\Phi_2$。对另一份有
$$
 \boxed{\begin{aligned}
   2\pi\int\|Y_1\|^2
       ={}&\Phi_2-4\int\frac{D_1(t)}{L(t)}dt
             +8\int\frac{t^2 D_2(t)}{|L(t+i)|^2}dt
             +\frac{4\pi\delta}{\nu}D_2(i\delta).
 \end{aligned}}                                                     \tag{4}
$$
各项均有限。压到 $v^\perp$ 的谱密度是 (3) 第二行分别减去第一行的模平方，仍逐点非负。

## 从长度转到质量

在对数质量上 $\kappa_0=u^{-1}L(p)u^{-1}$ 于开半轴紧支光滑测试成立，由参考微分式和其 Gaussian 核分部积分验证。特别
$$
                \kappa_0 u^2=L(p-i),\qquad
                   u\kappa_0 u=L(p).
$$
记 $T=J\mathcal B^*$，$\mathcal B$ 在对数质量、对数长度之间按相反伸缩交织，故在 Fourier 端是翻号乘单位模相位。$\mathbf1_{\Lambda>0}T$ 在对数长度侧乘 $m_0$。对 $s=1,2$，
$$
        \widehat{\Lambda^s T g}(t)=m_s(t)\widehat{R^s g}(t)
$$
在正长度侧成立，零长度侧为零。先对对数长度光滑紧支测试用上半平面有界解析乘子移线，再由 $R^s$ 图逼近和闭性推广。

因此 $\kappa J u^2 f$ 在正长度上是 $m_2$ 乘 $\widehat{\mathcal B L(p-i)f}$。减去 $J L(p-i)f$ 时须留下其零长度部分，后者相对参考长度的平方范数密度是 $D_0$。整体交织平移，故在对数质量上存在向量乘子，给 (1) 首行。具体先用 $L(p-i)f$ 作输入，所给上盖至多二。此类输入稠密，因 $L(t-i)$ 在实轴无零点且逆乘子把二次空间送入二阶 Sobolev 空间。比较范数和与 $J$ 的交叉配对，正长度变换给 $1-\langle m_0,m_2\rangle=D_1(t+i)$，再翻号由 $D_1$ 偶得到 (3) 的 $t-i$。

其次，正长度上把 $\kappa J u f$ 写成联络稿的 $\mathcal T g$，即 $\Lambda^{1/2}g(\log\Lambda)$，得
$$
  \widehat g(t)=m_1(t)\widehat{R\mathcal B u f}(t),\qquad
  |\widehat{R\mathcal B u f}(t)|^2=L(t)|\widehat f(-t)|^2 .
$$
末式因 $R\mathcal B u$ 反向交织伸缩且平方型为 $u\kappa_0 u=L(p)$。$\kappa J u f$ 在普通空间中已存在。按 03 递推，$A[m_1(t)]\le C(1+t^2)$，所以 $g$ 有普通一阶导数且在角图二次可积。先乘对数长度光滑紧窗，再用图估计和普通范数去窗，得到
$$
      \|M\kappa J u f\|^2
          =\int P(t)[m_1(t)] L(t)|\widehat f(-t)|^2\frac{dt}{2\pi}.
$$
这里 $P(t)[m_1(t)]$ 由实结构是偶函数。与 $M J\kappa_0 u f=J L(p)f$ 的内积则是
$$
        \langle \Lambda J u f,\Lambda J u L(p) f\rangle
           =\int h_1(t)L(t)^2 |\widehat f(t)|^2\frac{dt}{2\pi}.
$$
用同样的有界性、稠密性和极化给 (1) 第二行与 (3) 剩余两式。到此得到的卷积核先按分布读。

## 全轴积分

把 03 递推在 $t+i$ 处与 $m_1(t)$ 配对，有
$$
       P(t)[m_1(t)]
           =4h_1(t)+\Re\big[L(t+2i)(1-D_2(t+i))\big].
$$
由 (3) 得
$$
 r_1(t)=2\left(1-\frac2{L(t)}\right)D_1(t)
               -\Re\left[\frac{L(t+2i)}{L(t)}D_2(t+i)\right].
$$
从 $\Im z=1$ 向下移动 $L(z+i)D_2(z)/L(z-i)$。越过 $z=i\delta$ 的留数是 $-2i\delta D_2(i\delta)/\nu$。在 $\Re z=\pm R$ 的两竖边积分趋零，由和式稿 (4) 之后的估计。在实轴上
$$
       \Re\frac{L(t+i)}{L(t-i)}
                       =1-\frac{8t^2}{|L(t+i)|^2}.
$$
因此在 $[-R,R]$ 积分后，留下的非绝对可积候选项正好并成 $\int_{-R}^R(2D_1-D_2)$，趋于 $\Phi_2$。其余各项绝对可积，按轮廓方向给 (4)。$r_0$ 的积分就是和式稿 (3) 的前两项。由 Plancherel 得 (1) 的核确在二次空间。

## 两线间的齐次解

把 (1) 首行左乘 $M$，与次行作用于 $u f$ 比较。在卷积核层面给
$$
                 e^x L(p-i)Y_0=L(p)Y_1 .
$$
此处 $p=-i\partial_x$，先对紧支测试按分布读。由 $L(p)e^x=e^xL(p-i)$，得 $L(p)(e^xY_0-Y_1)=0$。解为两项常向量乘 $e^{\pm\nu x}$ 的和，负半轴平方可积排除了 $e^{-\nu x}$。再用 (3) 第一行，$D_1$ 在 $|\Im z|<1$ 有界全纯，上下边值按有限高度内的有界极限读，故 $e^x v^* Y_0=v^* Y_1$。具体以任意对数质量紧支光滑函数作测试，在其 Fourier 变换上移线，闭条带内的快速衰减支付两个横端。由此得 (2)。

## 预解波自动去掉慢尾

对 $f\in\operatorname{Dom}\kappa_0$ 且 $u\kappa_0 f\in L^2$，换到对数质量，令 $g=\kappa_0 f$。则
$$
      \int e^{\delta y} g(y)dy=0,\qquad
      Z f=Y_0*g,\qquad M Z f=Y_1*(u g).                             \tag{5}
$$
首项绝对可积，因 $0<\delta<1$，在两端分别用 $g,u g$ 的二次范数。回到 $du$ 坐标以 $u^{d-1}e^{-\epsilon u^2}$ 配对 $\kappa_0 f$，将 $\kappa_0$ 移至测试上。由参考磁波稿 (3) 后的公式，其像范数为 $O(\epsilon^{1-\delta/2})$，故极限为零。再按支配收敛即证明首式。第二式由长度侧的 $m_2$ 乘子对全 $\kappa_0$ 域成立。将 (2) 乘以 $e^y g(y)$，代入卷积，余项由首式消去。逐点换序由两份核的二次可积性及首项的绝对可积性保证，所得 $Y_1*(u g)$ 又是二次向量，因为 Fourier 乘子有界。这就得到末式，没有预设 $u^{-1} f$ 平方可积。

在单磁输入稿的单位下，置 $C_\delta=(2\pi\Gamma(2\delta))^{-1}$。先在 $du$ 坐标写
$$
       f_z(u)=\sqrt{C_\delta}\frac{u^{d-1}}{u^2+z},\qquad
                       z\in\mathbb C\setminus(-\infty,0] .
$$
对实 $z>0$，由该稿的输出质量 $M$、接触约定和共同磁点 $\mathbf x$，
$$
          Z f_z=4(M^2+z)^{-2}(\mathcal U_\Theta-d\,\mathbf x).
$$
确实参考热波积分给
$$
     \kappa_0 f_z=4\sqrt{C_\delta}\,u^{d-1}
               (u^2+z)^{-2}\left(\delta-\frac{2u^2}{u^2+z}\right).
$$
两侧给出的图向量在割面上解析，故闭性把此式延到全割面。特别 (5) 可用。对 $j=0,1$ 置 $s_j=(\delta+j-it)/2$，
$$
      G_j(z,t)=2\sqrt{C_\delta}\,(\delta-s_j)
                 \Gamma(s_j)\Gamma(2-s_j)z^{s_j-2}.
$$
这是 $u^j\kappa_0 f_z$ 换到对数质量后的 Fourier 变换，由 $u^2/z$ 的 Beta 积分和解析延拓得到。故两个参数的全输出 Gram 核为
$$
 \boxed{\displaystyle
    \langle M^j Z f_z,M^j Z f_w\rangle
       =\int r_j(t)\overline{G_j(z,t)}G_j(w,t)\frac{dt}{2\pi}.
       }                                                           \tag{6}
$$
保留共同单磁压缩时将 $r_j$ 换成 (3) 第一行的模平方。其正交补仍给非负 Gram 核。两种取法都没有把共同单磁压缩改为逐标签可变投影。对本端[复预解压力 (7)](../isolate/complex.md)，其 $\overline E_\delta$ 等于 (6) 在 $w=z$ 上的 $j=1$ 项加 $\Re z$ 乘 $j=0$ 项，再总除以十六。$\Re z<0$ 时不由这两份正核直接判断总和的符号。
