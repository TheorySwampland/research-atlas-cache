# 允许任意热倾斜后还必须满足的谱约束

## 1　一个比面积更弱的起点

沿用[三球 (8)](quotient.md)、[两壳 (1)](triangle.md)、[分离模板第 2–5 节](area-loss.md)、[平面制备 (1)–(2)](normal.md)的候选前提。$T_{N,L}$ 限于去常数、磁翻号偶、立方不变部。$Q_N$ 正交去掉[两壳稿](triangle.md)的实际热预测 $E_N$。记
$$
          m_{N,L}=\|Q_{LN}T_{N,L}Q_N\| .
$$
$h,j,a$ 如该稿。由拿内热单位向量与任意垂直单位输入作外积，
$m_{N,L}\le a_{N,L}/h_{N,L}$。本稿只试图使用
$$
 \limsup_{N\to\infty}\max_{L=2,3}\frac{m_{N,L}}{j_{N,L}}\le1 .
                                                                    \tag{1}
$$
这容许内热正交方向的输出在外热方向上有任意分量。也可将两个分母都换成 $L^{-3}$。本稿没有证明 (1)。

**结论（纸面候选）。** 若 (1) 成立而 C 失败，则有一枚非空紧的全伸缩不变集 $M$，与固定集不交。在 $M$ 的每一条轨道上，记物理单位下
$$
    b(r)=\langle\Theta(0)\Theta(rn)\rangle,\quad
    f(r)=\langle\Theta(0)\epsilon(rn)\rangle,\quad
    K(r)=\langle\epsilon(0)\epsilon(rn)\rangle,\quad n=e_3 ,
$$
$\epsilon$ 为热标，$K(1)=1$。有下列限制。

* $f$ 不变号且处处非零，$|f|/K$ 处处严格递减，导数严格负。更强地有下文 (5) 的积分恒等式。
* 在 $M$ 上不可能有一条轨道使某个 $1\le d\le2$ 满足
$$
    \frac{\sup_{r>0} r^{2d}K(r)}
         {\inf_{r>0} r^{2d}K(r)}<\frac{1029}{1000} .                    \tag{2}
$$
  分母要求正，分子有限。同一个严格门槛也适用于任意长的对数窗口，见第 5 节。若 $d$ 较小，可以把门槛明显提高。
* 因而若原格的热两点只有一个正规的幂指数且固定倍率比有极限，(1) 即足够 C。只知道对数斜率的长时间平均存在不够这里的论证。也可以在 (1) 之外仅排除下文第 5 节给出的持续波动。完全不需要检验剪切的反向预测误差。

这里的严格常数来自三维反射正性给出的质量谱和平面检测。用分离点处的 $f^2<bK$ 会丢掉它。

## 2　取共同的极值集

实际切线上的量沿用同一字母。用 $P_r$ 记球面预测，固定场的物理单位，定义
$$
 \begin{aligned}
    E_r &=P_r\epsilon,\qquad Z_r=P_r\Theta,\\
    c(r)&=\langle Z_r,E_r\rangle/\|E_r\|_2^2,\qquad
    V_r=Z_r-c(r)E_r,\qquad D(r)=\|V_r\|_2^2 .
 \end{aligned}
$$
$w(X)=\sqrt{D(1)}$ 连续，在固定集为零，在非固定集为正。$u(X)=\sqrt{U(1)}$ 是[两壳稿 (4)](triangle.md)的剪切单位，正且有一致上下盖。按三球稿和两壳稿的强收敛，(1) 给每个 $X$ 上 $m_L\le j_L$。由 $Q_R T_{r,R} V_r=V_R$，同[两壳稿 (17)](triangle.md)得到
$$
             (w/u)(\sigma_{\log L} X)\le (w/u)(X).
$$
第二版使用 $w$ 本身。若 C 失败，取一枚非固定切线，沿负时间作长时间平均，由整段 $\log2$ 的紧性，其极限概率的支撑 $M$ 上 $w/u$ 有共同正下盖。该概率连续伸缩不变，故两个连续不等式在支撑上同时取等，在所有起始半径成立。

于是商算子的范数由 $V_r$ 达到，在 $R=Lr$ 有
$$
                 T_{r,R}^* \frac{V_R}{D(R)}
                                    =\frac{V_r}{D(r)} .
$$
确实商等号先给对内热正交补的投影，缺的内热分量本来就是零，因为 $T_{r,R} E_r=E_R$。立方不变部的反向传递即全空间的反向传递。按[平面制备第 3 节](normal.md)的两倍率相容和全轨道平移定理，得到平移旋转不变的球面荷 $\ell$，代表范数 $D(r)^{-1/2}\asymp r^3$，满足
$$
 \begin{gathered}
 \ell(\epsilon)=0,\qquad\ell(\Theta)=1,\qquad\ell(S_{ij})=0,\\
 \langle(\Theta(0)-c(r)\epsilon(0)) A\rangle=D(r)\ell(A)
                     \quad(A\text{ 在半径 }r\text{ 球面}).            \tag{3}
 \end{gathered}
$$
这里没有假设热态反向保持。用[等腰稿第 2 节](bisector.md)的球面短弦取得一枚热点，(3) 给
$$
                            c(r)=f(r)/K(r).                          \tag{4}
$$

## 3　平面制备和守恒给出等式

设
$$
                   \mathcal L h(r)=h(r)+\frac3{r^3}
                                            \int_r^\infty s^2 h(s)\,ds .
$$
本节证明在 $M$ 上
$$
        \boxed{\qquad \mathcal L b(r)=\frac{f(r)}{K(r)}\mathcal L f(r)
                            \quad(0<r<\infty).\qquad}               \tag{5}
$$
注意 $\mathcal L$ 与[两轴谱稿](ferro.md)中同名字母含义不同。$b(r)\asymp r^{-6}$ 在 $M$ 一致，由非固定、连续性、换单位和紧性。反射正性给 $|f(r)|\le\sqrt{b(r)K(r)}$，热滑动上盖使尾积分收敛。

先取该不变概率的典型 $X$ 和[平面制备 (1)–(2)](normal.md)的 $A$。由 (1) 的全低荷匹配，$\ell(A)=0$。将其抬至以 $Rn$ 为心、过原点的球面。远端用 $\Theta(Rn)-c(R)\epsilon(Rn)$，其比例小球外代表仍有 $O(R^{-3})$ 上盖，由 (4) 和热预测。故[平面制备 (6)](normal.md)证明中的同一误差界配合 (3) 给
$$
       R^6\langle(\Theta(Rn)-c(R)\epsilon(Rn))S_{33}(0)\rangle
                                      \longrightarrow0 .
$$
对任意标量 $\phi$ 与应力，用分离守恒或[轴向 (3)–(4)][axis]的同一积分，得
$\langle\phi(Rn)S_{33}(0)\rangle=-\mathcal L\langle\phi\Theta\rangle(R)/3$。
故 (5) 的差乘 $R^6$ 趋零。此归一差是换单位后的连续函数，尾部用热滑动幂一致截断。由支撑上的不变性，先对绝对值积分用有界收敛，再用连续性，得在整个 $M$ 上为零，包括全部半径。

### 严格符号

(5) 左边严格正，故 $f$ 无零点。必要时把热单位反号，以下取 $f>0$。写 $D_0=r\partial_r$。由平面反射正性，矩阵
$$
                    H(r)=\begin{pmatrix}b&f\\f&K\end{pmatrix}(r)
$$
有 $-D_0 H(r)>0$。一个直接证明是对非零固定列 $v$，$v^\top H v$ 由两个不等时插入的反射 Gram 给出中点对数凸，由[分离模板第 4 节](area-loss.md)严格正且在无穷远趋零，故导数严格负。在 (5) 用 $(D_0+3)\mathcal L=D_0$，得
$$
    (1,-c)\,D_0 H\,(1,-c)^\top
             =(D_0 c)(\mathcal L f-f) .
$$
括号 $\mathcal L f-f$ 严格正，所以 $D_0 c<0$。这是一条在同一物理单位内成立的方向律。$c$ 有量纲，不是切线紧集上的有界无量纲单调量。

## 4　质量谱的卷积损失

这里不使用 (3)。给 $1\le d\le2$，定义
$$
 a=\frac5{d+2},\qquad l=\frac{2d-1}{d+2},\qquad
 C_*(d)=(1+3/d)a^{-5}l^{1-2d}.
$$
用 $K_+,K_-$ 记 (2) 的分子、分母。本节只要求 $K_+<\infty,\ K_->0$，以及 $b(r)\asymp r^{-6}$，不假设其极限。则
$$
 \limsup_{T\to\infty}
 \frac{\displaystyle\int_0^T
     \left[r^6 f(r)\mathcal L f(r)/K(r)\right]_{r=e^t}\,dt}
      {\displaystyle\int_0^T e^{6t} b(e^t)\,dt}
 \ \le\ \frac{K_+}{K_-} C_*(d).                                   \tag{6}
$$

**质量测度。** 存在半正矩阵测度
$$
             r H(r)=\int_0^\infty e^{-rm}
               \begin{pmatrix}dB&dF\\dF&dA\end{pmatrix}(m).
                                                                    \tag{7}
$$
为免额外引入场的接触延拓，把法向正间隔为 $s$ 的两点在横向大方片上取和再除面积。由相同的反射正性，极限
$2\pi\int_s^\infty rH(r)\,dr$ 在时间加法下为正核。收敛用 $d_->1$，各矩阵元在分离处有界，且该矩阵在无穷远趋零。对任一实线性组合，核的任意步长序列是 $[0,1]$ 上的矩。具体在 $s_0>0$ 取 $a_j$ 为组合在 $s_0+jh$ 的读数，两份 Hankel 矩阵 $(a_{i+j}),(a_{i+j+1})$ 半正，故由 Stieltjes 矩定理有正测度，有界性给支撑 $\le1$。于是各阶前差有交替符号。令步长趋零，按完全单调函数的 Laplace 表示及极化给矩阵正测度。求负导数再除 $2\pi$ 即得 (7)。$m=0$ 无原子。

**第一份损失。** 记 $\mathsf B(t)=r^6 b(r)$，$\mathsf F(t)=r^{3+d}f(r)$，$r=e^t$。在 (7) 对两行分别使用 $e^{-arm/2}$ 和 $e^{-lrm/2}$。因 $a+l=2$，直接由测度 Cauchy 得
$$
       f(r)^2\le a l\, b(ar)K(lr),\qquad
       \mathsf F(t)^2\le a^{-5}l^{1-2d}K_+\,\mathsf B(t+\log a).
                                                                    \tag{8}
$$
在和固定为二的正数中，这一选择使 $a^{-5}l^{1-2d}$ 最小。多出 $a l$ 这一步必须用三维的整面反射正性。

**第二份损失。** $r^{3+d}\mathcal L f$ 是 $\mathsf F$ 加上
$3\int_0^\infty e^{-ds}\mathsf F(t+s)\,ds$。故用 $2uv\le u^2+v^2$ 及 $\mathsf F$ 有界，
$$
 \int_0^T\frac{r^6 f\mathcal L f}{K}\,dt
       \le K_-^{-1}\left((1+3/d)\int_0^T\mathsf F^2\,dt+O(1)\right).
$$
同理 $\int_0^T r^6\mathcal L b\,dt=2\int_0^T\mathsf B\,dt+O(1)$。结合 (8) 及有界时间平移的端点误差得 (6)。

## 5　精确门槛与未决处

有 $C_*(d)\le C_*(2)=(5/2)(4/5)^5(4/3)^3=32768/16875$。单调性直接由对数导数
$2\log((d+2)/(2d-1))-3/[d(d+3)]>0$ 得到，使用 $\log x\ge1-1/x$ 即可。因 $C_*(2)<2$，(5) 与
$$
                       K_+/K_-<2/C_*(d)                             \tag{9}
$$
不能同时成立。特别 $2/C_*(2)=16875/16384>1.029$。

若 $M$ 存在，任取 $\Lambda<2/C_*(2)$ 且 $\Lambda>1$，必有共同有限 $T_\Lambda$，使其上**每个**长度 $T_\Lambda$ 的对数区间和**每个** $1\le d\le2$，$r^{2d}K(r)$ 的最大最小比严格大于 $\Lambda$。否则把越来越长的反例区间移到正中，取 $M$ 中场及指数的收敛子列，按 $K(1)=1$ 归一，分离核连续性在全轴给与 (9) 矛盾的包络。若原格热两点在任一固定倍率的比均有极限，则实际每枚切线上的 $K$ 都是幂，由倍率乘法和连续性即得。这样的一致假设可减弱成每个与固定集不交的非空全伸缩不变紧集至少含一枚满足 (9) 的场。

## 6　非幂情形的正测度方程

不再假设幂包络。对 (7) 中任一测度 $Z$，记
$$
      \mathcal T Z(dm)=dZ(m)+3m\,dm\int_{(0,m]} v^{-2}\,dZ(v) .
$$
在 (5) 中只需对 $B,F$ 用此算子。$\int_{(0,1]}v^{-2}dB<\infty$ 由 $B((0,h])\lesssim h^5$ 即得。$A((0,h])\lesssim h^{2d_--1}$，故 $|F|((0,h])\lesssim h^{2+d_-}$，同样可积。两界由取 $r=1/h$ 和矩阵正性得到。若 $r h(r)$ 为 $Z$ 的 Laplace 变换，则 $r\mathcal L h$ 恰为 $\mathcal T Z$ 的 Laplace 变换。确实交换积分后附加因子为 $3/(rv)+3/(rv)^2$。于是 (5) 强制真实的半正矩阵谱满足
$$
        \boxed{\qquad A*(\mathcal T B)=F*(\mathcal T F) .\qquad}    \tag{10}
$$
这里是正半轴的**加法卷积**。两边先乘任意同一指数截断便有有限总变差，等式由 Laplace 唯一性得出。尤其 $(A*B-F*F)$ 是非负测度，由矩阵正性对两个质量对称化后逐项用算术几何平均。不能同样断言附加两项之差非负，因为 $\mathcal T-I$ 只算在一端。由 (10)，对任意 $s>0$ 还有
$$
 \begin{aligned}
 &(A*B-F*F)((0,s])\\
 &=\frac32\iint_{x+y\le s}
  \left(\frac{(s-x)^2}{y^2}-1\right)
          [dF(x)dF(y)-dA(x)dB(y)] .
 \end{aligned}                                                     \tag{11}
$$
这给出对低质量段的限制，不涉及更高质量。即使 $f$ 保号，$F$ 作为测度仍可能变号。当前没有排除正矩阵测度仅靠非均匀的质量分布满足 (10)。

**与剪切稿的联系。** [平面制备 (6)](normal.md)在其反向剪切等号下给 $r^6(q_0-q_2)=O_X(r^{-\zeta_X})$ 于长距固定尾。精确端点恒等式为[轴向 (5)–(6)][axis]，其中 $Y$ 的变化不能直接丢弃。相反，本稿用 (1) 先保证反例中一定有一个避开固定集的紧集 $M$。然后只靠单一零面信息把所有热倾斜压进 (5)。在持续运动上，剪切反向等号或热幂包络任取其一都已足够。在非幂情形，(7) 的正性还没有给出独立于热窗振荡的严格损失。(1) 的原格上界也仍未证。

[axis]: ../../20261212-ising-trace-ward/axis.md
