# 不读首态的实磁源判据

ising-10，Lacia。固定[题定原格及完整 C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。采用[无穷远源 (1)–(7)](source.md)、[动量入口 (1)–(8)](inlet.md)、[径向积分 (3)、(5)–(7)](aperture.md)、t16y [长度投影 (1)](../../20261211-scale-rigidity/sphere/project.md)、07 [固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及其候选上游。固定时的反向另用 07 [磁热流 (3)–(5)](../../20261211-ising-c4-07-radial-comparison/ground/arc.md)。本页没有使用原格纯幂假设，也没有独立通审所引长链。

## 两份真实谱

任取题定原格的实际切线 $Y$，$K_Y(1)=1$。使用下列两份实量。

* 磁质量谱 $d\rho_Y(M)$ 由 $K_Y(r)=(2\pi/r)\int e^{-rM}d\rho_Y(M)$ 定义。取 $d$ 在固定闭区间 $I_*=[2\alpha,2\beta]\subset(1,3/2)$ 内，记
  $$
      A_{d,Y}(p)=\frac2\pi\int_0^{\pi/2} (\cos u)^{d-1}
                    \int_0^\infty e^{-M^2\cos^2u/p}\,d\rho_Y(M)\,du .
  $$
  $\alpha,\beta$ 为磁单位 $g=\sqrt K$ 的统一滑动上下幂。可以用任何包含这个区间的 $(1,3/2)$ 内固定紧区间。
* 真面上取 07 的无穷远磁点 $\Lambda_\infty$，$U=(A+C)^{-1}\Lambda_\infty$，其中 $A=D^*D$ 是物理传递生成元，$C=D^*|y|^2D$。$p$ 表水平动量大小，取 $p\ge3$ 上的连续密度
  $$
        m_Y(p)=\frac{1}{p W(p)^2}
           \frac{d}{dp}\langle U,A\mathbf1_{|\mathbf P|\le p}U\rangle,
       \qquad W(p)=\sqrt{2/\pi}\,K_0(p).
  $$
  $K_0$ 是修正 Bessel 函数。$m_Y$ 非增，见高频源稿 (2)。这里的 $U$ 和 $m_Y$ 均由该切线得到，**不取首态**。

设
$$
 \begin{aligned}
     \mathcal T_Y(p)&= m_Y(p)\min_{d\in I_*} 2^{d+1} A_{d,Y}(p)
                             &&(p\ge3),\\
     \mathcal T_Y(p)&=1       &&(0<p<3),\\
     \mathcal E_Y(R)&=\frac14\int_0^1 x^{1/4}\mathcal T_Y(Rx)
                                                        \frac{dx}{x}.
 \end{aligned}
$$
这两份谱只用实际磁二点、无穷远源的二次位置预解和普通水平平移。无须知道带边系数的值、非零性或某条切线的磁指数。

## 结论

有
$$
 \boxed{\quad
     \liminf_{R\to\infty}\ \inf_{Y\text{ 实际切线}}
                                    \mathcal E_Y(R)\ge1 .
       \quad}                                                       \tag{1}
$$
对任何 $R_j\to\infty$、任意实际 $Y_j$，若 $\mathcal E_{Y_j}(R_j)\to1$，则所有 $X_j=(Y_j)_{[1/\sqrt{R_j}]}$ 的聚点都具有整场尺度律。若 $\mathcal E_{Y_j}(R_j)$ 只有上盖，则对每个固定 $q>0$ 有
$$
             \liminf_j\mathcal T_{Y_j}(R_j q)\ge1 .                 \tag{2}
$$
若另有 $X_j\to X$，且 (2) 在一个 $q$ 上取等，仍得到 $X$ 固定。因而对每个只含非固定起点的紧集，(1) 限制到 $Y_{[1/\sqrt R]}$ 属于该集时有共同严格余量。

特别地有以下两个判据，
$$
 \boxed{\begin{aligned}
   \exists\ \text{整场尺度固定的实际切线}
      &\ \Longleftrightarrow\
          \liminf_{R\to\infty}\inf_Y\mathcal E_Y(R)\le1,\\
   \text{完整 C}
      &\ \Longleftrightarrow\
       \forall X\text{ 实际切线},\
         \liminf_{R\to\infty}\mathcal E_{X_{[\sqrt R]}}(R)\le1 .
 \end{aligned}}                                                     \tag{3}
$$
第一行可按 t16w 的[共形提升](../../20261211-conformal-locality/ward/sum.md)及其适用条件得到一条共形切线。第二行的逆向用 07 固定点选择与原格换单位，故包括全正实格距的律与混合矩收敛、非零、正归一化的全部非零弱切线只差正常数。**两行所需的反向上盖都还没有证明。**

## 移动的一枚半径

先取 $\mathcal E_{Y_j}(R_j)$ 有界的列，抽取 $X_j\to X$。按径向积分稿 (3)，$A_{d,Y}(p)\asymp J_Y(p)$ 共同成立，故动量入口稿 (1) 成立。令 $Z'$ 是该稿 (4)–(5) 的弱极限，$C_S$ 是相容截断，$I$ 为实际磁嵌入。按 (8)，
$$
         \langle I F,C\rangle=c_2\overline{F(0)},\qquad
          c_d=\frac1{\sqrt{2\pi}\,2^{d/2}\Gamma(d/2)} .
$$
特别 $c_2=1/(2\sqrt{2\pi})$。这一项没有未知的乘性自由度。

对每个 $q>0$，有
$$
   \|V(q)\|^2\le
         \liminf_j\frac{m_{Y_j}(R_j q)}{2\pi\sqrt{R_j}\,K_{X_j}(\sqrt{R_j})}.
                                                                    \tag{4}
$$
核对与径向积分稿 (5) 的变化。相同的光动量测试 $f$ 支于 $(q,q+\eta)$，极限下盖为
$\sqrt\pi\int f(x)e^{-2x}x^{1/2}\|V(x)\|^2dx$。在原式中用 $(sP)^2\le s^2p^2$，故径向密度乘子的上盖为
$$
         \frac{s^2}{K_{X_j}(r)}
          I_0(2(1-s)p)\,p^2 W(p)^2 m_Y(Rq),\qquad r=\sqrt R .
$$
由于 $p^2 W(p)^2\sim p e^{-2p}$、$sR\to1$，这与该稿取参数二有完全相同的系数。仍从右侧缩向 $q$，得到 (4)。不需比较未加能量权与加能量权的两份密度之差。

取任意 $d\in I_*$，用径向积分稿 (6) 的长度窗 $F_S^{(d)}$，$a_d=1/(2^d\sqrt\pi\,\Gamma(d/2))$。在每个固定 $q$，对概率权 $2qS e^{-qS^2}dS$ 用一次 Cauchy。由于 $\langle IF_S^{(d)},C_S\rangle=(c_2/c_d)n_d(S)$，得
$$
        \boxed{\qquad
           A_{d,X}(q)\|V(q)\|^2
                  \ge a_d^2 c_2^2/c_d^2=\frac{2^{-d-2}}\pi .
          \qquad}                                                   \tag{5}
$$
取等后 $C_S$ 是 $IF_S^{(d)}$ 的同一非零常数倍，于几乎处处的 $S$ 成立。由右连续性与长度支撑，得全部 $0<T<S$ 上的 $\mathbf1_{\Lambda\le T} IF_S^{(d)}=I F_T^{(d)}$。按 t16y 长度投影 (1) 即得 $X$ 以维数 $d/2$ 伸缩。这里 $d$ 是自由比较参数，动量入口中方程的参数二没有变动。

由换单位 $A_{d,Y}(Rq)=A_{d,X_j}(q)/(rK_{X_j}(r))$，(4)–(5) 得
$$
 \liminf_j\mathcal T_Y(Rq)
        \ge \min_{d\in I_*} 2^{d+2}\pi A_{d,X}(q)\|V(q)\|^2\ge1 .
$$
用最小值时在紧段上连续，可先取到达左边下极限的子列。若 (2) 取等，(5) 也在一个 $d$ 取等，便有固定。按概率权 $q^{1/4}d\log q/4$ 在 $0<q<1$ 用 Fatou 得 (1) 及其取等结论。这里没有以一枚固定的起始切线代替变化切线的强传递。

## 固定时的反向

若一条实际切线自身以维数 $d/2$ 伸缩，$d\in I_*$，则 $K_Y(t)=t^{-d}$。由 07 的磁热流稿 (3)–(5) 末节和 t16y [磁点本征 (5)](../../20261211-scale-rigidity/lacunary/pole.md)，$e^{-zB}\xi(x)$ 等于
$$
         d_z(x)^{-d/2}u_{t_z(x)}^{x/d_z(x)},\qquad
 d_z(x)=1+(1+|x|^2)\sinh^2 z,\qquad
 t_z(x)=\frac{(1+|x|^2)\sinh z\cosh z}{d_z(x)} .
$$
该式可先作面窗配对，再由固定正时间磁点的连续性去窗。除以 $K_Y(|x|)$ 后令 $|x|\to\infty$，由 07 [无穷远点 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/exterior/infinity.md)得 $e^{-zB}\Lambda_\infty=(\sinh z)^{-d}u_{\coth z}$。故
$$
       U=\int_0^\infty e^{-zB}\Lambda_\infty\,dz
             =\int_1^\infty (t^2-1)^{d/2-1}u_t\,dt .               \tag{6}
$$
在无穷远被积范数为 $O(t^{d/2-2})$，一端的奇性为 $d/2-1>-1$。在磁谱上 $U$ 的系数是
$$
         L(E)=\int_1^\infty(t^2-1)^{d/2-1}e^{-tE}dt
            \sim 2^{d/2-1}\Gamma(d/2) E^{-d/2}e^{-E}.
$$
令 $t=1+y/E$，上盖及等价均由支配收敛。由 $d\rho_Y(M)=M^{d-2}dM/(2\pi\Gamma(d-1))$ 及 $E=\sqrt{p^2+M^2}$，
$$
 \begin{aligned}
    m_Y(p)&=\frac{2\pi}{W(p)^2}
                  \int L(E)^2\,d\rho_Y(M)
       \sim\frac{\sqrt\pi\,\Gamma(d/2)}2 p^{-(d-1)/2},\\
    A_{d,Y}(p)&=a_d\,p^{(d-1)/2}.
 \end{aligned}                                                      \tag{7}
$$
首式用 $M=\sqrt p\,w$ 和 Gamma 倍角。第二式可用径向积分稿 (6) 在参考纯幂下的窗等距，或直接对 Gamma 积分取余弦平均。因此 $\limsup\mathcal T_Y(p)\le1$，也有 $\limsup\mathcal E_Y(R)\le1$，因固定有限段的权趋零。结合已证的 (1) 得 $\mathcal E_Y(R)\to1$，证 (3) 正向。

这个判据不需要一列首态的计算。困难转为对预解像的高频上盖。当前只由源的动量方程知道 $m_Y(p)$ 非增，尚未得到足以支付 $J_Y(p)$ 并使 (5) 饱和的量。
