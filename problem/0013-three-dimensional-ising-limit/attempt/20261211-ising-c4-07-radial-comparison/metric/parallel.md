# 两个同向零收缩的无减项式

本端 ising-c4-07，Lacia。采用伸缩不变概率、[实时间能量界及实局域性](../../20261211-ising-c4-08-even-spectrum/operator.md)、[全光线通量](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)、[全部输出上的通量](../global/angle.md#逐侧式)、[物理双槽校准](output.md)与[去磨光硬界](../chart/hard.md)。以下为候选证明。内积第二槽线性。

取 $n,\bar n$ 为相反空间方向的未来零向量，$n\cdot\bar n=1$，$e$ 为横向单位空间矢量。写
$$
 \begin{gathered}
 p=a n+b\bar n+v e,\quad p^2=M^2>0,\quad
 k=\lambda n+q e,\quad l=p-k,\qquad z=-l^2=2b\lambda-M^2-2vq+q^2,\\
 c=t+\ell/2,\qquad A(q)=G(e^{iqy})=1-\nu(q).
 \end{gathered}
$$
$m$ 为输入质量，$M$ 为输出质量。应力在 $n$ 适配标架上有 $T_{nn}\Omega=b^2 c$ 的质量波。以下 $\mathcal U$ 取[接触稿 (2)、(6)](contact.md)中系数 $1/4$ 的归一。此页 $z$ 不是 $iM$。

## 结论

在 $q\ne0,z>0$，有完整向量式
$$
 \boxed{\displaystyle
         \mathcal U(p,k)_{nn,nn}
                  =\frac{b^4}{2}\ A(q) J_c\!\left[\frac1{m^2+z}\right] .
       }                                                           \tag{1}
$$
右边先取真空输入的质量波，再作用于内部测度。$z$ 作为参数，可以先在外部固定正值。若在 $p$ 上代入 $z$ 的光滑函数，按正紧片上的光滑向量版本读取。左边只表示在两槽均类空的开集内取核。此处无多项式余量。证明关键是相对位置的过去锥限制**在横向远离零时**可与整光线积分交换。因此一开始留出的余量在 $\lambda,q$ 两变量上同时是多项式，允许先乘 $q$ 的固定高次幂。

## 带高次横导数的限制

取两应力共同基点 $X$，写相对点 $x=s n+u\bar n+y e$。保留全部输出的真空向量分布
$$
   D(x,X)=[T_{nn}(X+x),T_{nn}(X)]\Omega .
$$
先对未收缩张量在 $x$ 分过去和未来，$D=R_0^+-R_0^-$，用[角稿](../global/angle.md)的 Schwartz 向量分布及任意固定有限阶的 Taylor 扣除。具体在除去零的 $x$ 上按两锥的齐次分割取过去份，Taylor 扣除以近原点光滑窗对 $x$ 作，$X$ 不动。扣除阶数取比分布阶及维数之和更大即可在二进环上绝对求和，点支撑差分配到另一份。该分裂在共同平移下协变，暂无需 Lorentz 协变。对总动量正能量紧带，$R_0^+$ 与[物理过去分裂](output.md)之差支在 $x=0$，故为相对动量的多项式。这里两个过去分裂都先除以共同单位，或都保留原单位。

取 $n=n(\theta)=(1,\cos\theta,\sin\theta)/\sqrt2$，$e=(0,-\sin\theta,\cos\theta)$，在一个小角区间内作光滑紧平均。对于某个充分大的固定整数 $d$，可用
$$
       \partial_y^d g(\theta,u,y)\,\chi(s/S)\,\varphi(X),
                             \qquad S\longrightarrow\infty         \tag{2}
$$
读任一上述原始向量分布。$g$ 为角紧支、余变量 Schwartz 函数，$\chi$ 光滑紧支且近零为一，$\varphi$ 为 Schwartz 测试。极限仍为关于 $g,\varphi$ 的连续分布。

理由与 [08 角平均](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)相同，这里补足 $q=0$ 的处理。令 $k=\lambda n+\beta\bar n+q e$。固定 $\beta$，$(\theta,\lambda,q)\mapsto k$ 的 Jacobian 模为 $|q|/\sqrt2$。逆向读法为 $\beta=k\cdot n,\ \lambda=k\cdot\bar n,\ q=-k\cdot e$，角变量在两枚单调片上由 $\beta$ 定出。故 (2) 在动量上先以固定 $\beta$ 的密度
$$
 \sum_{\theta:\,k\cdot n=\beta}
       \frac{\sqrt2\,(\pm i q)^d}{|q|}
              \widehat g(\theta,\lambda,q)\, n^{\otimes4}
$$
读出，后对 $\beta$ 乘 $S\widehat\chi(\pm S\beta)$ 积分，号按 Fourier 配对。固定有限阶 $m_0$ 的 $k,\beta$ 导数，每次隐微分至多多付 $|q|^{-2}$ 及固定次数的坐标多项式（$|q|\le1$）。故 $d>2m_0+4$ 足使每一阶在两根合并处连同导数延零。也在空间动量为零处成立，可用 $|q|\le|\mathbf k|$ 和这些一致的导数上盖。对 $|q|>1$ 只付多项式。因 $|k|\le C(|\lambda|+|\beta|+|q|)$，固定数目的加权半范数至多按 $\beta$ 多项式增长。取 $m_0$ 超过原向量分布所需阶数一阶，故可在相应半范数取 $\beta=0$，这给 (2)。以下可随时提高初选的 $d$，只须有限次。

## 先取整光线

令 $\eta_\delta(u)=\eta(u/\delta)$，$\eta$ 光滑，在 $u\le-2$ 为一，在 $u\ge-1$ 为零。把 (2) 中的 $g$ 改为 $\eta_\delta g$，先读 $D$ 的整光线。对于每个 $\delta>0$，由[通量矩阵](../global/angle.md)在转移 $q\ne0$ 得到 $H_f(u)$ 乘第二枚应力的真空波，反顺序为零。视 $q$ 为横向 Fourier 变量，$H_f=b A(q)e^{iqY}$，$Y=i\partial_v$。故输出横动量 $v$ 来自输入 $v-q$，输入法向动量为
$$
                 a_i=\frac{m^2+(v-q)^2}{2b}.
$$
相对 $u$ 的相位为 $e^{i(a-a_i)u}$，再乘测试在 $u$ 的窗。公式中的常数与[色散稿 (1)](../../20261211-ising-c4-08-even-spectrum/ward/dispersion.md)相同。初始可限制 $q$ 离零。去掉该限制时，带 $q^d$ 的角密度对删去 $|q|<\epsilon$ 的光滑截断仍在前述有限阶半范数收敛。算子一侧则用以下直接上盖。

设 $g_q$ 是 $g$ 的横向 Fourier 变换。对任意 $N$，
$$
 \left|\int e^{i(a-a_i)u}\eta_\delta(u)g_q(\theta,u)\,du\right|
                     \le\frac{C_N(1+|q|)^{-N}}{1+|a-a_i|} .          \tag{3}
$$
用一次分部及阶跃导数的一次范数即可。对 $a$ 的固定阶导数同样成立，且逐点及在 $a$ 的紧段上随 $\delta\downarrow0$ 收敛。式 (3) 乘 $b^3 J_c$ 是底层质量输入。它在每个 $b,v$ 上的质量二次范数，去掉 $b^3$ 后至多 $C_N(1+|q|)^{-N}(1+b)^{1/4}(1+|a|)^{1/4}$。确实 $a_i\le2(1+|a|)$ 的质量长度至多 $C\sqrt{b(1+|a|)}$，其余以 $(1+m^2/(2b))^{-1}$ 上盖。由同样界及支配收敛，固定 $b,v,q$ 和有限 $a$ 区间下在质量二次空间收敛。

为将 $a=(M^2+v^2)/(2b)$ 用回输出，先在 $0\le a\le L$ 分成单位段。对每段在稍大区间展开光滑化 Fourier 级数，用 (3) 的两次 $a$ 导数给绝对可和的输入范数界，作用 $A(q)$ 后再乘输出 $a$ 的相位及截断。输出能量 $\le L$ 下 $b\le C L,\ |v|\le C L$。按 $db\,dv/b$ 积分，$b^3$ 使零端可积，总代价至多为 $L\ge1$ 的固定多项式；对 $q$ 可取任意 $N$。故用 $\widehat\varphi(p)$ 迅降即可先去输出能带限制再得 $\delta\downarrow0$ 的强极限。这里在偶输出的真空部分，$q\ne0$ 的跳跃为零，直接略去。其余按[无零质量](../massless/README.md)或在 $b>0$ 的表示先行计算。本段也说明了 (2) 对 $\eta_\delta D$ 的读数在去掉 $\delta$ 以后连续依赖原来的 Schwartz 测试。

此极限在 $q\ne0,z>0$ 上的正频率核正是 (1) 右侧。用 $e^{-i\lambda u}$ 的约定，半轴积分给 $1/(m^2+z)$ 的分母。校准常数时在 [08 色散 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/dispersion.md)把第二槽真空波 $a_i^2c(r,m)$ 换成 $b^2 c$，故 $D_m^2 c(r,m)$ 换成 $4b^4 c$。原稿的 $\chi_{\rm reg}=8r^2 v_r$ 在[实际振幅](output.md)中贡献 $r^2 A(q)v_r$，所以这里给 $b^4 A(q)J_c[1/(m^2+z)]/2$。正 $z$ 紧段可先给负半轴加指数阻尼，随后按 (3) 或该正分母去掉。

## 后取整光线时的误差

比较用 (2) 读 $R_0^+$ 和上节的极限。若测试避开 $u=0$，由过去锥支撑直接相同。以下只需取 $g$ 紧支且在 $|y|>c>0$，$\varphi$ 紧支。对充分小的 $\delta$，差在 $|u|\le 2\delta$ 的过去锥内，故 $s\le-c^2/(4\delta)$。在此处 $R_0^+=D$。可在原始时空测试上将差改为取
$$
 \partial_y^d g(\theta,u,y)\,\zeta(u/\delta)\,\rho_-(s)\,
                            \chi(s/S)\,\varphi(X)                    \tag{4}
$$
配对 $D$，其中 $\rho_-$ 光滑，$s<-2$ 为一且 $s>-1$ 为零，$\zeta$ 紧支光滑，在负半轴等于 $1-\eta$。因 $s<0$ 时 $u>0$ 上 $D$ 也消失，延拓选择任意。该改写在 $S$ 有限时已经成立。

固定角小片，在 $\{u<0<s\}$ 内取共同有严格余量的小菱形，深到与 $\operatorname{supp}\varphi$ 的相对坐标也有同样余量。取该小菱形中经 Poincaré 磨光的有界算子 $C$。在 (4) 支撑上 $C$ 与两枚应力都类空，因 $|u|\le C_\zeta\delta$、$s\le-1$。因此与 $C\Omega$ 的配对可用
$$
 \langle T_{nn}(X+x)\Omega,C^*T_{nn}(X)\Omega\rangle
   -\langle T_{nn}(X)\Omega,C^*T_{nn}(X+x)\Omega\rangle              \tag{5}
$$
读取。每项均只用两端真空波和 $\|C\|$。允许加有界中心标签。

对位于 $X+x$ 的一端，以 $(a_1,b_1,k_1)$ 记其真空动量。时空 $x$ 的 Fourier 核有一致上盖
$$
          C_N\,\delta\, b_1^{-1}
                 (1+\delta a_1+b_1+|k_1|)^{-N},\qquad b_1>0.        \tag{6}
$$
法向窗宽 $\delta$，横窗固定；纵窗先作一次分部，之后任意阶导数的一次范数统一于 $S\ge1$。在 $a_1$ 的一枚二幂带 $L\le a_1\le2L$，$L\ge1$，及最低带 $0\le a_1\le1$（取 $L=1$），(6) 乘 $b_1^2c$ 后的向量范数至多
$$
                    C_N\,\delta\,L^{1/4}(1+\delta L)^{-N}.
$$
在 $db_1\,dk_1\,dm_1/b_1$ 中只需用质量长度 $m_1\le2\sqrt{b_1 L}$。对另一端 $(a_2,b_2,k_2)$，$b_2^2 c$ 乘 $(1+a_2/L)^{-m}(1+b_2)^{-m}(1+k_2^2)^{-m}$ 的范数至多 $C_m L^{1/4}$，取固定充分大整数 $m$，同理对 $a_2$ 的更高带求和即可。

说明这两份范数上盖可以直接相乘。共同平移给 $\widehat\varphi(\pm(p_1-p_2))$。给第二端插入上述三个衰减时，把对应的倒数多项式写作 $a_1/L,b_1,k_1$ 及差动量的有限单项和，系数对 $L\ge1$ 一致有界。前几项由 (6) 和 $a_1$ 带支付，差动量只把 $\varphi$ 换成有限阶导数。再作共同平移积分，两端的额外相位都是酉，只有这些导数的一次范数。由此未对 $C$ 的动量核作任何点态假设。两项绝对值求和至多
$$
       C\|C\|\sum_{L=1,2,4,\ldots}\delta\sqrt L(1+\delta L)^{-N}
                               \le C'\|C\|\sqrt\delta .              \tag{7}
$$
该界一致于角片和 $S$。令 $S\to\infty$ 再令 $\delta\downarrow0$，两份待比较的极限都是 Hilbert 向量，且对全部这些 $C\Omega$ 配对相同。由小菱形循环性可知二者相等。有限多个角片的分割即可任意移动方向。

## 消去剩下的联合多项式

故 (2) 所见差作为 $g$ 的分布只支在 $u=y=0$，允许角测试与共同平移测试任意。由 Schwartz 连续性，过到 $\lambda,q$ 后为联合多项式，系数可以是角和总动量上的分布。把总动量限到严格类时紧带，用物理分裂代替 $R_0^+$ 只增添另一份联合多项式。于 $q\ne0,z>0$，限制与普通代入一致，由[无跳跃开集去磨光](../chart/hard.md)或逐行的[类时参数](../global/angle.md)均可。按原单位记 (1) 两端之差为 $P$。所以
$$
                       q^d P=\sum_{m,j} A_{m j}\lambda^m q^j .       \tag{8}
$$
可把总动量与角度先限到紧小片。右侧系数在开集上能用有限个测试抽出，故也可按该片的向量读。这里没有断言接触在原来没有取整光线的分布中也只支于这一点。

取 $q=Qx,\lambda=Qw$，$1<x<2$、$|w|$ 在足够小的固定开区间。因 $b>0$ 且总动量有界，$z\asymp Q^2$。物理项由[硬界](hard.md)及[去磨光](../chart/hard.md)为 $o(Q^2)$。右侧质量波为 $O(Q^{-3/2})$，允许输出代入 $z$，因为关于 $z/Q^2$ 的固定阶导数同阶，使用上节绝对收敛 Fourier 级数分离的论证。于是 $A_{mj}$ 只在 $m+j\le d+1$ 保留。

反向在 $\lambda$ 的一段固定正开区间内令 $q\to0$，令 $2b\lambda-M^2$ 一致为正。用 $n n=k\odot(n/\lambda-qe/\lambda^2)+q^2ee/\lambda^2$、[单槽 Ward](contact.md#记号和输入)及[软谱估计](soft.md)，得到
$$
       \mathcal U_{nn,nn}
          =\tfrac14\left(\frac{b}{\lambda}
                       +\frac{q(v-q)}{\lambda^2}\right)b^2 c+o(q).
$$
第二槽由 $\bar n\bar n$ 换成 $nn$ 不影响软界，其极化在所用片上光滑。具体在 $q$ 固定时，$(\lambda,\theta)$ 到 $\mathbf k=(\lambda/\sqrt 2)(\cos\theta,\sin\theta)+q(-\sin\theta,\cos\theta)$ 的 Jacobian 模是 $\lambda/2$，一致离零。$k^0=\lambda/\sqrt 2=\sqrt{|\mathbf k|^2-q^2}$，且 $e\cdot K_0=-q$。所以对 $\lambda,\theta$ 的测试直接给[软谱估计](soft.md)所需的两个空间变量测试。输出没有角动量求和问题，可先用与 $n$ 无关的任意有界能量向量作测试，另乘固定紧谱片，再用 Hilbert 空间对偶。

而 (1) 右侧在 $q=0$ 也给 $b^3 c/(4\lambda)$，对分母求导给 $b^2 v c/(4\lambda^2)$。$A(q)$ 不给一次项。事实上 $J_c[1/(m^2+z)]$ 在 $\Lambda$ 域，由 [08 的 Neumann 长度比较](../../20261211-ising-c4-08-even-spectrum/parabola.md#投影比较)，或直接用该质量波的偶光滑延拓及其一阶导数可积于平方范数。共同谱的零质心和 $|(A(q)-1)/q|\le\Lambda$ 给强导数零。对 $z$ 的有限阶导数同理，故在所用的正紧段及输出代入后仍成立。

所以 (8) 左侧为 $o(q^{d+1})$，而右侧对 $q$ 至多 $d+1$ 次。这在开 $\lambda$ 段上清空 (8) 全部系数，证明 (1)。

## 核验范围

(7) 用了两枚**同向**的 $T_{nn}$。换成 $\bar n\bar n$ 或迹会在第二份真空范数多付法向动量的正幂，不能直接沿用。全篇使用真实通量、物理 Ward、严格次二次硬界和角平均。已逐段自查 (2) 的 Jacobian、(3) 的低 $b$ 代价、(7) 的两份真空谱指数和 (8) 的软、硬两端，尚待独立复核。可由张量守恒反演混合迹槽。
