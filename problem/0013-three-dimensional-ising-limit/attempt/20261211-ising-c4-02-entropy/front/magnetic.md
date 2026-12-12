# 单磁输入的同向光线无需减项

Lacia，`ising-02`。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，轴距一二点为一。下列为同题手稿的条件推导，待独立复核。采用 08 的[实时间应力](../../20261211-ising-c4-08-even-spectrum/operator.md)、[整光线通量与因果限制](../../20261211-ising-c4-08-even-spectrum/ward/causal.md)和[刚性荷](../../20261211-ising-c4-08-even-spectrum/ward/charge.md)，t16w 的[磁点型 (2)](../../20261211-conformal-locality/shellflux/point.md)和[磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)，本端的[逐条剖面](../balance/ward.md)及[真实长度](../review/orbit.md)。参考 07 的[同向两应力](../../20261211-ising-c4-07-radial-comparison/metric/parallel.md)方法。第二槽换成翻号奇的磁点后，零向因子 $b^2$ 不在这一槽，需要另核低动量。好处是大动量的扣除只到常数。没有使用两应力的二阶度量响应或预设双 Ward。

## 约定及结论

取 $2du\,dv-dy^2$，$p=a n+b\bar n+v e$，这里在动量式中 $v$ 表横动量，$n,\bar n$ 是相反空间方向的未来零轴，$n\cdot\bar n=1$，$e^2=-1$ 与两轴正交。令 $D_{\mu\nu}(x)=[T_{\mu\nu}(x),X(0)]\Omega$，按球壳和能量投影的型读。相对 Fourier 因子为 $e^{-ik\cdot x}$。选 $D=D^+-D^-$ 的闭过去、未来锥分裂，记
$$
              \mathcal U_{\mu\nu}=-i\,\widehat D^+_{\mu\nu},
       \qquad k^\mu\mathcal U_{\mu\nu}=p_\nu\,\mathbf x,\qquad
                   \mathbf x=X(0)\Omega .
$$
$\mathbf x$ 按正质量、能量紧片读取，下文即磁质量常波 $J1$。此处采用只有平移作用的标量接触约定，比采用 $(p-k)_\nu\mathbf x$ 多一个 $\eta_{\mu\nu}\mathbf x$，也不额外除以四。$\mathcal U$ 在两输入动量均类空时同 $-i\,\widehat D^-$ 一致。

以 $M$ 记输出质量，$m$ 是输入的磁质量自变量。外测度用 $db\,dv/b$，$J:L^2(\rho_X)\to\mathcal K_X$ 为单磁等距嵌入，$\mathbf x$ 与此用同一规范。令
$$
   k=\lambda n+q e,\qquad z=-(p-k)^2=2b\lambda-M^2-2vq+q^2,
   \qquad R_z(m)=\frac1{m^2+z},\qquad A(q)=\int e^{iqx}\,\mu(dx).
$$
则在 $q\ne0,\ z>0$ 有**全部正质量输出**的恒等式
$$
 \boxed{\qquad
                \mathcal U_{nn}(p,k)
                       =2b^2 A(q) J R_z .
       \qquad}                                                       \tag{1}
$$
$A(q)$ 在整个内部空间作用，不先压回单磁。$z$ 若依赖输出质量，先在正紧带外参量上形成向量，再作参数代入。右侧对 $q$ 实强连续，对 $z$ 在右半平面全纯。这里和下文的等式对正质量紧片先按分布，再用给出的代表读取。

还可令 $q\to0$，保持 $n,p,\lambda$ 不动并要求 $z_0=2b\lambda-M^2>0$。写 $D_0=2b\lambda$，$\kappa=\mu(x^2)$ 为真实长度平方，$\Theta$ 指按时空度规收缩。则
$$
 \boxed{\begin{aligned}
      \mathcal U_{ee}(p,\lambda n)
         &=\left(\frac{2v^2}{D_0}-\frac12\right)\mathbf x
                          -\frac{D_0^2}4\,\kappa J R_{z_0},\\
      \mathcal U_\Theta(p,\lambda n)
         &=\left(\frac12+\frac{2M^2}{D_0}\right)\mathbf x
                          +\frac{D_0^2}4\,\kappa J R_{z_0}.
 \end{aligned}}                                                       \tag{2}
$$
在左边先按 $\lambda$、轴向及输出紧片作测试，以实类空侧趋近。若改用 $z_0>0$ 作固定参数，$D_0=M^2+z_0$。例如压到单磁并以 $N$ 记输出磁质量时，
$$
  \boxed{\qquad J^*\mathcal U_\Theta
             =\tfrac12-\tfrac14 B(z_0,N),\qquad
 B(z,N)=-\frac{8N^2}{z+N^2}
          -(z+N^2)^2(J^*\kappa J R_z)(N) .\qquad}                    \tag{3}
$$
$B$ 正是 t16w [负转移预解式 (1)](../../20261211-conformal-locality/light/resolvent.md)的函数。该稿借横动量之差消去常数接触，这里的接触由上述整份 Ward 约定确定。若 $K_X(r)=r^{-2d}$ 且磁压缩为参考质量导数型，则 $B=-4(d-1/2)$，故 (3) 给 $d$，可核对常数和号。

## 分裂与硬界

沿用 07 [能带大动量 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/metric/hard.md)的分裂，令第一槽 $T_1=T_{\mu\nu}$，第二槽 $T_2=X$。说明所需修改。固定能量上界 $B_0$。两序在欧氏相对位置 $(s,\mathbf y)$、$s>0$ 的能带向量记为 $F_s,G_s$。在 $0<R=(s^2+|\mathbf y|^2)^{1/2}<1/8$，
$$
                 \|F_s\|+\|G_s\|\le C_{B_0} R^{-3-\beta},
                    \qquad \beta<3/4 .
$$
将任意单位输出乘回固定欧氏阻尼，在距两点至少一的面读出。两枚分离小壳的有界代表分别至多 $C R^{-3},C R^{-\beta}$，见[分离插入](../../20261211-conformal-locality/stress/separated.md)。$s$ 小而 $R\ge1/8$ 时用固定小壳。一切固定能带、平移导数的增长均至多多项式。这里只用乘积上盖。

在该稿 (2) 的时间半平面公式中将 $J_\pm$ 都改成 $\chi$，即只扣零阶。高低谱抵消、半平面增长与锥支撑的证明逐项成立。具体在 $s<1/B$ 时，$E_\pm-\chi$ 在原点有一次零点，径向积分由 $\int_0^{1/B}R^{-\beta}\,dR$ 支付，低谱各带用 08 能带界及磁点型。$s\ge1/B$ 时高谱仍有相同的指数，时间轴以外的紧支测试上去谱窗仍用该稿的 $e^{-\epsilon g(\omega)}$。故新公式只改点支撑接触的次数。对 $\mathbf k=Q\boldsymbol\xi,\ 1\le|\boldsymbol\xi|\le4,\ |k^0|<cQ$，取 $B=Q/4$，无低谱 Cauchy 项。在 $s\ge L\log Q/Q$ 只见中间能量 $\ge Q-B_0$ 的未扣部分，故 $L$ 足够大时这一部分按紧测试为 $O(Q^{-10})$。$R\le1/Q$ 上一次余项积分为 $O(Q^\beta)$，$1/Q\le R\le1/8$ 的扣项同阶，未扣部分至多另花 $Q^{cL}$，远区由空间 Fourier 测试的迅降控制。缩小 $c$，再用 07 [能带值去磨光 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/chart/hard.md)，得任一预定 $\beta<\gamma<1$ 的强向量界
$$
                         \|\mathcal U(Q\xi)\|\le C Q^\gamma          \tag{4}
$$
于略小的开集，允许任意固定阶归一参数导数。这里暂用未作 Ward 校准的分裂。由于两份分裂只差点支撑多项式，该硬界使差至多为常数。

按 07 [第一槽接触 (1)](../../20261211-ising-c4-07-radial-comparison/metric/split.md#点接触和刚性速度)，第二槽改为标量点，刚性流的作用只有 $-v^\nu p_\nu\mathbf x$，没有指标项。具体对光滑小磁窗先用 08 的刚性荷，去窗在紧输出带用磁点型即可。散度多项式 $ik^\mu\widehat D^+_{\mu\nu}$ 由 (4) 至多一次，常项为 $-p_\nu\mathbf x$，一次系数的反对称部分由转动和推进为零。故用唯一常数对称张量校准到本页约定。此校准不改 (4)，同 07 硬界末节比较两惯性系有共同类空开集，校准后的分裂因此协变。不同输出带的校准亦相容。

## 取整光线再取半轴

现在用 07 [同向两应力 (2)–(8)](../../20261211-ising-c4-07-radial-comparison/metric/parallel.md#带高次横导数的限制)。输入的两槽都取实时间场，在共同基点 $X_0$ 上另有 Schwartz 函数。原始锥分裂在相对坐标原点作固定高阶 Taylor 扣除即可，转为上段的协变分裂只改联合多项式。写相对坐标 $s n+u\bar n+y e$。在一小片零方向上平均，保留 $\partial_y^h g(\vartheta,u,y)$，用 $\chi(s/L)$ 沿整轴去截断。只需把 07 的角平均张量 $n^{\otimes4}$ 换成 $n^{\otimes2}$。其 Jacobian 及单调分片不变，取 $h$ 充分大仍可按任意给定有限分布阶数保留 $q=0$ 的限制。

先在 $u<0$ 上以 $\eta_\epsilon(u)$ 切去 $[-\epsilon,0]$，在 $u\le-2\epsilon$ 恒一。对每个固定 $\epsilon$ 先用整光线条件，$q\ne0$ 时得到 $b A(q)$ 乘磁真空腿，反序为零。矩阵元从有余量菱形的有界代表扩至本项用[任意输出证明](../../20261211-ising-c4-07-radial-comparison/global/angle.md#逐侧式)的角平均与平移稠密性，磁场保能量光滑向量。与 07 (3) 一样，法向积分系数以
$$
  C_N(1+|q|)^{-N}(1+|a-a_i|)^{-1},\qquad
                         a_i=\frac{m^2+(v-q)^2}{2b}
$$
为界，固定次数 $a$ 导数同阶。在磁输入的二次空间，去掉 $b$ 以后的范数上盖为
$$
 C_N(1+|q|)^{-N}\big(1+b(1+|a|)\big)^{1/4} .
$$
分 $m^2\le4b(1+|a|)$ 和其余二幂段，用 $\rho_X([0,T])\le C(T^{2\delta_-}+T^{2\delta_+})$、$0<\delta_-\le\delta_+<1/4$。其余段还可用 $C b/m^2$。余下的一份 $b$ 已足以在 $db\,dv/b$ 积到零。以 $a$ 的单位段 Fourier 级数在作用 $A(q)$ 后代入输出 $a$，在输出能量 $B_0$ 内只花其固定幂。故可去掉小 $q$ 截断及 $\eta_\epsilon$，再按共同基点的迅降去能带，极限在 Hilbert 空间。

若存在 $b=0$ 的额外输出，上一步以通量 $H_f$ 的像解释该处为零。也可从一开始只对 $b>0$ 作能带投影，远盖比较用未投影的极限。任一固定轴的 $b=0$ 在真空正交补没有质量，因为可分性和空间旋转把一条给定的零射线换到不可数条不交射线。奇扇区没有真空。整个论证不用排除奇扇区在全零锥上的谱。

在 $z>0$ 的正紧片，半轴相位给
$$
     (-i)b\int_{-\infty}^0 e^{-i(\lambda-a+a_i)u}du
         =\frac{b}{\lambda-a+a_i}
         =\frac{2b^2}{m^2+z}
$$
取 Abel 边值。这里 $e^{iqY}$ 把横动量从 $v-q$ 移至 $v$，故正是 (1) 的候选右侧。

## 远端和点支撑误差

与直接对过去分裂读整光线相比，余量在 $u=0$。对支在 $|y|>c_0>0$ 的测试，按 07 同向稿 (4)–(6)，远端只需在 $s\le-c_0^2/(4\epsilon)$ 比较，过渡片内可直接用交换子。取同稿的深菱形有界算子 $C$，其与两点都类空，故与 $C\Omega$ 的配对只需用一枚应力真空波和一枚磁真空波。共同平移测试按同稿的有限多项式分配给两端。

具体在第一枚应力的 $a_1\asymp L$ 段，包括 $a_1\le1$，取 $L=1,2,4,\ldots$。用 07 同向稿 (6) 和 $b_1^2 c$，其二次范数上盖为 $C_N\epsilon L^{1/4}(1+\epsilon L)^{-N}$，因 $d\rho_j([0,T])\le CT$。第二枚现在是磁场。对固定充分大的 $m_0$，
$$
 \left\|(1+a_2/L)^{-m_0}(1+b_2)^{-m_0}(1+k_2^2)^{-m_0}
                                      \mathbf x\right\|
                         \le C L^{\delta_+/2} .
$$
确实在 $a_2\le A$ 按 $m\le\sqrt{2b_2 A}$ 估质量，$b_2\downarrow0$ 用 $(b_2 A)^{\delta_-}$ 于平方量，故 $db_2/b_2$ 可积。大 $a_2$ 按二幂段求和。共同平移中两动量的差由测试导数吸收，故余量至多
$$
 C_N\|C\|\epsilon\sum_{L}
             L^{1/4+\delta_+/2}(1+\epsilon L)^{-N}
         \le C\|C\|\epsilon^{3/4-\delta_+/2}.
$$
这对纵窗截断大小一致。两份极限均已是 Hilbert 向量，由小菱形循环性及角片分割，比较成立。故在 $q\ne0,z>0$，两侧差 $P$ 满足 $q^h P$ 为 $(\lambda,q)$ 联合多项式，系数按方向和能带测试。与同向稿 (8) 相同，系数可先在输出紧片由有限个测试恢复。

取 $\lambda=Q t,\ q=Q x$，$1<x<2$，$|t|$ 在固定小开段。此时 $z\asymp Q^2$，右侧由磁谱增长为 $O(Q^{-2+\delta_+})$，关于 $z/Q^2$ 的固定阶导数同阶。由 (4)，多项式总次数至多 $h$。再取 $\lambda$ 在固定正开段，$2b\lambda-M^2$ 一致为正，令 $q\to0$。按 07 [横向软谱 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/metric/soft.md)的证明，$\mathcal U_{ee}=O(1)$。确实只有应力真空波一侧有近极点，另一侧为固定能带间的磁点，正好满足所需有界性。以
$$
                  nn=k\odot(n/\lambda-qe/\lambda^2)
                                      + q^2ee/\lambda^2
$$
和 Ward 读左侧极限为 $b\mathbf x/\lambda$。右侧由 $A(q)\to1$ 强收敛给同值。故 $q^h P=o(q^h)$，消去全部系数，证明 (1)。

## 零向二阶和迹

沿用 07 [双迹稿 (1) 后](../../20261211-ising-c4-07-radial-comparison/metric/trace.md#物理边值)的软界比较。在 $\lambda,\vartheta$ 测试后，$\mathcal U_{ee},\mathcal U_\Theta$ 在 $q\to0$ 有共同两侧极限，且 $q\mathcal U_{e\bar n}\to0$。近极点时只把该稿左乘应力换成能带间磁点，质量测度仍用第一枚应力的谱，在 $m$ 固定紧段积分 $\min(1,|q|/m)^2$ 由线性累积上盖给 $O(|q|)$。其余部分直接用光滑频带。全过程不在 $q=0$ 预设分布限制。

由零质心，$(A(q)-1)/q^2$ 在 $\operatorname{Dom}\kappa$ 强趋 $-\kappa/2$。$JR_z$ 及其 $z$ 各阶导属于该域，因为以单磁余弦支撑分片时可在热波的每一片多用参考长度的平方，得到
$$
          \|\kappa J e^{-t m^2}\|\le
             C t (t^{-\delta_-/2}+t^{-\delta_+/2}).
$$
对 $t$ 积分即得正紧 $z$ 带上所需的一致性及光滑性。依赖输出的参数代入可用同一 Fourier 级数分离。于是在 (1) 展开
$$
 \mathcal U_{nn}
   =\left(\frac b\lambda+\frac{v q}{\lambda^2}
               +\frac{q^2}{\lambda^2}
                           \left(\frac{2v^2}{D_0}-\frac12\right)\right)
                                  \mathbf x
                 -b^2 q^2 \kappa J R_{z_0}+o(q^2).
$$
其中 $A(q)$ 的二阶只作用在固定 $z_0$ 的波上，分母的前两项用 $J$ 等距交织质量。由上节的 $nn$ 展开，$k\odot(n/\lambda-qe/\lambda^2)$ 项恰给首两项，故有 (2) 首式。再用 $2\mathcal U_{n\bar n}\to2a\mathbf x/\lambda$ 和 $2ab=M^2+v^2$，得 (2) 次式及 (3)。

## 版本与范围

采用的 07 同向、单槽、大动量、软谱、双迹与去磨光的 Git blob 短号依次为 `e4c3c1e538dd`、`4f19f7f6035a`、`4b2bab3fff7c`、`0bae6045f52e`、`575190a680b8`、`33093c602ca0`。08 实时间应力、刚性荷与因果限制为 `f0ebc07f1990`、`9cc82c71f435`、`f946d3e9d223`。t16w 磁点、磁质量、负转移预解式为 `848ace860b8c`、`5064b92927dc`、`aa640c3b8e55`。用的是同一增广网上逐条切线的版本。若整光线在任意能带上的输入只按直积分建立，须如本端[有限窗版](../balance/vector.md#时间标签的正规化)保留任意有界中心测试，磁场按轴距一正数换元。式 (1) 的两侧在正紧带的强范数等式先用可数测试取共同满测纤维，再沿同一轨道换单位。伸缩下 Ward 归一是齐次的，因为校准后的分裂只允许唯一的常数修正。没有要求固定轴上全部输出质量的密度。

(2) 没有给第二槽同时趋于零虚度时的强边界，也没有把 $z_0>0$ 任意替换成负实轴边值。由 (3) 和负转移预解式，若每枚切线上正质量各紧带的这份**磁压缩**都与 $z_0>0$ 无关，就有完整 Comparator C。尚未证明该独立性。
