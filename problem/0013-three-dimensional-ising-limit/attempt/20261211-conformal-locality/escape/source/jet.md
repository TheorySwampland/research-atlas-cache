# 局域磁压缩在零质量锥上的全部 Taylor 系数

使用[单磁质量 (1)](../../light/scalar.md)、t16x [真面楔与对偶](../../../20261211-ising-kac-fold/modular/wedge.md)、08 [真局域递推 (1)](../../../20261211-ising-c4-08-even-spectrum/screen/compact.md)、[偶极 (1)–(2)](../../../20261211-ising-c4-08-even-spectrum/screen/dipole.md)、t16y [全角实空间 (1)](../../../20261211-scale-rigidity/mirror/real.md)及对应候选输入。只取原题实际磁切线 $X$ 的真磁场网。磁嵌入 $J$ 在每枚磁质量 $m$ 交织标量正能量表示。以下不要求磁谱有密度或已有尺度律。

记 $V_R$ 为以原点为中心、半径 $R$ 菱形的实向量空间，即相应局域自伴元作用于真空的闭实张成。给 $\Psi\in V_R$，写
$$
   (J^*\Psi)(m,\mathbf p)=\xi_m(\mathbf p),\qquad
      E_m(\mathbf p)=\sqrt{|\mathbf p|^2+m^2},\qquad
      d\|\xi\|^2=|\xi_m(\mathbf p)|^2 d\rho_X(m)\frac{d^2\mathbf p}{E_m}.
$$
为简洁起见 $J$ 在含外变量时也表示它与外变量恒等的张量积。用
$$
   n_X(t)=t^{-1}K_X(1/t),\qquad m_X(t)=\sqrt{n_X(t)},\qquad
         0<\delta_-=\alpha-1/2\le\delta_+=\beta-1/2<1/4
$$
表磁质量窗口和滑动幂。故对 $0<t\le1$ 有 $c t^{\delta_+}\le m_X(t)\le C t^{\delta_-}$，$\rho_X([0,t])\le C n_X(t)$。

## 结论

几乎每个磁质量上有唯一实 Cauchy 数据
$$
       \xi_m(\mathbf p)=A_m(\mathbf p)+i E_m(\mathbf p) B_m(\mathbf p).
                                                                    \tag{1}
$$
$A_m,B_m$ 是实分布的空间 Fourier 变换，两分布均支在 $|\mathbf x|\le R$。令 $A_{m,j},B_{m,j}$ 为在零点的 $j$ 次齐次项，按任一固定多项式系数范数计，$B_{m,-1}=0$。则
$$
 \boxed{\qquad
      \int_{0<m\le t}
                  (|A_{m,j}|^2+|B_{m,j-1}|^2)\,d\rho_X(m)
                \le C_{j,R}\, n_X(t)\|\Psi\|^2
                          \qquad(j\ge0,\ 0<t\le1).
       \qquad}                                                      \tag{2}
$$
不要求 $C_{j,R}$ 关于阶数有任何增长上盖。要点是只在静止原点对空间变量求 Taylor 系数，先用若干固定的 Lorentz 推进取最高空间角投影，再由复零锥确定所有系数。

## 支撑和各阶普通界

由实性，必须取
$$
      A_m=\tfrac12(\xi_m(\mathbf p)+\overline{\xi_m(-\mathbf p)}),
      \qquad B_m=\frac{\xi_m(\mathbf p)-\overline{\xi_m(-\mathbf p)}}{2iE_m}.
$$
对任意与该菱形由楔严格分开的实时小测试 $f$，以及任意有界实 Borel 函数 $F$，有
$$
               \Im\langle\Psi,F(M)\Phi(f)\Omega\rangle=0
                                                     \quad(f\text{ 实}).
$$
确实磁真空腿位于对楔的实空间，实质量乘子与楔模推进及楔模共轭均对易，故保此实空间。真空正交补使用 Poincaré 不变质量。此步只需标量磁腿，未对局域磁场算子本身乘质量函数。用可数稠密测试和磁质量分解，得到几乎每个 $m$ 上的同一虚部消去。对固定 $m>0$，相应正频波对时间的分布值光滑。在 $t_{\rm phys}=0$ 取值和一次时间导数，分别给 $B_m,A_m$ 的逆 Fourier 变换，允许共同反射及固定符号。任何空间点 $|\mathbf x|>R$ 附近在足够小的时间带都可作上述分离，故有支撑结论。

记
$$
         N_m^2=\int|\xi_m(\mathbf p)|^2\,d^2\mathbf p/E_m .
$$
对 $m\le1$，$A_m,B_m$ 在空间变量的任何固定复紧集上连同固定次导数均有 $C_{R,I,j}N_m$ 上盖。确实用固定紧支光滑窗乘逆变换，在 $R$ 球邻域取一。对 Fourier 积分分别用 $E_m$ 和 $1/E_m$ 作 Cauchy 另一槽的权，后一权由二维的 $1/|\mathbf p|$ 控制。前一权在 $m$ 大时只多付 $(1+m)^{1/2}$。以下仅需低质量带。

## 固定推进后的低能量

用 $\mathcal P_j$ 表空间动量平面上的频率 $j$ 正交投影，$\mathscr U(g)$ 为任一固定的真、正时 Lorentz 变换。对每个固定 $C_0$，
$$
       \|\mathbf1_{E\le C_0t}\mathcal P_j J^*\mathscr U(g)\Psi\|
                         \le C_{R,j,g,C_0}\, t^{j+1/2} m_X(t)\|\Psi\| .
                                                                    \tag{3}
$$
这里 $\mathscr U(g)\Psi$ 属于半径随固定 $g$ 放大后的实菱形空间。先取磁翻号奇部，空间角取实正弦、余弦两个分量。$j\ge2$ 用 t16y 全角实空间 (1) 及其首项正高度范数，$j=1$ 对各分量用 08 偶极 (2)。$j=0$ 只需翻号奇上盖 $C_R\sqrt{K_X(1/t)}\|\Psi\|$。后者也可由 08 偶极稿的有界元及递推步骤把镜奇混合换成普通奇混合得到。具体对有界自伴局域元先用 t16x [欧氏替身 (2)](../../../20261211-ising-kac-fold/modular/selection.md#一枚有界算子的欧氏替身)及基本混合，得到高度 $1/t$ 上 $C_R\sqrt{K_X(1/t)}$ 乘算子范数。用 08 递推分解，每步半径乘三、剩余范数乘任意固定小 $\tau$，高频尾付 $(3^j R t)^2$ 乘该步范数，此处 $j$ 仅为步数。取 $9\tau<1$，滑动上幂和几何级数给同一上盖乘 $\|\Psi\|$。正高度界限制到低能带只付 $e^{C_0}$。投到单磁保持上盖。

## 复零锥

固定 $j$，设
$$
       P_{m,j}(p_0,\mathbf p)=A_{m,j}(\mathbf p)
                                  +i p_0 B_{m,j-1}(\mathbf p).
$$
在 $m\le t$、$t\le|\mathbf p|\le2t$ 上将
$\xi_m$ 在 $g^{-1}(E_m,\mathbf p)$ 处的值按总次数展开到 $j$ 阶。误差为 $C_{j,g,R}t^{j+1}N_m$，由上面的普通界。令 $\mathbf p=|\mathbf p|(\cos\phi,\sin\phi)$。总次数小于 $j$ 的项不含频率 $j$，总次数 $j$ 的该频率恰为
$$
      (|\mathbf p|/2)^j
                   P_{m,j}(g^{-1}(0,1,-i)).
$$
因为 $E_m$ 在此角积分中恒定，每一次都须取 $e^{i\phi}$ 项。按 $d^2\mathbf p/E_m$ 积分该环的质量与 $t$ 可比，用 (3) 即得
$$
     \int_{m\le t}|P_{m,j}(g^{-1}(0,1,-i))|^2d\rho_X(m)
                      \le C_{j,g,R}\big[n_X(t)+t^2\big]\|\Psi\|^2 .
$$
$t^2$ 可由 $n_X(t)$ 支付。

有限个固定 $g$ 已足够。事实上若一个此类齐次多项式在上述整个轨道上消失，沿任意实推进参数解析延拓，得到它在复参数推进下也消失。先作第一空间方向的推进，参数 $\pm i\pi/2$，再作实空间转动，得到相差整体标量的 $(\pm1,\mathbf n)$、$|\mathbf n|=1$。两种符号相加、相减就使 $A_j,B_{j-1}$ 分别在实单位圆消失，故都为零。由有限维性取有限个坐标即可。这证明 (2)。
