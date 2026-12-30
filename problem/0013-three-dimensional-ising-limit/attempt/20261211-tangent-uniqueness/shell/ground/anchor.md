# 用一次虚位移的磁点系数补齐同半径判据

固定题定临界原格和轴距一二点归一。采用 10 的[同半径条件 (1)](../../../20261211-ising-c4-10-replica-coupling/orbit/tangent.md)、本端[倾斜首态 (1)–(4)](tilt.md)及所列候选输入。另用 t16w [磁质量与长度支撑 (1)–(2)](../../../20261211-conformal-locality/light/scalar.md)、[纯幂二点的整场选择](../../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)与 02 [磁标量 (3)–(5)](../../../20261211-ising-c4-02-entropy/scalar.md)。t17r 提出只比一处幅度，以下给出具体证明。仍有待证输入，未完成 C。

## 单点条件

仍写 $d\in(1,3/2)$，$K(R)=R^{-d}$，$\delta=(d-1)/2$，$w_r=(2r)^{-d/2}v_r$。沿用[倾斜稿](tilt.md)的记号，$r^2-l^2=2,\ l>0$，$z_\epsilon=U_\epsilon e^{lP}w_r$。记 $\xi(0)$ 为实时间原点磁场的真空向量分布，规范为 $\langle \xi(0),u_s\rangle=s^{-d}$，$u_s$ 是正高度为 $s$ 的磁点预测。设
$$
                  A_r=\langle \xi(0),e^{lP}w_r\rangle .
$$
这是 $F_r(x)=\langle \xi(0),\tau_{x,0} w_r\rangle$ 在 $x=-il$ 的解析值。实轴核为径向实函数，故 $A_r$ 为实数，换 $+il$ 相同。下面证明，在上述同半径假定下
$$
 \boxed{\begin{gathered}
       \limsup_{r\to\infty}|A_r|\le 2^{-d/2},\\
       \limsup_{r\to\infty}|A_r|\ge 2^{-d/2}
              \quad\Longrightarrow\quad
       X\text{ 的整场律具有维数 }d/2\text{ 的尺度律}.
 \end{gathered}}                                                      \tag{1}
$$
故在每条切线上只要同半径假定及第二行的幅度下界，即得完整 C。特别可用不带绝对值的下界。反向在尺度律下，[首态识别末节](selection.md#回到全律与反向)给 $w_r=u_r$，此时有 $A_r=2^{-d/2}$ 以及 10 的同半径条件。此判据没有要求原格单位是纯幂。

## 点配对及极限

在内部空间 $\mathcal K$ 中记 $I:L^2(d\rho)\to\mathcal K$ 为单磁等距嵌入，$\rho(dm)=c_d m^{2\delta-1}dm$，$c_d>0$ 按磁二点规范选择，$M$ 作用于磁波即乘 $m$。置
$$
           H_0=\int_0^\infty e^{-m^2}\,d\rho(m),\qquad
           C_0=2^\delta H_0 .
$$
原点磁波在外坐标 $b,k$ 处为 $\Phi=I1$，其配对对内部质量一次图连续，因 $\int (1+m^2)^{-1}d\rho<\infty$。在全空间用
$$
            (1+A)^s(1+|k|)^n,\qquad \delta/2<s<1/2
$$
的图，$n$ 取足够大，则原点也在图对偶。确实对偶范数平方由
$$
  \int_{\mathbb R}\frac{dk}{(1+|k|)^{2n}}
   \int_0^\infty \frac{db}{b}\int
     \frac{d\rho(m)}{(1+b+(m^2+k^2)/(2b))^{2s}}
$$
的常倍控制。舍去 $k^2$ 后内积分是 $C b^\delta(1+b)^{\delta-2s}$，可积。由[倾斜 (2)](tilt.md)的能量和横动量矩，Hölder 给该图中 $z_\epsilon$ 一致有界。对每个固定 $r$，水平解析也使 $F_r$ 在 $|\Im x|<r$ 有意义，因 $e^{lP}w_r$ 在更宽的位移段有能量半图。点配对随实推进不变，可直接在磁谱作 $b$ 变量换元。因此沿任一 $z_\epsilon\rightharpoonup z$，
$$
                       A_r\longrightarrow\langle \xi(0),z\rangle .
                                                                    \tag{2}
$$
这里右边用弱图收敛，不是按普通范数插入一个点场。

写[倾斜 (4)](tilt.md)的极限为 $z(b,k)=e^{-b-k^2/(2b)}b^\delta v(b)$。对几乎每个 $b$ 有 $v(b)\in\operatorname{Dom}M$。对所有这样的 $b$，
$$
        \langle\Phi,v(b)\rangle=C_0\,q,\qquad
        \langle\xi(0),z\rangle=2^{-d/2}q                             \tag{3}
$$
其中 $q$ 为常数。先证明首式与 $b$ 无关。取偶 Schwartz 函数 $\chi$，$\chi(0)=1$，Fourier 支撑在 $[-1,1]$。$\Phi_j=I[\chi(m/j)]$ 在 $M$ 一次图的对偶中趋 $\Phi$，$\|\Phi_j\|=O(j^\delta)$，由长度支撑，$\Phi_j$ 在 $\Lambda\le j^{-1}$。对 $b>c>0$，$v(b)-v(c)=(e^{-(b-c)\Lambda^2/2}-1)v(c)$。故该差与 $\Phi_j$ 的配对为 $O_{b,c}(j^{\delta-2})$。证毕。第二式可对照
$$
       u_{\sqrt2}(b,k)=e^{-b-k^2/(2b)} I[e^{-m^2/(2b)}],
       \qquad
       b^{-\delta}\langle\Phi,I[e^{-m^2/(2b)}]\rangle=C_0 .
$$
两者的点配对只差同一常数倍，积分绝对收敛由 (2) 前的图对偶计算给出。这里没有假定质量嵌入的像对 $\Lambda$ 不变。

## 在每个长度区间上作有常数的比较

在参考长度空间也用同一测度 $\rho(dR)=c_d R^{2\delta-1}dR$。按 02 的磁标量公式，取酉对合 $\mathcal B$，
$$
 \mathcal B[e^{-t m^2}](R)=(2t)^{-\delta}e^{-R^2/(4t)},
     \qquad L=I\mathcal B^*,\qquad
     \mathbf1_{\Lambda>S}L\mathbf1_{R\le S}=0\quad(S>0).             \tag{4}
$$
这是 02 稿在转移幂权后的规范。支撑式仅需当前切线二点已纯幂，见 t16w 整场选择稿第一步。光向坐标同时改为 $u,v$ 各除 $\sqrt2$，抛物线两侧的系数同改，内部长度不变。

定义相容的向量和标量分布函数
$$
   c_S=\mathbf1_{\Lambda\le S}e^{b\Lambda^2/2}v(b),
                          \qquad N(S)=\|c_S\|^2\quad(S>0).
$$
它与 $b>0$ 无关。对 $S'<S$，$c_{S'}=\mathbf1_{\Lambda\le S'} c_S$，故 $N$ 右连续，按 $\Lambda=0$ 的投影质量允许有原点原子。则
$$
 \boxed{\qquad
     \langle L\phi,c_S\rangle
         =q\int_0^S\overline{\phi(R)}\,d\rho(R),\qquad
     N(S)\ \ge\ |q|^2 \rho([0,S]) ,
        \quad \phi\in L^2([0,S],\rho).
       \qquad}                                                       \tag{5}
$$
关键在末端 $b\downarrow0$。取[倾斜 (4)](tilt.md)给出的一列 $b_j\downarrow0$，$\|Mv(b_j)\|\to0$。先令 $\phi$ 光滑紧支于 $(0,S)$，$g=\mathcal B^*\phi$。则
$$
      g(0)=C_0^{-1}\int\phi\,d\rho,\qquad
                    (g-g(0))/m\in L^2(\rho) .
$$
可用核 $C_0^{-1}{}_0F_1(\delta;-(mR)^2/4)$ 计算 $g$。为核对这一步，将核与 $e^{-t m^2}$ 逐项积分，Gamma 积分给 (4)。$R$ 在紧集，级数绝对值的 Gaussian 积分有限，所给核在 $m$ 上至多线性增长，见[长度截断 (3)](../../../20261211-conformal-locality/escape/length/upper.md)。与全部 Gaussian 的配对相同，按 Laplace 唯一性即为 $g$。零附近 $g(m)-g(0)=O(m^2)$，无穷端用 $g\in L^2$ 和 $\delta<1$。于是
$$
  |\langle I g,v(b_j)\rangle-
                \overline{g(0)}\langle\Phi,v(b_j)\rangle|
       \le \|(g-g(0))/m\|_{L^2(\rho)}\,\|M v(b_j)\|\to0 .
$$
左侧首个内积也等于 $\langle L\phi,e^{-b_j\Lambda^2/2}c_S\rangle$，由 (4)。这证明 (5) 的首式，稠密延到所有 $\phi$。因此 $c_S$ 向 $L L^2([0,S],\rho)$ 的正交投影恰为 $qL\mathbf1_{[0,S]}$，得下界。

## 从一次幅度取等到尺度律

对每个 $b>0$，由非负函数的分层积分和 (5)，
$$
   \|v(b)\|^2=\int_0^\infty 2bS e^{-bS^2}N(S)\,dS
      \ge |q|^2 H_0 b^{-\delta}.
$$
右边恰是 $|q|^2 b^{-2\delta}\|I[e^{-m^2/(2b)}]\|^2$。将两边乘以 $e^{-2b-k^2/b}b^{2\delta}$ 再对 $db\,dk/b$ 积分，得
$$
       |q|^2\|u_{\sqrt2}\|^2\le\|z\|^2
              \le \liminf_{\epsilon\to0}\|z_\epsilon\|^2
              =\|u_{\sqrt2}\|^2 .                                   \tag{6}
$$
因每条列都有弱聚点，这已证 (1) 第一行。若第二行的下盖成立，取一条达到上极限的子列，(2)–(3) 给 $|q|=1$。于是 (6) 每处取等，(5) 中的下盖也在所有 $S$ 取等，否则右连续性使某段分层积分严格。故
$$
       c_S=q L\mathbf1_{[0,S]}\quad(S>0).
$$
用相容性，先对各内部谱阈值作用于这些向量，再作线性组合与二次闭包，得到
$$
                  \mathbf1_{\Lambda\le S}L=L\mathbf1_{R\le S}
                                 \qquad(S>0).                       \tag{7}
$$
特别 $z=q u_{\sqrt2}$，达到该弱极限的子列强收敛。又 (7) 给磁波上完整的长度型等号，按 t16w [整场选择第一步](../../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)，该切线为尺度固定点。逐条成立后可用 07 [共轭](../../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得全部 C。

不曾用异半径首态之间的核，也不要求弱聚点有非零范数。若 $|q|<1$，(5) 允许长度谱内额外的正交分量，(6) 也允许弱极限的范数亏损。这是此处仍需解决的具体余量。
