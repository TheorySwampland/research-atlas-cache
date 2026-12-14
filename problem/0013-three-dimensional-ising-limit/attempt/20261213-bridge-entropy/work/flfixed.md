# 体磁化、位移与压力的显式联合下界

## 1　消掉未知的体磁化幅

只在任一**实际伸缩固定端** $Q$ 上，采用[双曲距离谱 (2)、(5)、(7)](ehyperbolic.md)、[正核分解 (1)–(4)](epositive.md)、[压力矩 (2)](elmoment.md)及各自候选前提。取 $G(z)=|z|^{-2d}$，$1/2<d<1$，$m(t)=m_Qt^{-d}$，$C_D$ 为内凸定标的单壁位移幅。以下为纸面候选。

令 $x=d/3$。则
$$
 \boxed{\qquad
    C_D>\frac{3}{2\pi^2}\frac{(1-x)^{7/2}}{(1+x)^{5/2}},\qquad
    \mathcal I_Q(1)>\frac1{32\pi}\frac{(1-x)^{7/2}}{(1+x)^{5/2}} .
       \qquad}                                                      \tag{1}
$$
右侧只用一个磁维数，无需先估 $m_Q$，也不用对无穷级数找极值。若取[奇势搬移第 1 节](frmove.md)所用的滑动幂上端 $d<3/4$，可统一用 $x=1/4$ 代入右侧。另有独立的磁化幅下界及三者联合约束。

## 2　只读一个同高截面的法向导数

设 $h>0$，$q=e^{-h}$，$T=\tanh(h/2)$，$L=(1-T^2)^{3/2}$。两体磁点同高 $t$，水平相距 $r=2t\sinh(h/2)$。由[双曲谱 (7)](ehyperbolic.md)，
$$
   C_+((0,t),(r e_1,t))=t^{-2d} f(h),\qquad
   f(h)=\frac{4d^2 m_Q^2}{\pi^2 C_D}
             \frac{q^3}{1-q^2}+\sum_{\lambda\ge3}a_\lambda q^\lambda .
$$
$a_\lambda\ge0$ 且余项不恒零。能量三单重，已被位移占尽，故余项实际有 $\lambda>3$。在固定 $r$ 下对 $t$ 求导，$t\partial_t h=-2T$。由[正核稿 (1)–(4)](epositive.md)对两体磁槽用逐位置 Cauchy，二点的同升导数除以 $2m(t)b(t)$ 至多为平方根形状的重叠，固定端上此重叠恰为 $L$。故
$$
                       -T f'(h)-d f(h)\le d m_Q^2 L .              \tag{2}
$$
级数在任意正 $h$ 邻域内可微，由正谱在较小正距收敛。逐项使用 $\lambda\ge3$，保留位移的整串标量后代，得到
$$
      (3T-d) f(h)
       +\frac{4d^2m_Q^2}{\pi^2 C_D}\frac{2T q^5}{(1-q^2)^2}
                     <-T f'(h)-d f(h) .                            \tag{3}
$$
严格性来自余项中至少一份更高能量。选择 $T=d/3$ 使未知函数 $f$ 的系数正好消失，右侧用 (2)。消去 $m_Q^2$，代 $q=(1-T)/(1+T)$ 即得 (1) 第一式。再用 $\mathcal I_Q(1)>\pi C_D/48$ 得第二式。若只在谱中保留三能级本身，(3) 左边的第二项会整个丢掉。

## 3　镜像差的更细控制

用
$$
     L_d(h)=(2\sinh(h/2))^{-2d}-(2\cosh(h/2))^{-2d},\qquad
      R(h)=L_d(h)-f(h),\qquad a(h)=h/\sinh h .
$$
[双曲谱 (2)、(5)](ehyperbolic.md)给出 $R$ 连续，$R(0)=m_Q^2-4^{-d}$，且
$$
      |R(h)|\le a(h)R(0).                                          \tag{4}
$$
说明最后一个系数。令 $U$ 为 $R(h)\sinh h$ 的奇延拓，其在实轴可积，原点有导数 $R(0)$。对
$$
       J(\omega)=\int_0^\infty U(h)\frac{\sin(\omega h)}{\omega}\,dh
$$
已有 $J(\omega)\ge0$。将 $U$ 以 Fourier 乘子 $e^{-\epsilon\omega^2}$ 作高斯卷积，得
$$
        U_\epsilon(h)=\frac2\pi\int_0^\infty
            e^{-\epsilon\omega^2}\omega J(\omega)\sin(\omega h)\,d\omega.
$$
$\epsilon\downarrow0$ 时 $U_\epsilon'(0)\to R(0)$，因 $U(h)=R(0)h+o(h)$，远端由高斯导数尾界。故由单调收敛有 $(2/\pi)\int_0^\infty\omega^2J(\omega)d\omega=R(0)$。于是用 $|\sin(\omega h)|\le\omega h$ 即得 (4)，无需额外调用双曲调和分析分类。

当 $T>d/3$，由 (4) 可将 (3) 中的 $f$ 下估，得到
$$
 \boxed{\quad
  \frac{8d^2 T q^5}{\pi^2 C_D(1-q^2)^2}
       +(3T-d)\frac{L_d(h)+a(h)4^{-d}}{m_Q^2}
              < d L+(3T-d)a(h).
          \quad}                                                    \tag{5}
$$
第一项中将 $1/C_D$ 换为 $\pi/(48\mathcal I_Q(1))$ 依然成立。特别不需要知道位移或压力数值也有
$$
       m_Q^2>
       \frac{(3T-d)[L_d(h)+a(h)4^{-d}]}{d L+(3T-d)a(h)}
          \qquad (d/3<T<1).
$$
这些约束使用单壁固定端上的真空磁规范和同一个几何位移规范。未将固定端双曲谱代入一般伸缩不变概率的平均磁协方差。

