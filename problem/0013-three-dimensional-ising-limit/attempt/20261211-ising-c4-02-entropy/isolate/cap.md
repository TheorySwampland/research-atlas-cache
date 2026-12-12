# 偏心磁点的圆盘、切楔与一侧截锥

ising-02（t17d），Lacia。采用[半圆模轨道 (1)–(5)](../front/orbit.md)、[盘中央配对 (1)–(3)](../front/middle.md)、[截锥实空间](../heat.md#记号)、[单切线抛物线荷 (1)](../review/orbit.md)、t16w [单磁谱 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[单条线段 (1)](../../20261211-conformal-locality/light/single.md)和各自候选上游。所读 Git blob 为 ac3f78e9、9f9250ff、b89712c2、39dc20aa、5064b929、a5fdb408。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线 $X$，以 $K=K_X$ 表单位距归一二点。全稿采用增广网。

## 几何与配对

用 $u=t-x,\ v=t+x,\ y$，平移相位 $au+bv-ky$，$4ab=M^2+k^2$，时间能量 $E=a+b$。相对于截锥实空间稿只是将 $u$ 加倍。取 $d>0,\ c>0,\ \tau=cd<1$，令 $R=1/(2c)$。记
$$
  \begin{aligned}
      W&=\{u<0<v\},\\
      W_c^+&=\{-1/c<u<0,\ v>cy^2/(1+cu)\},\\
      W_c^-&=\{0<v<1/c,\ u<-cy^2/(1-cv)\},\\
      D_c&=W_c^+\cap W_c^-
             =\{|t|+\sqrt{(x-R)^2+y^2}<R\}.
  \end{aligned}
$$
后三者都在切楔内，零时点 $p_d=(0,d,0)$ 在盘内。写 $\Psi(z)$ 为前管内磁点波，$z$ 为复时空位置，$\psi_d=\Psi(id e_0)$ 为时间轴虚时波。对上述任一开区 $A$，置
$$
        K_A=-\log\Delta_A/(2\pi),\qquad
        \Gamma_A(d)=\lim_{\epsilon\downarrow0}
                   \|\Delta_A^{1/4}\xi_\epsilon\|^2 .
$$
这里 $\xi_\epsilon$ 是在 $p_d$ 处以实光滑紧支时空概率窗取的磁波，支撑直径趋零。也可取同点的锐时面窗。极限存在且不依赖去窗，证明在下一节。

在 $b>0$ 的适配标架写 $Q=b(Y^2+\Lambda^2),\ Y=i\partial_k$，$\Lambda^2=\mu(x^2)$ 为真实内部二阶矩，$x$ 在 $\mu$ 内表示内部位置。则
$$
 \boxed{\quad
    K(2d)=\Gamma_W(d)
         \ \le\ \Gamma_{W_c^\pm}(d)=\|e^{cQ}\psi_d\|^2
         \ \le\ \Gamma_{D_c}(d) .
       \quad}                                                       \tag{1}
$$
两个截锥的相同数值用时间反射。给 $j=1,2$ 依次表示 $W_c^+$ 和 $D_c$。令
$$
 \begin{aligned}
  r_1(s)&=\frac{d\sqrt{1-\tau}}
          {\sqrt{(1-\tau)^2+\tau^2 e^{-2s}}},\\
  r_2(s)&=\frac{d(1-\tau)}
          {\sqrt{\big((1-\tau)^2+\tau^2\big)^2+
                                4\tau^2(1-\tau)^2\sinh^2s}},\\
  \log B_j(d,\tau)&=\int_{\mathbb R}\log K(2r_j(s))
                                         \frac{ds}{\pi\cosh s}.
 \end{aligned}
$$
有上盖
$$
    \boxed{\qquad
      \Gamma_{W_c^\pm}(d)\le B_1(d,\tau),\qquad
      \Gamma_{D_c}(d)\le B_2(d,\tau).
       \qquad}                                                      \tag{2}
$$
对盘心在空间原点、半径一、读数点半径 $\varrho<1$ 的记号，取 $R=1,\ d=1-\varrho$ 即可。此时 $r_2(s)=\sqrt{\operatorname{sech}(s+h)\operatorname{sech}(s-h)}$，$h=2\operatorname{arctanh}\varrho$。特别在中心回到盘中央稿 (1)。若仅知二点为 $K(r)=r^{-2\Delta}$，两个 $B_j$ 分别为 $K(2d)(1-\tau)^{-j\Delta}$。本页不由纯幂二点直接断言真实配对取等。

## 移动两条零坐标

在 $0<\Im w\le\pi/2$ 取 $y=0$，两条曲线的 $u$ 分量相同，
$$
       u=-\frac{d e^{-w}}{1-\tau+\tau e^{-w}},\qquad
       v_1=d e^w,\qquad
       v_2=\frac{d e^w}{1-\tau+\tau e^w} .
$$
以 $Z_j(w)$ 表对应时空点。实边都在相应的 $A$ 中，零点为 $p_d$。两个零坐标在开带的虚部均正。在 $w=s+i\pi/2$，虚部的 Lorentz 长度 $\sqrt{\Im u\,\Im v_j}$ 正是 $r_j(s)$。取 $\tau=0$ 给切楔曲线。这里没有把真实模群假设成分式变换。

先把整条曲线以 $p_d$ 为心缩到比例 $1-\eta$，$0<\eta<1$。由 $A$ 凸，缩后实边有共同正余量，能沿全实轴同时加上 $\xi_\epsilon$ 的平移窗，只须 $\epsilon$ 充分小。记涂抹后的复点波为 $\Psi_{\epsilon,\eta}(w)$。取 $P_L=\mathbf1_{\{|K_A|\le L\}}$。按半圆稿中线证明，
$$
        e^{-iz K_A}P_L\Psi_{\epsilon,\eta}(z+i\pi/2),
                           \qquad -\pi/2\le\Im z\le0 ,
$$
可用模共轭在 $\Im z=-\pi/2$ 反射到整条带。在中线所用的是真实实空间中的平移磁波。涂抹后对每个固定 $L$ 全带有界，因为前管虚平移为收缩。上下边界的范数均由
$$
                  K(2(1-\eta)r_j(s))^{1/2}
$$
控制，用了涂抹窗的非负性和积分一。中线在 $z=-i\pi/2$ 的向量正是 $P_L\Delta_A^{1/4}\xi_\epsilon$。对向量范数的对数用条带 Poisson 上盖，可先用单位向量作内积，再用加小正常数的边界上盖。两边的合并密度为 $ds/(\pi\cosh s)$，故可在 $L\to\infty$ 后得到平方范数的几何平均上盖。

对两枚小窗的差，改用范数的一次 Poisson 上盖。固定 $\eta$ 后，实边上这些向量的差在每个有限 $s$ 趋零，因为管内点波的实平移强连续。其范数受 $C_{\eta,c,d}\exp(\beta |s|)$ 支配，$\beta<3/4$，可积。对锐时窗也成立，实边的锐时向量用面二点可积性及真实平移取得，或先以时间薄层逼近后用相同的估计。于是 $\Delta_A^{1/4}\xi_\epsilon$ 在普通空间有共同极限。再使 $\eta\to0$ 即证 (2)。这也给出了不同点逼近方式的相容性。

## 单侧的正指数

记 $B=K_W$。截锥实空间稿及增广二阶矩给
$$
     G(W_c^+)=e^{icQ}G(W),\qquad
     e^{isB} Q e^{-isB}=e^s Q ,
$$
$G(A)$ 为 Tomita 标准实空间。故 $K_{W_c^+}=e^{icQ}B e^{-icQ}$，亦即仿射群中的 $B-cQ$。对 $\xi\in\operatorname{Dom}\Delta_W^{1/4}$，
$$
               \Delta_W^{1/4}e^{icQ}\xi
                    =e^{-cQ}\Delta_W^{1/4}\xi .                     \tag{3}
$$
具体在 $0\le\Im s\le\pi/2$ 以 $e^{ic e^s Q} e^{isB}\xi$ 作延拓，前一因子为收缩。先取 $B$ 谱紧的测试向量作配对，由实边值及唯一性得到上边等式，再放宽测试谱带。这同时验证左端在域中。不对 $e^{-icQ}$ 直接作无界移线。

对支于 $W_c^+$ 的小窗，有 $\xi_\epsilon=e^{icQ}\zeta_\epsilon$，$\zeta_\epsilon\in G(W)$。因此
$$
        \Delta_W^{1/4}\xi_\epsilon
               = e^{-cQ} e^{-icQ}\Delta_{W_c^+}^{1/4}\xi_\epsilon .
$$
左端的点极限为 $\psi_d$，因为楔模推进在 $s=i\pi/2$ 将 $(-d,d)$ 移到 $(id,id)$。先在支撑严格留在楔内的小窗上作解析推进，虚部在前管，闭带内的端值按能带配对取即可。再以已证的右端点极限反解，得到 (1) 的等号。**正指数**来自反解 (3)。两处包含给 (1) 的不等号，事实上在标准实空间包含下，较小区域的 Tomita 图为较大区域图的限制，故 $\Delta$ 的正平方根在共同型域向较小区域增大。也可用[盘外测试稿](exterior.md#盘外的比较实空间)的图上配方后积分预解参数。

## 一阶压力及上盖展开

记 $P_X$ 为 t16w 单条线段稿 (1) 的双原函数。定义
$$
   L(d)=-\frac{dK'(2d)}{K(2d)},\qquad
   I(d)=\frac2\pi\int_{\mathbb R} L\!\left(\frac{d}{\sqrt{1+s^2}}\right)
                                               \frac{ds}{1+s^2},
        \qquad \dot L=d\partial_d L,\quad \dot I=d\partial_d I.
$$
$\operatorname{Var}_d(Q)$ 按单位向量 $\psi_d/\sqrt{K(2d)}$ 读。对 $\tau\downarrow0$ 有
$$
 \boxed{\begin{aligned}
  \log\frac{\Gamma_{W_c^\pm}(d)}{K(2d)}
       &=\tau\left(L(d)-\frac{4P_X(2d,1/2)}{K(2d)}\right)
                     +\frac{2\tau^2}{d^2}\operatorname{Var}_d(Q)+O(\tau^3),\\
  \log\frac{B_1(d,\tau)}{K(2d)}
       &=\tau(I-L)+\tau^2\left(I-\frac32L+\frac12\dot I
                                                -\frac14\dot L\right)+O(\tau^3),\\
  \log\frac{B_2(d,\tau)}{K(2d)}
       &=2\tau(I-L)+\tau^2\left(2I-3L+2\dot I-\dot L\right)+O(\tau^3).
 \end{aligned}}                                                     \tag{4}
$$
由 (1)–(2) 可在任一固定 $0<c d<1$ 控制 $Q/d$ 的对应指数矩，取例如 $cd=1/2$ 时由滑动幂相对于单位波有共同上盖。故首行只须计算一阶。置 $q=\langle\psi_d,Q\psi_d\rangle$。在 $db\,dk\,d\rho_X/b$ 中，波为 $e^{-d(b+(k^2+m^2)/(4b))}$。把 $\|\Lambda J f\|^2$ 暂换成 $\|f'\|^2$ 时，参考值为
$$
          q_{\rm der}=d^2\langle\psi_d,a\psi_d\rangle
                    =-\tfrac12d^2 K'(2d).
$$
确实 $Y$ 与磁质量导数贡献 $d^2(k^2+m^2)/(4b)$，最后用空间反射。两者的差正好是
$$
 \begin{aligned}
 q_{\rm der}-q
   &=\int_0^\infty \sqrt{2\pi b/d}\,e^{-2db}
               D_X\!\left(\frac d{4b},\frac d{4b}\right)\,db\\
   &=2d P_X(2d,1/2),
 \end{aligned}
$$
其中 $D_X$ 此处表示 t16w 的两热时差型，末行用 $b=2d l$。这证明首行。

为算上盖，置
$$
    g(d,s)=\log\frac{K(2d/\sqrt{1+s^2})}{K(2d)},\qquad
    J(d,h)=\int_{\mathbb R}\frac{h\,g(d,s)}{\pi(s^2+h^2)}ds .
$$
按单磁谱、归一和换元，$L$ 及其固定阶对数导数一致有界。故 $g=L(d)s^2+O(s^4)$ 在零附近成立，远端为 $O(\log(1+|s|))$。分部给 $\int g(d,s)\,ds/(\pi s^2)=I(d)$。从而
$$
     J(d,h)=h I(d)-h^2L(d)+O(h^3)
$$
由余式 $-h^3\int(g-Ls^2)\,ds/(\pi s^2(s^2+h^2))$ 得出。两份 $\log B_j$ 都等于 $\log K(2d_*)+J(d_*,h)$。第一份用 $e^{-s}$ 换元，第二份用 $\sinh s$ 换元，分别是
$$
  \begin{aligned}
        d_*&=d/\sqrt{1-\tau},&
        h&=\tau/(1-\tau),\\
        d_*&=d(1-\tau)/C_\tau,&
        h&=2\tau(1-\tau)/C_\tau,\qquad C_\tau=(1-\tau)^2+\tau^2.
  \end{aligned}
$$
所以 Taylor 展开给 (4) 后两行。纯幂时 $J(d,h)=2\Delta\log(1+h)$，可由对 $h$ 求导核对，代入得 (2) 后的值。

## 差项

一侧上盖与真实配对在 $\log$ 下的一阶差为
$$
   \boxed{\qquad I(d)-2L(d)+\frac{4P_X(2d,1/2)}{K(2d)}\ge0 .\qquad}   \tag{5}
$$
$I-2L$ 是同一条轨道上各尺度的二点对数斜率差的平均。与[盘中央稿](../front/middle.md)一样，在采用原格回归端点平衡时不能省略其可积性或单侧条件。后续[两侧下盖](tangent.md)把 (5) 的两倍与盘的实际一阶差比较。仅有 (5) 还不能得到完整 C。
