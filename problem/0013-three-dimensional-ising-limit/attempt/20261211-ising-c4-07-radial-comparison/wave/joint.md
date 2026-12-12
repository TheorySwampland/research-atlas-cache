# 固定横动量下的角速度与端点权

沿用[反向份额四点比较 (1)–(5)](opposite.md)，采用 [02 的端点自旋](../../20261211-ising-c4-02-entropy/front/mode.md)及[单切线换轴](../../20261211-ising-c4-02-entropy/balance/vector.md)的正质量约定与上游候选前提。取 $2\beta-1=\theta<1/2$。写 $r=z-y$，$R\to+\infty$，定义
$$
 \begin{gathered}
    b_{j,t}(R)=\zeta_{e^{iRy}\eta_j}(R-t),\qquad
    K_R=\sqrt{R^2+M^2},\qquad B_R=2J/K_R^2,\\
    m_\lambda(x)=\int_{\mathbb R} e^{-\lambda x\cosh u}\frac{du}{4\pi}
                      \qquad(\lambda>0,\ x>0).
 \end{gathered}
$$
$b_{j,t}$ 中下标 $j=1,2$ 是输入编号。$t$ 是在实际 $Y$ 坐标加乘 $e^{itY}$ 的频率。若要在 $\ell=Y-y$ 上加乘，则把 $\eta_j$ 换成 $e^{-ity}\eta_j$。尤其 $b_{j,0}$ 是端点自旋稿的 $b(R)$。

## 结论

固定 $\lambda>0$ 和任意 $0<\gamma<1-2\theta$。实数 $t_1,t_2,\tau$ 在任意固定紧集上有
$$
 \boxed{\quad
  \big\langle b_{1,t_1}(R),\,
           m_\lambda(K_R/R)e^{i\tau B_R} b_{2,t_2}(R)\big\rangle
          = \mathcal G_{0,R}(t_1,t_2,\tau)+O(R^{-\gamma}).
        \quad}                                                       \tag{1}
$$
$\mathcal G_{0,R}$ 是下节的显式独立两腿积分。误差对上述三个参数任意固定阶的导数仍成立。因而可以在任意一端加乘 $(Y-y)^n$，中间再读 $B_R^m e^{i\tau B_R}$。这是**绝对误差**，两侧主项本身可以随 $R$ 增大。

这里还可将任意一槽的端点波左乘有限个内部读数 $\mu(e^{it x})$，$\mu$ 是中心化位置概率，$t$ 固定。此时在该槽的独立两腿振幅中逐个添上
$$
               (1-w)e^{-itwr}+w e^{it(1-w)r}.                       \tag{2}
$$
同样可用多项式乘指数的角速度测试。不过，仅从 (1) 在固定紧集的一致性不能把角速度指数换成任意光滑紧支谱窗而仍保留绝对误差。

## 两个独立的质量

记 $d\rho(n)$ 为单磁质量的**协方差规范**，即
$$
       K_X(x)=\int_0^\infty \frac{e^{-nx}}{4\pi x}\,d\rho(n)
                                              \qquad (x>0).
$$
依 [t16w 单磁谱](../../20261211-conformal-locality/light/scalar.md)作常数换算，或以通常标量两点 $dp\,dk/((2\pi)^2 2E)$ 固定。这给单磁外测度 $db/(4\pi b)\,dk/(2\pi)$。取独立质量 $n_1,n_2$，纵向份额 $0<w<1$ 及相对横动量 $q\in\mathbb R$。定义
$$
 \begin{gathered}
  M_0^2=\frac{n_1^2+q^2}{1-w}+\frac{n_2^2+q^2}{w},
      \qquad K_0(k)=\sqrt{k^2+M_0^2},\\
  w'(k)=\frac{n_2^2+(wk+q)^2}{w K_0(k)^2},\\
  T_j(k,t)= \iint e^{iRy-ik(y+wr)-iqr}
                      e^{it(y+wr)}\eta_j(y,z)\,dy\,dz ,\\
  T_2^*(k,t,\tau)= \iint e^{iRy-ik(y+wr)-iqr}
                  e^{it(y+wr)+i\tau(w'(R)-w)r}\eta_2(y,z)\,dy\,dz .
 \end{gathered}
$$
星号在这里表示多加一份相位。则
$$
 \mathcal G_{0,R}(t_1,t_2,\tau)=
    \int \overline{T_1(R,t_1)}\,
             m_\lambda(K_0(R)/R)\,T_2^*(R,t_2,\tau)
                       \frac{dw\,dq}{8\pi^2 w(1-w)}
                                  d\rho(n_1)d\rho(n_2).             \tag{3}
$$
确实两条腿的横动量为 $(1-w)k-q,wk+q$，纵动量为 $(1-w)b,wb$。换元后去掉总外测度，留下 (3) 的测度。$w'(k)$ 是相反方向的份额 $a_2/a$。独立两腿的计算允许两个质量均非零，与 [02 临界带例 (1)–(4)](../../20261211-ising-c4-02-entropy/glide/threshold.md)采用相同运动学。本式不把角速度和位置当作实际网中一对强对易算子。

## 插入横坐标相位

以 $Z_j(k)=\zeta_{e^{iRy}\eta_j}(k)$ 简记。先在[反向份额 (1)](opposite.md#记号和结论)中取 $2u_0v_0=\lambda^2$，将两份输入分别换成
$$
               e^{isY} Z_1,\qquad
                  \mathscr R(k)e^{i\tau Y} Z_2,
                    \qquad s=t_1-t_2+\tau.
$$
理由是在 $Y$ 核中第一份指数为 $e^{is(y+W_1 r)}$，第二份指数在另一标架相同。将 $e^{is y}$ 放进 $\eta_1$，其余按 $(is)^n W_1^n r^n/n!$ 展开，第二份类似。固定有限阶的输入半范数至多费 $C^{n+m+1}$，故按反向份额稿 (1) 的阶数上盖可以绝对求和，误差仍为 $O_\varepsilon(R^{-1+\varepsilon})$。实际物理谱中先对 $b$ 积分，因为两槽改动后仍为不依赖 $b$ 的截面。结果是
$$
     \int\left\langle Z_1(k'-s),\
              m_\lambda(K(k')/R)\mathscr R(k') Z_2(k'-\tau)
               \right\rangle\,\frac{dk'}{2\pi},\qquad
                            K(p)=\sqrt{p^2+M^2}.                    \tag{4}
$$
用 $k'=k+\tau-t_2$。第一槽为 $Z_1(k-t_1)$，第二槽的向量部分变成
$$
    \mathscr R(k')\mathscr R(k-t_2) Z_2(k-t_2)
       =\exp\left(i\int_{k-t_2}^{k+\tau-t_2}
                           \frac{2J}{p^2+M^2}\,dp\right) Z_2(k-t_2).
$$
这里用每一个固定原输入的换轴不变性和正质量换轴的导数；未把 $\mathscr R$ 与 $Y$ 交换。

选 $\theta<\sigma<1/2$ 且 $\gamma<1-2\sigma$。在 $|k-R|\le R/2$，指数可换成 $e^{i\tau B_R}$，积分误差 $O(R^{2\sigma-1})$。确实相位差的绝对值至多
$$
           C(1+|k-R|)R^{-1}\,
                       \left|\frac{2J}{(k-t_2)^2+M^2}\right|.
$$
后一个因子作用在 $Z_2(k-t_2)$ 上满足[反向份额稿 (3)](opposite.md#物理位移的导数)的同一上盖，因为
$$
    \frac{2J}{K(p)^2}Z_2(p)
                    =(\mathscr R(p)-1)(Y Z_2)(p)
$$
见[端点配对 (4)](endpoint.md#换轴与热截断)。这里 $YZ_2$ 亦满足该上盖，按核中乘 $y+W_2 r$ 即可。两槽的正权由 $m_\lambda$ 的指数衰减支付。将 $K(k')$ 换成 $K_R$ 的误差相同，用参数的导数在 $K(k')/R\ge1/3$ 上指数衰减。远区 $|k-R|>R/2$，(4) 及替换后的式子均为任意逆幂小，按 (3) 取充分多阶并使用低端的对数界。因而可将实际网中的积分换成
$$
             \int\langle Z_1(k-t_1),\,
                    m_\lambda(K_R/R)e^{i\tau B_R} Z_2(k-t_2)\rangle
                                                  \frac{dk}{2\pi}.   \tag{5}
$$

在独立两腿一侧，只须将 $Y$ 插值换成 $y+wr$，相反方向换成 $y+w'(k')r$。相同的 $k'$ 换元后得到 $T_1(k,t_1)$ 和 $T_2^*(k,t_2,\tau)$，后一项暂以 $w'(k')$ 代替 $w'(R)$。因 $0\le w'\le1$ 且
$$
                |\partial_p w'(p)|\le 4/K_0(p),
$$
替换误差仍是 $O(R^{2\sigma-1})$。导数界由 $|wp+q|\le \sqrt w K_0(p)$ 给出。振幅中 $w,w'$ 位于 $[0,1]$，可按指数级数先在输入上乘 $r^j$ 再乘这些有界谱函数，故[反向份额稿 (3)](opposite.md#物理位移的导数)及上述误差论证同样适用。独立侧的质量因子也可冻结为 $m_\lambda(K_0(R)/R)$。

## 提取 $k=R$

这一步利用**紧支撑**，不把 $k$ 在 $R$ 附近的固定宽度波包直接当作点值。将第一份原始 $\eta_1$ 换成 $\eta_1(y-d,z-d)$，相应两个横窗随之移动，$e^{iRy}$ 保持不变。第一份 $Z_1(k-t_1)$ 多出因子 $e^{-i(k-t_1-R)d}$。独立两腿第一份也相同。将两侧乘 $e^{it_1d}\chi(d)$ 后对 $d$ 积分，取 $\chi\in C_c^\infty$ 在原两份 $Y$ 支撑的差集和其负集附近均为一。上面的误差对 $d$ 在该固定支撑上统一。

于是 (5) 多出 $\int e^{i(k-R)d}\chi(d)\,dd$。除了已冻结的谱乘子，$k$ 的依赖只来自两份紧 $Y$ 支撑的 Fourier 核，故该积分精确给 (5) 的被积内积在 $k=R$ 的取值。可以先取有限质量截断，此时普通 Fourier 卷积和 Parseval 公式即可，$Y$ 支撑不会被质量截断改变。再用负阶上盖与质量谱指数衰减去掉截断。独立两腿同理，因 $y+wr$ 是原两个横端点之间的数，$w'(R)$ 也已固定。得到 (1) 的零阶结论。

## 求导与剖面

对 (1) 任意固定阶的参数导数，左右各有 $O(R^{2\sigma})$ 上盖。独立两腿的导数只产生有界的端点位置或份额因子，按上面的输入乘法即可。实际网中 $t_j$ 的导数在截面上为 $k$ 方向的导数，$\tau$ 的导数产生 $B_R$ 的幂。给出联合上盖的核验。在 $|p-R|\le C$ 上，$Z_j(p)$ 的任意固定阶导数有 (3) 中 $N=0$ 的界。只需处理 $|B_R|$ 的大尾。按[换轴角速度稿 (1) 的圆周估计](aperture.md#角速度带外)，对 $D\le K_R<2D$、$|B_R|\ge b_*>2(\ell_*+1)$ 的固定联合谱投影 $P$，
$$
          \sup_{|p-R|\le C+1}\|P Z_j(p)\|
                          \le C_1(1+D)^a e^{-c D b_*},
$$
其中 $\ell_*$ 为所用横窗的直径。这里 $R$ 足够大，$K(p)$ 与 $K_R$ 之比趋于一，在每个实 $p$ 上用相邻的有限个二幂段即可，指数常数可略减小。$e^{iRy}$ 不改变负阶上盖。$PZ_j$ 的任意阶导数在该段另有 $C_m(1+D)^\sigma$ 的上盖。用一维高阶差分插值，任意固定阶导数仍有指数上盖，只要稍减指数常数。例如 $m$ 阶导数用阶数 $2m$ 的 Taylor 展开及小步长平移的线性组合，优化步长即得。按 $D,b_*$ 二幂段求和，可再乘 $|B_R|$ 的任意固定幂。这给两侧所需的粗导数上盖。

最后先以介于 $\gamma$ 与 $1-2\sigma$ 之间的指数作零阶估计。在稍大参数紧集上用任意高阶差分插值把粗导数上盖与零阶小量结合，任一固定阶导数皆可保留 $O(R^{-\gamma})$。具体地对 $m$ 阶方向导数使用精度到 $N-1$ 阶、步长 $R^{-\delta}$ 的差分，费用为原误差乘 $C_N R^{m\delta}$ 加 $C_N R^{2\sigma-(N-m)\delta}$。先定充分小的 $\delta$，再取充分大的 $N$；混合导数用极化。由此证明求导结论。

对内部 $\mu(e^{itx})$，在截面上是 $e^{-itY}G_{\exp(it\,\cdot\,)}$，两端插值给 (2) 的 $w$ 换成 $(Y-y)/r$。这只需在 $t_j$ 中移一固定量、作至多一次导数并改变原输入的光滑权，因此 (1) 同样成立。有限个乘积由重复操作得到。角速度侧与位置侧的谱次序保持如 (1) 所示。
