# 纯时间磁场与共同光荷的精确谱带交

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。采用[临界热磁波](heat.md)的模型、记号和候选输入，尤其 t16y [热尾与径向必要条件 (1)–(3)](../../20261211-scale-rigidity/traceprobe/radon.md)、02 [低质量累积 (1) 的证明](../../20261211-ising-c4-02-entropy/front/infrared.md#从能量读数到内部读数)。固定三维最近邻临界 Ising 的任一实际磁切线，去真空。以下构造的是交子空间的正交投影。

## 纯时间子空间

物理能量为 $E$。单磁子空间中，取普通角零且振幅只依赖 $E$ 的闭子空间
$$
 \mathcal R=\overline{\operatorname{span}}\{\psi_t:t>0\}
       = L^2((0,\infty),w(E)\,dE),\qquad
      w(E)=2\pi\rho_X([0,E]),\qquad
      \psi_t(E)=e^{-tE}.
$$
等号按磁点 $X(0)\Omega$ 为常数幅度的规范读出，由 $2\pi\,dE\,d\rho_X(M)$ 在 $0<M\le E$ 上积分以及 Laplace 唯一性。这里不把 $\mathcal R$ 等同于全部单磁角零波，后者还可独立依赖质量 $M$。由共同滑动幂，
$$
 \begin{gathered}
  w(E)\asymp K(1/E)/E,\qquad
  c u^{\delta_-}\le w(uE)/w(E)\le C u^{\delta_+}\quad(u\ge1),\\
              \delta_-=2\alpha-1>0,\qquad
                    \delta_+=2\beta-1<1/2 .
 \end{gathered}                                                     \tag{1}
$$
特别 $w$ 非减，无须假定光滑或绝对连续。

以 $P$ 为共同谱序上界，$P_\lambda=\mathbf1_{\{P\le\lambda\}}$。记
$$
       \mathcal R_r=\mathcal R\cap P_{r^2}\mathcal H,\qquad
                  \Pi_r=\operatorname{Proj}_{\mathcal R_r}
                                \quad\text{在 }\mathcal R\text{ 上}.
$$
$\mathcal A_0$ 是普通 $dE$ 与 $dh$ 间的零阶 Hankel 酉，核为 $J_0(2\sqrt{hE})$。精确结论为
$$
 \boxed{\quad
 \mathcal R_r=
   \{F\in\mathcal R\cap L^2(dE):
                       \operatorname{supp}\mathcal A_0 F\subset[0,r^2]\}.
       \quad}                                                       \tag{2}
$$
$\Pi_r$ 是无原子谱族，支撑为整个闭正半轴，记
$$
                \Pi_r=\mathbf1_{\{\widetilde Z\le r\}},
                         \qquad \widetilde P=\widetilde Z^2 .
$$
由此还可确定 $\widetilde Z$ 的单重性与速度，见[单重稿](single.md)和[精确速度稿](string.md)。没有假定 $P_{r^2}$ 保持 $\mathcal R$，也没有把 $\Pi_r$ 换成 $\mathcal R$ 对 $P_{r^2}$ 的有界压缩。

## 从交到 Hankel 带

设 $F\in\mathcal R_r$。对几乎每个 $M>0$，t16y 的必要条件给出
$$
                \operatorname{supp}\mathcal A_0[F(M+\,\cdot\,)]
                                                   \subset[0,r^2].
$$
这个变换的输入在普通二次空间中。由逆变换，每个良好 $M$ 得到在 $E>M$ 与 $F$ 一致的整函数。任两份在公共半轴几乎处处相等，故整个延拓相同。由 (1) 可取良好质量趋零，故 $F$ 本身在 $(0,\infty)$ 几乎处处由同一个整函数给出。特别零点附近有界，大端由 $w(1)>0$ 控制，故 $F\in L^2(dE)$。令 $M\downarrow0$，普通二次空间上的平移强连续即给所求支撑。

## 倒热时给出反向

对 $\Re z>0$，在 $\mathcal R$ 中取
$$
              H(z)=z^{-1}\psi_{1/z},\qquad
                         H(z)(E)=z^{-1}e^{-E/z}.
$$
对固定 $\lambda>0$，有
$$
      \|(1-P_\lambda)H(z)\|\le C_\lambda(1+|z|)^N
                            e^{-\lambda\Re z}
                                  \qquad(\Re z\ge1).                \tag{3}
$$
确实在正实轴 $z\ge1$ 上，由 t16y 热尾直接得到。在竖直线 $\Re z=1$ 上用
$\|H(z)\|^2=|z|^{-2}K(2\Re z/|z|^2)$。整个半平面上乘 $e^{\lambda z}$ 后至多指数一阶增长，故对以一为顶点的两直角域作 Phragmén–Lindelöf 即可，见[动量稿的倒热时微分](symbol.md#倒热时的导数)中相同的半盘处理。

取实轴光滑紧支 $f$，允许跨过零，且上支撑 $\lambda_0<\lambda$。记 $\check f(z)=\int_{\mathbb R} e^{zh} f(h)\,dh$。在每条 $\Re z=b\ge1$，
$$
     \mathcal A_0(f|_{h\ge0})
       =\frac1{2\pi}\int_{\mathbb R}
                       \check f(b+it) H(b+it)\,dt
                           \quad\text{在 }\mathcal R\text{ 中}.      \tag{4}
$$
因为 $\int_0^\infty e^{-zh}J_0(2\sqrt{hE})\,dh=z^{-1}e^{-E/z}$，先逐 $E$ 作标量 Fourier 反演即可。分部给
$|\check f(z)|\le C_{f,l} e^{b\lambda_0}(1+|z|)^{-l}$ 于 $b\ge1$，故右侧确在 Hilbert 范数中绝对收敛。施加 $1-P_\lambda$ 后用 (3) 令 $b\to\infty$，得该向量属于 $P_\lambda\mathcal H$。

现在设 (2) 右侧成立。在二维平面上写径向函数 $p\mapsto F(|p|^2)$。它的普通 Fourier 支在半径 $2r$ 的盘内。把该 Fourier 变换与半径 $\epsilon$ 的径向光滑紧概率窗卷积。这在频率 $p$ 上乘模至多一且逐点趋一的函数，故在 $w(E)dE$ 中强收敛。卷积后的光滑径向窗是半径平方的光滑函数，在零点各阶右导数由偶 Taylor 展开给出。用于 (4) 时可按任意所需有限阶光滑延到负半轴并加紧截断，式 (4) 的分部只用一份固定的充分高阶数。卷积后的向量遂属于全部 $\lambda>(r+\epsilon/2)^2$ 的共同谱带。送 $\epsilon\downarrow0$ 得 (2)。

## 连续谱族与评价

$\mathcal R_r$ 随 $r$ 递增、从右连续。对 $0<c<1$，$F\in\mathcal R_r$ 蕴含 $F(cE)\in\mathcal R_{\sqrt c r}$，用普通 Hankel 缩放。由 (1)，$c\uparrow1$ 时这些缩放在 $\mathcal R$ 中强趋恒等，先对正紧支连续函数验证再用共同有界性。故正端也左连续。在零端的交为零，由 (2) 显然。所有 $\mathcal R_r$ 的并稠密，因二维径向光滑紧 Fourier 窗在该加权空间稠密。具体可先取 $F(E)$ 光滑正紧支，再将 $F(|p|^2)$ 的 Schwartz 变换乘径向紧截断，撤截断在 Schwartz 图中成立，(1) 足以保证加权收敛。任一两半径之间可取支于相应开环带的非零光滑径向窗，故没有谱隙。

对任意固定 $R>0$，
$$
       \|F\|_{L^2(dE)}\le C_R\|F\|_{\mathcal R}
                       \qquad(F\in\mathcal R_R).                    \tag{5}
$$
事实上 $\sup_{E\ge0}|F(E)|\le R\|F\|_{L^2(dE)}$，在 $[0,\epsilon]$ 积平方可吸收到左侧，余下用 $w(\epsilon)>0$。所以每个 $z$ 处的整函数评价在此带连续。对实 $z>0$，记 $v_{z,R}\in\mathcal R_R$ 为 $F\mapsto F(-z)$ 的 Riesz 向量，内积右线性。对 $r<R$ 有 $\Pi_r v_{z,R}=v_{z,r}$。

## 负能量点的精确数量级

任一 $0<r_0<r_1<\infty$，对 $r\in[r_0,r_1],\ z\to+\infty$，有
$$
 \boxed{\quad
      N_z(r):=\|v_{z,r}\|^2
                   \asymp \frac{\exp(4r\sqrt z)}{z\,w(z)} .
       \quad}                                                       \tag{6}
$$
所有比较常数在给定正紧段上一致。区别于一般的整函数指数型，这里在比较两个正半径时不损失 $z$ 的任意幂。

在未加权的 Hankel 带内，评价核是实函数
$$
 \begin{split}
  K_{r,z}(E)&=\int_0^{r^2} I_0(2\sqrt{hz})J_0(2\sqrt{hE})\,dh\\
    &=\frac{r}{z+E}\left[
      \sqrt z\, I_1(2r\sqrt z)J_0(2r\sqrt E)
       +\sqrt E\, J_1(2r\sqrt E)I_0(2r\sqrt z)\right].
 \end{split}                                                        \tag{7}
$$
次式由对 $r$ 微分及零端值可核。用 $I_0(t)\asymp e^t/\sqrt{1+t}$，$|I_1(t)|\le I_0(t)$，$|J_i(t)|\le C(1+t)^{-1/2}$ 于 $i=0,1$。前两式由圆周积分和 $\cos\theta\le1-c\theta^2$ 于 $|\theta|\le\pi$ 即得。后式在 $t\ge1$ 先去掉相位驻点附近长度 $t^{-1/2}$ 的区间，余下按 $\sin\theta$ 分部一次，边项和分母导数均给 $O(t^{-1/2})$。于是
$$
 \begin{aligned}
  \int_0^\infty |K_{r,z}(E)|^2\,dE
   &=\int_0^{r^2} I_0(2\sqrt{hz})^2dh
                  \asymp e^{4r\sqrt z}/z,\\
  |K_{r,z}(E)|^2
   &\le C\frac{e^{4r\sqrt z}}{\sqrt z\sqrt{1+E}(z+E)} .
 \end{aligned}
$$
第一行可令 $u=\sqrt h$，上下盖均由末端长 $O(1/\sqrt z)$ 的指数积分得到。第二行给
$$
     \int|K_{r,z}|^2 w(E)^{\pm1}dE
                         \le C\frac{e^{4r\sqrt z}}{z} w(z)^{\pm1}.
$$
具体令 $E=zt$，剩余积分由
$\int_0^\infty t^{-1/2}(1+t)^{-1}\max(t^{\delta_+},t^{-\delta_+})dt$
支付，正是 $\delta_+<1/2$。用逆权上盖和 Cauchy 给 (6) 的上侧。下侧以 $K_{r,z}$ 自身作测试，它属于加权带，且 $K_{r,z}(-z)=\int |K_{r,z}|^2\,dE$。正权上盖遂给 (6) 的下侧。
