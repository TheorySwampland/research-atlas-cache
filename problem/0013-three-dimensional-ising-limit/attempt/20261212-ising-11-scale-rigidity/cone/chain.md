# 固定正间距的两盘传递谱

Lacia，ising-11。固定三维最近邻、单位耦合、零场、精确临界、无限体积自由态。任取一条实际磁切线 $X$，磁二点 $K_X(1)=1$，采用真实增广网。沿用 12 [嵌套条带 (1)](../../20261212-ising-12-scale-flow/strip.md)、02 [中线磁点 (1)–(4)](../../20261211-ising-c4-02-entropy/front/middle.md)、[内外读数与固定点反演](../../20261211-ising-c4-02-entropy/front/dual.md)、[盘缘 (1)–(6)](../../20261211-ising-c4-02-entropy/front/rim.md)、t16x [楔对偶 (1)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)及其候选输入。上述 Git 对象依次为 7368423a、9f9250ff、88f1eed1、3f5ad2b0、b5f69893。与 12 [三环之比](../../20261212-ising-12-scale-flow/mix.md)取远端的区别是下面两盘的**正间距一次固定**，只增加同一个正收缩的幂次。未得一般切线上的矩比较。

## 不取盘心模范数的输入

以 $x$ 为法向，$D$ 为零时盘心 $(1,0)$、半径一的开盘所张菱形，$W=\{x>|t|\}$。取时间能量 $H$，记 $\psi_d=\Psi(id,0,0)$ 为虚时单磁波，$\langle\psi_d,\psi_e\rangle=K_X(d+e)$。记 $T=U_{W,D}(-i\pi/2)$ 为 12 的嵌套中点收缩。给定任意 $a>0$，置
$$
 \begin{gathered}
 S=e^{-aH/2} T,\qquad B=SS^*,\qquad P=S^*S,\qquad
 \eta=\psi_{1+a/2},\\
 m_n=\langle\eta,B^{n-1}\eta\rangle,\qquad n=1,2,\ldots .
 \end{gathered}                                                     \tag{1}
$$
这里 $B$ 只需盘到楔的有界收缩及真实时间能量。尤其 $m_1=K_X(2+a)$。没有把楔实空间的交当成盘。

设 $b_d=\Delta_D^{1/4} X(0,d,0)\Omega$，$0<d<2$，$x_*=b_1$，$\gamma(X)=\|x_*\|^2$。对 $t>0$ 记 $v_t=\Delta_D^{-1/4} X(0,-t,0)\Omega$，均以实小面窗取极限。则
$$
 \boxed{\quad
       Tb_d=\psi_d,\qquad T^*\psi_t=v_t,\qquad
       P b_d=v_{a+d},\qquad
       m_n=\langle x_*,P^n x_*\rangle .
       \quad}                                                       \tag{2}
$$
特别 $m_2=\|v_{a+1}\|^2$，是距圆心 $2+a$ 的外磁读数。$P$ 把整段轴上内点读数送到关于平面 $x=-a/2$ 镜像的另一盘上，仍用原盘的对易侧模范数。

首式用条带中点等式与楔四分之一推进。次式先对 $w\in G(W)'$，即楔的对易侧 Tomita 实空间，写
$$
          T^*\Delta_W^{-1/4} w=\Delta_D^{-1/4} w .
$$
与 $\Delta_D^{1/4}u$、$u\in G(D)$ 配对，两边都给 $\langle u,w\rangle$。这些测试的复张成稠密，因为 $G(D)+iG(D)$ 是 $\Delta_D^{1/2}$ 的域，其在四分之一次幂下的像含任意双端紧谱截断。令 $w$ 为 $x=-t$ 的实磁窗波，楔对偶给其左边在 $T^*$ 前恰是楔内反射窗的四分之一次幂波，故存在强点极限 $\psi_t$。这同时证明所用 $v_t$ 的存在。再用 $e^{-aH}\psi_d=\psi_{d+a}$ 和 $Sx_*=\eta$ 得后两式。

## 固定点处的全部正次矩

定 $r>0$ 使 $2\cosh r=2+a$，写
$$
       q_n=\frac{\sinh((n+1)r)}{\sinh r},\qquad n\ge -1 .
$$
若 $X$ 整场伸缩固定，磁维数 $\delta$，则
$$
 \boxed{\quad
      m_n=q_n^{-2\delta}
         =\sum_{j\ge0}w_j(\delta)\lambda_j(\delta)^n,\qquad
       \lambda_j(\delta)=e^{-2r(\delta+j)},\qquad
       w_j(\delta)=(1-e^{-2r})^{2\delta}
                    \frac{(2\delta)_j}{j!}e^{-2rj} .
         \quad}                                                     \tag{3}
$$
$(s)_j=s(s+1)\cdots(s+j-1)$，$(s)_0=1$。只对固定切线用 02 平面反演，得到
$$
       v_t=(1+t)^{-2\delta} b_{1-1/(1+t)} .
$$
确实实磁窗的对易侧中线波等于其模共轭后在内侧的中线波，窗反演后再取点。以 $d_n=1-q_{n-1}/q_n$ 记位置，$d_0=1$。因 $q_{n+1}=(2+a)q_n-q_{n-1}$，有 $1+a+d_n=q_{n+1}/q_n$。故 $P^n x_*=q_n^{-2\delta} b_{d_n}$。固定点的圆心行恒一，得第一式。将 $q_n=e^{nr}(1-e^{-2r(n+1)})/(1-e^{-2r})$ 代入二项式级数，得第二式，且 $\sum_j w_j=1$。这里的原子只指 $x_*$ 所见的谱，未识别整个物理空间上的谱。

## 任意稀疏次数上的检验

预先固定 $a>0$，甚至可预先固定任意无界集合 $\mathcal N\subset\mathbb N_{>0}$。以 $[\alpha,\beta]\subset(1/2,3/4)$ 为真实滑动幂区间。依上游候选，有
$$
 \boxed{\begin{aligned}
    &\text{完整 Comparator C}\\
    &\quad\Longleftrightarrow\
      \forall X\ \exists\delta\in[\alpha,\beta],\qquad
       \liminf_{\substack{n\to\infty\\n\in\mathcal N}}
                 |m_n-q_n^{-2\delta}|^{1/n}=0 .
 \end{aligned}}                                                     \tag{4}
$$
若 C 失败，则有**同一条**实际切线 $X$，对任意 $a>0$ 和任意 $\delta\in[\alpha,\beta]$，差 $m_n-q_n^{-2\delta}$ 在所有充分大的整数上严格同号，且其绝对值的 $n$ 次根有严格正的极限。符号、极限和起始次数均允许依赖 $a,\delta$。

证明时取 $P$ 对 $x_*$ 的正谱测度 $\mu$ 于 $[0,1]$，总量为 $\gamma(X)$。式 (1) 仅见 $\lambda\,d\mu(\lambda)$。比较 $\mu$ 与 (3) 的原子测度 $\nu$。若某个正位置的谱与 $\nu$ 不同，依次删去已经完全匹配的最高原子，必在有限一步遇到以下情况之一。设余下的目标最高点为 $\lambda_j$。

* 若余下的 $\mu$ 的支撑上端 $s>\lambda_j$，则差最终严格为正，根极限是 $s$。这是因为正矩的根趋向支撑上端，可由任意靠近上端的区间质量给下盖。
* 若余下 $\mu$ 在 $\lambda_j$ 以上无质量，且在 $\lambda_j$ 的质量异于 $w_j$，则差除以 $\lambda_j^n$ 趋于两枚原子的质量差，用有界收敛即可。包括余下 $\mu$ 全部在更低位置的情形。

若始终未遇到这两种情况，则所有正原子匹配且没有额外正位置质量，因 $\lambda_j\downarrow0$。所以 (4) 右侧强迫 $\gamma(X)\ge1$，即便 $\ker T$ 中可能仍有一份质量。02 中心判据遂给 C，反向由 (3)。若 C 失败，02 给一枚 $\gamma(X)<1$ 的真实切线。对它不可能匹配全部正原子，刚才的分支给所称严格失配。此证明既不用 $P$ 紧，也不用对特征值作无重数假设。

## 只要求单侧的有限表

固定 $a>0$，任选正整数 $p_N$，甚至可让 $p_N$ 任意快地趋于无穷。对 $\delta\in[\alpha,\beta]$ 定义
$$
 \begin{gathered}
    1-\prod_{j=0}^{N-1}
            \left(1-\frac{u}{\lambda_j(\delta)^{p_N}}\right)^2
                 =\sum_{k=1}^{2N} C_{N,k}(\delta)u^k ,\\
    L_N(X,\delta)=\sum_{k=1}^{2N} C_{N,k}(\delta)m_{k p_N},\qquad
    L_N^0(\delta)=\sum_{k=1}^{2N}
                  C_{N,k}(\delta)q_{k p_N}^{-2\delta} .
 \end{gathered}
$$
则
$$
 \boxed{\begin{aligned}
      L_N(X,\delta)&\le\gamma(X),\\
       0\le 1-L_N^0(\delta)&\le C_a (1+N)^{2\beta-1}e^{-2rN},\\
  \text{完整 Comparator C}
      &\ \Longleftrightarrow\
          \forall X,\quad
           \limsup_{N\to\infty}\sup_{\delta\in[\alpha,\beta]}
                     (L_N(X,\delta)-L_N^0(\delta))\ge0 .
 \end{aligned}}                                                     \tag{5}
$$
第一式把多项式在 $u=\lambda^{p_N}$ 上对 $\mu$ 积分，被减掉的是平方。第二式在 $\nu$ 上做同一计算，前 $N$ 枚原子处被减掉的平方为零，余下每枚的平方在 $[0,1]$。用
$$
           (2\delta)_j/j!
              =\prod_{k=1}^j(1+(2\delta-1)/k)
                   \le C(j+1)^{2\beta-1}
$$
对余项求和即可。两式合起来给充分性，必要性仍用 (3)。表的次数能整体往高处推，代价是系数可能很大。这里没有任意有限精度下的稳定性结论。

## 正预解式

可不用 (5) 的大系数。记 $B_a,\eta_a$ 为 (1) 的量，对 $\tau>0$ 置
$$
       F_a(\tau)=\langle\eta_a,(B_a+\tau)^{-1}\eta_a\rangle .
$$
谱定理及一次配方给
$$
 \boxed{\begin{aligned}
  F_a(\tau)
      &=\int\frac{\lambda}{\lambda+\tau}\,d\mu(\lambda)
        =\sup_h\{2\Re\langle\eta_a,h\rangle-\|S^*h\|^2-\tau\|h\|^2\},\\
  F_a(0+)&=\gamma(X)-\|\mathbf1_{\{0\}}(T^*T)x_*\|^2,\\
  \text{完整 Comparator C}
      &\ \Longleftrightarrow\
            \forall X,\quad F_a(0+)\ge1 .
 \end{aligned}}                                                     \tag{6}
$$
$F_a(\tau)$ 对 $a$ 非增，因 $T^*e^{-aH}T$ 非增且 $u/(u+\tau)$ 算子单调。第二式右侧与 $a$ 无关，因 $e^{-aH/2}$ 无核。固定点时由 (3) 和 $\gamma=1$ 知 $\mu=\nu$，故 (6) 的必要性也成立。对所有固定点、$0<\tau<1/2$，有
$$
        0\le 1-F_a(\tau)
            \le C_a\tau(1+|\log\tau|)^{2\beta}.
                                                                    \tag{7}
$$
对 $\lambda_j\ge\tau$ 用 $w_j\tau/\lambda_j\le C_a\tau(1+j)^{2\beta-1}$ 并求至 $j=O_a(1+|\log\tau|)$，低端用 (5) 的尾即可。

**核验与缺口。** 手核了中点伴随、镜面与外点位置、前两次矩、反演递推、零谱遗漏和两种尾界。未复核上游长链。固定间距的正收缩和一阶矩本身还不足以给 (6)。例如在纯算子层面，$0<m_1<1$ 时取 $P=1$、$\|x_*\|^2=m_1$ 即有同一阶矩而 $F_a(0+)=m_1$。这不具备实际网和 (2) 的整段几何。还缺在真实切线上给 (5) 的下盖或排除 (4) 的严格失配。

## 任意固定窄带的真实盘外测试

在 (6) 中甚至可以只测预先指定的有界正能量带 $I=(l,u)$，$0<l<u<\infty$。只取单磁波的能量滤波，设
$$
   \mathcal R_I(X)
       =\sup_{f\in C_c^\infty(I;\mathbb R)}
           \left\{2\langle\psi_1,f(H)\psi_1\rangle
                         -\|T^* f(H)\psi_1\|^2\right\}.
$$
则在同一候选前提下
$$
 \boxed{\begin{aligned}
     \mathcal R_I(X)&\le F_a(0+)\le\gamma(X),\\
     \text{完整 Comparator C}
           &\ \Longleftrightarrow\
                    \forall X,\quad\mathcal R_I(X)\ge1 .
 \end{aligned}}                                                     \tag{8}
$$
$\mathcal R_I$ 是 $x_*$ 在
$$
       \mathcal V_I=
            \overline{\{T^* f(H)\psi_1:f\in C_c^\infty(I;\mathbb R)\}}
$$
上的实正交投影平方范数，直接用 (2) 配方即可。可在 (6) 取 $h=e^{aH/2} f(H)\psi_1$，每个此类向量都有界能量支撑。故第一行成立，充分性同前。负项始终保留真盘中点的伴随收缩。

**固定点反向。** 另用 12 [复偏心盘 (1) 与固定点双槽](../../20261212-ising-12-scale-flow/complex.md#全体切线的选择)（Git 对象 958fd41a）。在固定切线上
$$
       b_{1-z}=\sum_{k\ge0}u_k z^k,\qquad |z|<1,\qquad
       u_0=x_*,\qquad
       \langle u_k,u_j\rangle=\mathbf1_{k=j}(2\delta)_k/k! .
$$
这里 $z$ 表圆心朝切点方向的偏移。系数内积由核 $(1-\bar z w)^{-2\delta}$ 逐项比较。于是有向量值测度等式
$$
 \boxed{\quad
        T^*\,d\mathbf1_{H\le E}\,\psi_1
           =e^{-2E}E^{2\delta-1}V(E)\,dE,\qquad
        V(E)=\sum_{k\ge0}\frac{E^k u_k}{\Gamma(2\delta+k)} .
       \quad}                                                       \tag{9}
$$
左边在任意 Borel 集 $A$ 上取 $T^*\mathbf1_A(H)\psi_1$。$V$ 为整向量函数。右边范数可积，因为积分后各项范数之和至多 $\sum_k2^{-2\delta-k}\|u_k\|<\infty$。对 $s\ge0$ 取 Laplace 变换，左边按 (2) 与反演给
$$
        T^*\psi_{1+s}=(2+s)^{-2\delta}b_{1-1/(2+s)} .
$$
右边逐项积分得到同一式。与任意固定向量配对，左边为有限复测度，按谱投影正交和 Cauchy 不等式即得总变差上盖。用 $E\mapsto e^{-E}$ 送到闭单位段，整数 $s$ 的等式及多项式稠密性就给 (9)。

若 $h$ 实正交于 $\mathcal V_I$，由 (9) 知 $\Re\langle h,V(E)\rangle$ 在 $I$ 恒为零。其实解析性给零点值为零，即 $h$ 实正交于 $x_*$。故 $x_*\in\mathcal V_I$，$\mathcal R_I(X)=1$。没有要求窄带滤波函数有一致范数，也没有将一般切线上 $T^*$ 作用后的磁谱预设为解析密度。

由实标量缩放，(8) 的充分条件恰为每条实际切线和每个 $\epsilon>0$ 存在同一带内的实光滑滤波 $f$，使
$$
    \langle\psi_1,f(H)\psi_1\rangle=1,\qquad
            \|T^* f(H)\psi_1\|^2\le1+\epsilon .
                                                                    \tag{10}
$$
若 C 失败，取前述 $\gamma(X)<1$ 的那一条切线，则所有正能量带上的每个这样归一的滤波都有共同下盖 $1/\gamma(X)>1$。与远磁荷测试的区别是任意给定的窄带都足以检出，允许有号滤波。一般切线上尚无 (10) 的上盖。
