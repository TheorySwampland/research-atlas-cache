# 外球一枚磁球谐的预测有自然尺度的上盖

ising-max-10，Lacia。用[质量带 (1)](band.md)（d3161493）、[短弧 (1)–(3)](arc.md)（d4e80b3c）、02 [外磁全角 (1)–(3)](../../20261211-ising-c4-02-entropy/beam/series.md)、[相切面 (1)–(4)](../../20261211-ising-c4-02-entropy/beam/surface.md)（Git blob bc6898ae、7f9356eb）及所列候选输入。题定任一磁切线 $X$，$K_X(1)=1$，$h(u)^2=K_X(1/u)/u$，$n=j+1$。球面按面积 $4\pi$，$Y$ 为任意二次单位的第 $j$ 阶球谐。

## 两半径

取 $\mathcal P$ 为单位开球全部真实读数的条件期望。置 $X_{R,Y}=\int_{S^2}Y(\omega)X(R\omega)\,d\omega$。对某个固定充分大的 $C_*$，
$$
 \boxed{\quad
      \|\mathcal P X_{R,Y}\|_2
            \le \frac{C R^{-j-1}}{\sqrt n}
                           h\left(\sqrt{\frac n{R^2-1}}\right),
       \qquad R\ge1+C_* \frac{\log(2+n)}{\sqrt n} .
        \quad}                                                       \tag{1}
$$
任意固定 $R>1$ 对全部 $j$ 也成立，常数可依 $R$。特别对固定分离倍率，量级上盖为 $C_R R^{-j} h(\sqrt n)/\sqrt n$，无需已知 $c_j$ 的共形标定。这是真实的**全部内期资料**对一枚线性外端的上盖。

在 $R\ge C\sqrt n$，若将外磁展开中只留 $\lambda_j$ 主项（内端第 $j$ 阶角投影），则该项的二次对偶范数及余项的二次对偶范数分别至多
$$
          \frac{C R^{-j-1}}{\sqrt n}h(\sqrt n/R)^2,
        \qquad
          \frac{C R^{-j-1}}{\sqrt n}h(\sqrt n/R)^2
                                    (\sqrt n/R)^\eta .              \tag{2}
$$
后一式可略减 $\eta>0$。没有将余项作相对于某个可能为零的矩阵元的误差。

## 两个 Gamma 权

若左边非零，由等变性，最优内端是一份等距等变副本的相应角向量。选 $T_+=((e_0+i e_1)/\sqrt2)^{\otimes j}$ 的向量 $F$，必要时取共轭。与轴点 $Re_0$ 的配对的模等于左边乘 $2^{-j/2}/a_j\asymp n^{1/4}$，因为整球谐副本上的交织系数相同。以下沿用质量带稿的 $B_j(m)$。

在物理谱 $E=\sqrt{p_1^2+k^2+m^2}$ 中取
$$
       x=(E+p_1)/2,\qquad E=x+\frac{k^2+m^2}{4x},\qquad
                     d^2p/E=dx\,dk/x .
$$
以 $G_s$ 表率一形状 $s$ 的 Gamma 随机变量。定义
$$
       V_j(l)=E e^{-l^2/(4G_{j+1/2})},\qquad
       W_j(m)=E e^{-m^2/G_{2j+1/2}} .
$$
按单磁列公式在 $k$ 积 Gaussian，得到
$$
        E[F X(Re_0)]
          =\frac{2\sqrt\pi\,\Gamma(j+1/2)}{j!\,R^{j+1}}
                                \int B_j(m) V_j(Rm)\,d\rho_X(m) .   \tag{3}
$$
同样在时间一投影的单磁列上积平方，给
$$
  \frac{\sqrt\pi\,\Gamma(2j+1/2)}
                    {2^{2j}(j!)^2}\int |B_j(m)|^2 W_j(m)\,d\rho_X(m)
                           \le1 .
$$
前系数可比 $n^{-1}$。有一个更强的截断式，
$$
     \boxed{\qquad
       \int_{m\le c_0 n^{3/4}}\! |B_j(m)|^2 W_j(m)\,d\rho_X(m)
                                     \le C\sqrt n .
              \qquad}                                              \tag{4}
$$
确实用短弧稿的时间差及卷积后，左边谱平方上盖改为 $C/\sqrt n$。保留 $|x-n|\le c_1\sqrt n,\ |k|\le c_1\sqrt n$，$c_0,c_1$ 充分小，则对 (4) 内的质量 $|p_1-n|$ 在原卷积平台内，时间差乘子亦有正下盖。此区域上 $e^{-2x}x^{2j}/(j!)^2\gtrsim 1/n$，$dx\,dk/x$ 的总量可比一，且 $e^{-m^2/(2x)}\gtrsim e^{-m^2/(2n)}$。最后
$W_j(m)\le C\exp(-m^2/(2n))$ 于该质量段。用 $-m^2/t$ 在 $2n$ 的切线上盖，再积 Gamma 的指数矩，余指数至多 $C(m^2/n^2+m^4/n^3)$。这就证明 (4)。

## 权比

对 $R>1$ 及全部 $m$ 有
$$
 \frac{V_j(Rm)^2}{W_j(m)}
     \le C \sqrt{1+m/n}\,
              \exp\left[-c\min\left(
                    \frac{(R^2-1)m^2}{n+m},\sqrt{R^2-1}\,m\right)\right].
                                                                    \tag{5}
$$
取两份独立 $G_{j+1/2}$。两倒数和至少为四除以它们的和，故分子至多 $E\exp(-R^2m^2/G_{2j+1})$。换到 $G=G_{2j+1/2}$ 的律，密度乘子为至多 $C\sqrt{G/n}$。于是权比至多在以 $e^{-m^2/G}$ 重加权的概率下取
$$
                     C\sqrt{G/n}\exp[-(R^2-1)m^2/G]
$$
的期望。该概率在 $G\ge L(n+m)$ 的尾至多 $C e^{-cL(n+m)}$，$L$ 充分大。原始分母只需在 $[2(n+m),3(n+m)]$ 上积分，即至少 $e^{-C(n+m)}$，原始分子尾用固定正指数矩。先在 $G\le L_0(n+m)$ 直接估，再在大尾分二幂段，使用 $G+(R^2-1)m^2/G\ge2\sqrt{R^2-1}\,m$，证 (5)。

记 $l=\sqrt{n/(R^2-1)}$。在 (1) 的范围，(5) 在 $m\ge l$ 处至多 $C e^{-c m/l}$，因为 $l\lesssim n$。在 $m\ge c_0 n^{3/4}$ 时，还可以另取 $n^{-3}$ 因子。后一条须用 (5) 原指数，在门槛处两支分别不小于 $c C_*\log(2+n)$ 和 $c\sqrt{C_*\log(2+n)}\sqrt n$，再调大 $C_*$。用 $\rho_X((0,l])\asymp h(l)^2$ 和滑动幂求和，则 (5) 的全积分至多 $C h(l)^2$，尾积分至多 $C n^{-3}h(l)^2$。对 (3) 用 Cauchy，在 (4) 截断内外分别付 $C n^{1/4}$ 和 $C\sqrt n$。再除球谐轴值，得 (1)。固定比分离时缺的有限小 $j$ 直接用外球二次范数。

## 小质量主项

$R\ge C\sqrt n$ 时取 $l'=\sqrt n/R$。$V_j(Rm)\le C e^{-c m/l'}$ 于 $m\ge l'$，例如将 Gamma 变量分在 $G\lesssim n$ 和二幂尾，照 (5) 的平衡。常数 $B_j(0)$ 在此窗的积分代价至多 $C n^{1/4} h(l')^2$。将 $B_j(m)-B_j(0)$ 在 $m\le1$ 上按 $m/l'$ 的二幂段分，用质量带稿 (1) 的第二式及质量累计相乘，费用再多 $(l')^\eta$。$m>1$ 的真系数可用 (4) 及 (5)，尾积分的平方根再有 $O_D((l')^D)$，选充分大 $D$ 吸收 $h(l')$ 及余幂；常数项直接估计即可。代回 (3) 得 (2)。
