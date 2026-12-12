# 反向零轴的小质量输出

固定题定实际切线，沿用[反向纵动量 (1)–(4)](reverse.md)、07 [整面探测器 (1)–(3)][detector]的磁点版本、t16w [静止标架 (2) 前后][rest]、07 [单条切线的应力真空谱][stress]及各自上游。本页把探测器用在应力输入。输出保留磁翻号奇的全重数和全部静止自旋，下页给[半阶上盖](half.md)。不需调和初值。

## 消矩上盖

$M$ 是内部质量，$N$ 是它的输出谱变量，$P$ 是应力质量。用[反向稿 (1)](reverse.md#标架)的有号角 $\theta$ 和 $d$，令 $b=N$，$\theta_0=\theta(0)$。在 $0<N\le N_0<\infty$、$0<y_0\le y\le y_1<\infty$ 上，记
$$
 \begin{aligned}
   U_y&=I[(m^2+y^2)^{-1}],\qquad G_q=\mu(e^{iqx}),\\
   W(q)&=\frac{d(q)^2}{d(0)^2}
      =\left(\frac{N^2+(y-q)^2}{N^2+y^2}\right)^2,\\
   F(q,y)&=W(q)\exp(iS(\theta(q)-\theta_0))G_q U_y .
 \end{aligned}
$$
$S$ 是静止自旋。令 $E_L=\mathbf1_{\{0<M\le N_0,\,|S|\le L\}}$，$L\ge1$。在 $E_L$ 上用 $F$ 的前两次 $q$ 导数，其中
$$
 \begin{aligned}
  F(0,y)&=U_y,\qquad F'(0,y)=W'(0)U_y,\\
  F''(0,y)&=W''(0)U_y-\Lambda^2 U_y .
 \end{aligned}                                                       \tag{1}
$$
用的是 $S U_y=0$、$\mu(x)=0$、$\mu(x^2)=\Lambda^2$ 及预解波在长度的高次图中。可在 $|q|<y_0/2$ 取各支角差的连续值。

设 $c$ 是关于 $q$ 的紧支分布，支在 $|q|< y_0/2$，只取有限测度及零点两阶以内的导数之和，满足 $\langle c,q^k\rangle=0$，$0\le k\le d_0$，$d_0$ 用[反向稿 (3)](reverse.md#用消矩测试去掉接触)的次数。对 $D=2^j,\ j\in\mathbb Z$ 置
$$
 \begin{aligned}
  H_c(P)&=\left\langle c(q),
           \frac1{P^2+q^2}
           \begin{pmatrix}
                  (P^2-q^2)^2\\ 2Pq(P^2-q^2)\\ 4P^2q^2
           \end{pmatrix}\right\rangle ,\\
  A_c(D)&=\max_{\substack{D/2\le P\le 4D\\0\le l\le 2}}
                      |(P\partial_P)^l H_c(P)|.
 \end{aligned}
$$
存在固定 $m_0,m_1<\infty$，对 $\psi\in C_c^\infty((y_0,y_1))$ 有
$$
 \boxed{\quad
 \left\|E_L\int\psi(y)\langle c,F(\cdot,y)\rangle\,dy\right\|
     \le C\|\psi\|_{C^{m_0}}\!
             \sum_{D} \sqrt D\,(1+D)^{m_1}
                     (1+LD^2)^2 A_c(D).
       \quad}                                                       \tag{2}
$$
高端需要右侧可和，可以增大消矩数。幂 $m_1$ 不随消矩数而变。关键在小 $D$ 的 $LD^2$。此项不含自旋数目的平方根。常数对全部实际切线一致。

## 应力方向

先取 $b=\lambda N$，$1<\lambda<1+\epsilon_0$，$\epsilon_0$ 固定充分小，用[反向稿 (3)](reverse.md#用消矩测试去掉接触)除以 $d(0)^2 e^{ij\theta_0}$。暂在正紧 $N$ 带读光滑 $\lambda$ 平均，零点导数的合法性及极限在末节说明。静止系的
$$
       K^\circ=\frac{P^2+y^2}{2b}n_0+b\bar n_0-y e_0
$$
取两根单位空间轴
$$
        L^\circ=\frac{P n_0}b-\frac{K^\circ}P,\qquad
        E^\circ=e_0-\frac yb n_0 .
$$
直接用 $d\,n_\theta\cdot n_0=2$ 和 $d\, n_\theta\cdot K^\circ=(P^2+q^2)/b$ 得
$$
       dP\,n_\theta\cdot L^\circ=\frac{P^2-q^2}{b},\qquad
       dP\,n_\theta\cdot E^\circ=-\frac{2Pq}{b}.
$$
应力真空波在两轴上是 $P^2$ 乘固定偏振矩阵。因此除掉角相位后的三枚系数都是 $H_c(P)$ 的固定线性组合乘
$$
                      \frac{\lambda^2}{(b^2+y^2)^2} .                \tag{3}
$$
这一步把所有 $c$ 的依赖集中在 $H_c$，尤其对其余参数求导不需微分消矩窗。

## 从应力输入到全自旋输出

在 $D\le P<2D$，将两壳一起搬到实验室。取应力空间动量 $\boldsymbol\ell$，模 $l$ 在 $[R(1+D),2R(1+D)]$ 上，$R$ 为充分大的固定常数。以它作第一空间方向，取定向垂轴。写 $K$ 为此系的应力动量，
$$
 \begin{gathered}
   K=(E_K,l,0),\quad E_K=\sqrt{l^2+P^2},\quad
   A=E_K+l,\quad E_K-l=P^2/A,\\
   p^0-p^1=u,\qquad p^0+p^1=(N^2+v^2)/u,\qquad p^2_{\rm sp}=v .
 \end{gathered}
$$
$v$ 在零点小邻域取固定光滑概率平均。令
$$
 \begin{aligned}
   T&=2p\cdot K=\lambda N^2+(P^2+y^2)/\lambda,\qquad
   w=uA=\tfrac12(T+\sqrt{T^2-4P^2(N^2+v^2)}).
 \end{aligned}                                                       \tag{4}
$$
这个较大根满足 $w+P^2(N^2+v^2)/w=T$，正给所需 Lorentz 轨道。在 $\lambda=1,v=0$，判别式等于 $((P-N)^2+y^2)((P+N)^2+y^2)$，且 $w>N^2$。故取 $|v|,\epsilon_0$ 充分小，判别式有下盖 $c(1+D)^4$，$w\asymp(1+D)^2$，$(N^2+v^2)/w\le1-c$。各点只须用 $y_0,y_1,N_0$；大 $D$ 可由表达式直接看出。再取 $R$ 充分大，则
$$
      p^0/E_K
        =\frac{w/A^2+(N^2+v^2)/w}{1+P^2/A^2}\le1-c/2 .
$$
于是 $X(0)$ 从 $K$ 到 $p$ 严格降低能量，能带上限为 $C(1+D)$。应力槽和输出槽都按真实的物理 Hilbert 范数使用。输出壳测度是 $du\,dv/u$。将 $dy\,dv$ 换到它上面，只付
$$
         (\partial_y\log w)^{-1}
                      =\frac{\lambda\sqrt{T^2-4P^2(N^2+v^2)}}{2y}.
                                                                    \tag{5}
$$
在替换后按
$y^2=\lambda\{uA+P^2(N^2+v^2)/(uA)-\lambda N^2\}-P^2$
读取 $y$，保留较大根所在的支。两支由判别式隔开，可取光滑截断。因 $\psi$ 内紧，延零后各系数对固定 $\boldsymbol\ell,N,u,v,\lambda$ 的前两次 $P\partial_P$ 导数至多为 $(1+D)$ 的固定幂。小 $D$ 时无损失，$u$ 有固定正下界。不用对输出谱变量或重数标签求导。

## 换轴留下的小角

以下固定 $\boldsymbol\ell$，取适配于它的输出标架。先用纵推把静止 $p$ 的负向光动量 $N$ 变成 $u$，再以保持该光动量的零旋转使横动量从零变成 $v$，记所得变换为 $B_p$。它在适配标架不引入内部旋转。在 $p$ 的静止系中，$K^\sharp=B_p^{-1}K$ 的能量及空间分量为
$$
       \left(\frac T{2N},\
              \frac{T-2N^2P^2/w}{2N},\
                              -\frac{vP^2}{w}\right).
$$
记 $\xi=\arg\mathbf K^\circ,\ \zeta=\arg\mathbf K^\sharp$。以 $B_p R_{\zeta-\xi}$ 搬运矩阵元，则静止输出在第一内积槽，故乘 $e^{ij(\xi-\zeta)}$。合并原除数后留下
$$
                    e^{ij\omega},\qquad
                         \omega=\xi-\theta_0-\zeta .
$$
有
$$
   \boxed{\quad
      |(P\partial_P)^k\omega|\le
                  C N D^2(1+D)^{m_2},\qquad 0\le k\le2 ,
       \quad}                                                       \tag{6}
$$
其中 $m_2$ 固定，角按连续支读取。确实
$$
    e^{i\xi}=\frac{T-2\lambda N^2-2iNy}{\sqrt{T^2-4N^2P^2}},
    \qquad
    e^{i\zeta}=\frac{T-2N^2P^2/w-2iNvP^2/w}{\sqrt{T^2-4N^2P^2}}.
$$
$P=0$ 时 $\xi=\theta_0$ 且 $\zeta=0$，对每个 $y$ 都成立。两式在 $N=0$ 给角零。小 $P$ 对 $P^2,N$ 的光滑性及这些恒等式给 $O(NP^2)$，允许 $y$ 如 (5) 后随 $P$ 变化。在全段 $\xi$ 可取下半圆支，$\zeta$ 用实部正的支，后者由 $v=0$ 时的正判别根及小 $|v|$ 得出。大 $D$ 上的固定次导数由分母下盖直接给出，保留 $N$ 可用小 $N$ 时的同一光滑性。于是 (6) 也控制了 $N$ 趋零的任意相对速度。

应力偏振搬到 $K$ 的静止空间的矩阵亦有同样的多项式导数界，此处无需 (6) 中的 $ND^2$ 因子。写 $\nu=B_p R_{\zeta-\xi} n_0$。因 $\sin(\zeta-\xi)=O(N)$、$1-\cos(\zeta-\xi)=O(N^2)$，允许多项式费用及上述导数，纵推先把负向分量乘 $u/N$、正向分量乘 $N/u$，故 $\nu/b$ 只花 $(1+D)$ 固定次幂。$L^\circ$ 的搬运结果是 $P\nu/b-K/P$，在 $(l,E_K,0)/P,\ (0,0,1)$ 两轴的坐标为
$$
             (P^2\nu^0/b-E_K)/l,\qquad P\nu^2_{\rm sp}/b .
$$
$E^\circ$ 的坐标由定向正交给出。这样在 $P\downarrow0$ 也未留下 $1/P$ 损失。

## 一次探测

具体按下列方式在 (4) 上使用磁点核。先截 $N$ 在一枚正紧段、$|S|\le L$，以任一单位内部向量配对。对 $\boldsymbol\ell$ 在上述开环内取一份光滑概率平均，配上 $v$ 的平均，连同 $\lambda,y$ 在各自盒上的测试。对每对 $N,P$，共同 Lorentz 轨道的三个参数由 $\boldsymbol\ell,v$ 给出，剩余参数为不变量 $T$。在正质量紧带，固定偏振及静止方向后，原标量磁点的协变使矩阵元在轨道上是常数分布，见[静止标架 (2) 之前][rest]。有自旋时先提走上节的两组换轴矩阵，论证不变。故这是[反向稿 (3)](reverse.md)中同一静止系配对，按 (5) 将其读成一般壳上联合测试。无须单独在 $b=N$ 的超曲面上取核。涂抹 $\lambda$ 时亦可先按 $\lambda$ 分离，估计在每个固定 $\lambda$ 上一致。

固定几乎处处的 $\boldsymbol\ell$。因 $p^0$ 留有严格降频，可依 [07 探测器 (3)][detector]及[磁点版本][rest]把原点磁场从应力输入的这一空间动量纤维送至**全部**输出，费用至多 $C(1+D)^m$。具体选转移 Fourier 窗在涉及的整个盒上为一，紧支于负能量转移，允许随 $\boldsymbol\ell$ 划有限盒。所用固定阶 Schwartz 费用是多项式，磁点能带模也是多项式，整面估计中的降次归纳只用加法，故可取固定的 $m$。也可在增大 $R$ 后将 $|\boldsymbol\ell|$ 按固定小相对宽度分成盒。按 $d^2\boldsymbol\ell$ 分解的应力输入测度为 $d\rho_i(P)/E_K$，恢复 $d\rho_i(P)$ 和平均时所用 $E_K$ 也为这类费用，$i$ 遍历三偏振。

在这一算子上，输出波是所取单位向量在 $(u,v)$ 的延拓，截在 $c(1+D)\le u\le C(1+D)$、$|v|\le v_0$，取相应适配标架。它的二次范数有共同上盖。含 $P$ 的联合乘子包括 $H_c$、(3)、(5)、$\psi(y)$、两组换轴系数和各截断。只按 $P/D$ 在稍大紧盒作 Fourier 展开，先乘等于一的内窗。系数的输出乘子范数之和由前两次导数控制，因此至多为
$$
        C\|\psi\|_{C^{m_0}}(1+D)^{m_1'}
                                  (1+LD^2)^2 A_c(D)
$$
由 (6) 得出。各相位 $e^{ij\omega}$ 作为输出自旋的谱乘子读，取的是范数上确界。初始紧片可先在所有连续参数作光滑张量逼近来解释矩阵元，转到探测器后只需这份单变量 Fourier 上盖。每项的应力质量单位窗至多付 $C\sqrt D$，用 $\rho_i([0,2D])\le CD$ 即可。合并并在 $\boldsymbol\ell$ 上平均，得 (2) 中该带的上盖。这一操作不把探测器估计当作 Hilbert–Schmidt 上盖。

## 去掉辅助截断

先对离零的光滑 $c$ 使用前述论证。按 $P$ 的二幂带分开在正紧片上由协变公式实行，尾部由上式控制。消矩数可取充分大，固定带内的分裂减项由同一份消矩严格消去。$\lambda\downarrow1$ 时左侧的 $I R_z$ 回到 $U_y$，其中 $z$ 如反向稿 (1)。在有界的 $q,y,N$ 范围内有 $z\ge c>0$ 且偏差一致趋零，代入输出处的参数可用 $I\partial_z R_z$ 的积分表示，把积分区间指示留在输出。故对每个已固定的光滑窗左侧强收敛，右侧上盖不依赖 $\lambda$；不需右侧核有点值极限。

零点的 $\delta_0,\delta'_0,\delta''_0$ 可用支在 $(r,2r)$ 上的缩放光滑消矩窗，分别精确取到 $d_0$ 阶或任意给定有限阶 Taylor 多项式的相应系数。左边用 (1) 的两阶强展开。在 $P\le1$，$H_c$ 中三个有理式及其前两次 $P\partial_P$ 导数的第 $l$ 次 $q$ 导数，$l=0,1,2$，均在 $q$ 小段受 $C(P+|q|)^{2-l}$ 控制，按齐次性即得。所以各导数的逼近窗有一致常数上盖，乘 $\sqrt D$ 在小端可和。在 $P\ge1$ 先用消矩减掉足够多项的 Taylor 多项式，大端有任意指定的幂降，所需消矩数事先固定。于是可逐带传极限。其他点质量及紧支测度按通常涂抹并修正有限份矩即可。最后解除 $N$ 的正下端，(2) 右侧不变。下页用到的所有窗均取足够高的消矩阶。

[detector]: ../../20261211-ising-c4-07-radial-comparison/metric/detector.md
[rest]: ../../20261211-conformal-locality/marginal/rest.md
[stress]: ../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md#质量波的图范数
