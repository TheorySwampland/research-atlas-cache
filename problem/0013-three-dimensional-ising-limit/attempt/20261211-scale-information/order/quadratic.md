# 任意非负新键的中心化二次指数界

ising-04，Lacia。有限图部分对一般铁磁 Ising 模型成立。使用 [鬼点矩阵序 (1)–(2)](../riccati.md#有限图的单侧矩阵序) 所引的 [Ding、Song、Sun 推论 1.3](https://arxiv.org/pdf/2107.09243#page=2)、GHS 和 [带鬼四标 (2)](../../20261211-tangent-uniqueness/core/bilayer.md#正场中至少有一条腿不接鬼)。连续部分取 [同格双层正向态](jump.md) 与 [有界算子双线性读数](../bilayer.md#错位的双线性读数) 所列候选前提。新键可以长程且不要求平移不变。

## 有限图

原图边强度和外场都非负，记其自旋列为 $\sigma$，均值列为 $m$，磁化截断矩阵为 $C$。令 $T$ 是对称、逐项非负的实矩阵，$f$ 为逐项非负的列。定义
$$
 \begin{aligned}
          H&=\tfrac12 \sigma^{\top}T\sigma+f^{\top}\sigma,\\
          A&=C^{1/2}TC^{1/2},\qquad \alpha=\|A\|_{\rm op},\\
          b&=\operatorname{Tr}(A^2),\qquad
          a=\big\|C^{1/2}(f+Tm)\big\|^2 .
 \end{aligned}
$$
$T$ 不要求半正定。若 $\alpha<1$，则
$$
 \boxed{\qquad
          0\le \log E e^{H-EH}
             \le b\,\frac{-\log(1-\alpha)-\alpha}{\alpha^2}
                          +\frac{a}{2(1-\alpha)}
             \le \frac{a+b}{2(1-\alpha)} .
       \qquad}                                                      \tag{1}
$$
第一分式在零按连续值 $1/2$。另有 $\operatorname{Var}H\le a+b$，这一项对 $\alpha$ 无限制。若 $T$ 对角非零，$H$ 中相应项是常数，仍可使用同一上盖。

对 $0\le r\le1$，令 $m_r,C_r$ 为原图乘 $e^{rH}$ 再归一后的量。以 $\preceq$ 表二次型序，逐项比较另标明。由 [磁源方向的鬼点投影](operator.md#磁化截断的单侧上盖) 及逐键比较，
$$
     C_r'\preceq C_r T C_r,\qquad
     C_r\preceq C^{1/2}(\mathbf1-rA)^{-1} C^{1/2}
                         \preceq (1-r\alpha)^{-1} C .               \tag{2}
$$
有限参数时 $C_r$ 可逆，对逆矩阵微分并积分即得中式。硬钉点可先用有限场逼近。无对角时第一式直接成立，有对角时增加半正定右端也允许。

设 $u_r=f+T m_r$。由 GKS、GHS 逐项有
$$
                      0\le m_r'\le C_r u_r .                       \tag{3}
$$
把 $a(r)=u_r^{\top}C u_r$ 中的 $C$ 固定在原图。由于 $T,C,u_r$ 各项非负，
$$
 \begin{aligned}
       a'(r)&=2(T C u_r)^{\top}m_r'\\
             &\le 2(T C u_r)^{\top} C_r u_r
                  \le \frac{2\alpha}{1-r\alpha}\,a(r).
 \end{aligned}                                                      \tag{4}
$$
最后一步把右端内积写成 $2\langle A C^{1/2}u_r,(C^{-1/2} C_r C^{-1/2}) C^{1/2}u_r\rangle$，再取范数。由此 $a(r)\le a/(1-r\alpha)^2$。

对数配分增量记为 $p(r)=\log E e^{rH}$。对两枚二次读数的协方差用 [四标上盖](../../20261211-tangent-uniqueness/core/bilayer.md#正场中至少有一条腿不接鬼)，对一枚二次读数与一枚磁标用 GHS，得
$$
     0\le p''(r)=\operatorname{Var}_r H
             \le \operatorname{Tr}(T C_r T C_r)
                   +u_r^{\top} C_r u_r .                       \tag{5}
$$
具体地，二次项方差由四项配对上盖，每项各含一个 $C_r$ 和一个 $C_r+m_r m_r^{\top}$。乘两份 $T$ 求和后四项相同，恰与 $1/4$ 抵消。于是除迹项外留下 $(Tm_r)^{\top} C_r Tm_r$。交叉项给 $2 f^{\top} C_r Tm_r$，磁项给 $f^{\top} C_r f$。取 $r=0$ 得任意 $\alpha$ 的方差上盖。

对 (5) 的迹项，将 $D_r=C^{-1/2} C_r C^{-1/2}$ 代入，得到
$$
       \operatorname{Tr}(T C_r T C_r)=
          \|D_r^{1/2} A D_r^{1/2}\|_{\rm HS}^2
                    \le b/(1-r\alpha)^2 .
$$
另一项按 (2)、(4) 至多为 $a/(1-r\alpha)^3$。乘 $1-r$ 从零至一积分即得 (1)。末个较松的上盖也可在积分前把两个分母都换成立方。

## 同格双层正相

固定 $t>0$，归一实际切线 $X$，取 $\pi_{t,+}$。先在有界立方 $D$ 上使用
$$
       \mathcal H_D=L^2(D)\oplus L^2(D),\qquad
       m=(m_t\mathbf1_D,m_t\mathbf1_D).
$$
$C$ 为两层磁场在 $D$ 上的截断协方差算子。它正半定、逐项非负，且
$$
      \|C\|_{\rm op}\le\chi_t/2,\qquad
      \|C\|_{\rm HS}^2\le C_{t_-,t_+}|D|,\qquad t\in[t_-,t_+]\Subset(0,\infty).
                                                                    \tag{6}
$$
齐次全空间中两层的行和相同，总磁化率是其两倍。近处二点平方可积由 $4\beta<3$，远处用二点有界及 [统一磁化率](jump.md)。令 $L:L^2(D)\to L^2(D)$ 为有界实保正算子，即把非负函数送入非负函数，$f=(f_1,f_2)$ 为非负有界实窗。取
$$
        T=\begin{pmatrix}0&L\\ L^*&0\end{pmatrix},\qquad
        H=\langle X_1,L X_2\rangle + X_1(f_1)+X_2(f_2).
$$
在 $\mathcal H_D$ 中按有限图公式定义 $A,\alpha,a,b$。因 $C^{1/2}$ 的奇异值四次方可和，$A$ 为 Hilbert–Schmidt。则 (1) 和 $\operatorname{Var}H\le a+b$ 仍成立。特别 $\|L\|_{\rm op}<2/\chi_t$ 足以应用 (1)，与 $D$ 大小无关。$L$ 可以是乘法、错位平移的限制或它们的非负组合。

### 投影和取限

先对 $D$ 的有限分片作正交投影 $P$，以归一片指标作基。用 $P L P$ 和 $P f_i$。有限格、有限宿主上这些片读数是自旋的非负线性组合。若读数列为 $R\sigma$，将有限维 $T,f$ 分别提升为 $R^{\top}TR,R^{\top} f$，保持逐项非负。式 (1) 中所有常数只用读数列的均值和协方差。确实，$C^{1/2}R^{\top}TR C^{1/2}$ 与
$$
          (R C R^{\top})^{1/2} T(R C R^{\top})^{1/2}
$$
的非零谱计重数相同，由 $R C^{1/2}$ 的极分解即得，列范数项同理。这里 $C$ 暂为原格矩阵。取正向极限可用 [外壳的局部收敛](sum.md#由外壳选出正相)。有限片的全部二、四次矩传递，指数矩上盖只须弱收敛的下半连续性和均值收敛。$\alpha<1$ 时沿足够晚的有限图均满足所需严格条件。

最后用逐层分片趋细，$P\to\mathbf1$ 强收敛。令 $\widetilde P=P\oplus P$，有
$$
         C^{1/2}\widetilde P T \widetilde P C^{1/2}
                          \longrightarrow C^{1/2} T C^{1/2}
                \qquad\text{于 Hilbert–Schmidt 范数}.
$$
先把两端的 $C^{1/2}$ 各按四次可和奇异值范数截成有限秩，再用强收敛即可。均值列一项亦收敛。由 [双线性读数 (2)](../bilayer.md#错位的双线性读数)，二次读数在 $\pi_t$ 的任一固定次平均下收敛，而 $\pi_{t,+}\le2\pi_t$。磁窗在二次平均下由 (6) 和均值收敛。故方差上盖可过极限，对数矩母函数上盖再用下半连续性即可。这里不要求在 $D$ 增大时取分片的共同速率。

## 容许撤去一部分同位键

在 $D$ 两层之间用 $L$ 改变既有的同位竖键。此处不再要求 $L$ 本身保正，只要求
$$
        t\mathbf1+L\ \text{保正},\qquad d=\|L\|_{\rm op}
                                    \ \text{充分小}.
$$
$\mathbf1$ 是恒等算子。对任意有界非负磁窗列 $f$，仍用上节的 $H$，有
$$
 \boxed{\qquad
          0\le\log E e^{H-EH}
                   \le C_{t_-,t_+}\big(d^2|D|+\|f\|_2^2\big).
       \qquad}                                                      \tag{7}
$$
该式允许所有改动的总强度随盒宽增长。

先注意 $d\mathbf1+L$ 仍保正。在任意有限分片的归一指标基上，$L$ 的不同指标间矩阵元非负，对角元至少 $-d$，所以压缩后的结论成立。送分片趋细即得。令 $E_-$ 为 $\pi_{t,+}$ 在 $D$ 内撤去剂量 $d$ 的归一期望，
$$
           H_+=\langle X_1,(d\mathbf1+L)X_2\rangle
                        +X_1(f_1)+X_2(f_2).
$$
则有精确分解
$$
 \begin{aligned}
       \log E e^{H-EH}
          ={}&\log E e^{-d(V_D-E V_D)}
                +\log E_- e^{H_+-E_- H_+}\\
             &+E_- H_+-E H_+ .
 \end{aligned}
$$
最后一项非正，对分片先用 GKS，再传双线性极限即可。传递时 $E_-$ 相对 $\pi_{t,+}$ 的密度在固定 $D$ 有所有有限次矩。第一项按 [算子稿 (2)](operator.md) 至多为 $C d^2|D|$。第二项应用 (1)，因为 $E_-$ 仍是外壳选相的局部铁磁极限，固定 $D$ 的改权可由局部指数矩传递。它的磁截断 $C_-$ 满足
$$
        \|C_-\|_{\rm op}\le C,\qquad
        \|C_-\|_{\rm HS}^2\le C |D|,\qquad
        \|m_-\|_2^2\le C |D|.
$$
算子界由 [算子稿 (3)](operator.md#磁化截断的单侧上盖)。为核实平方核界，也可保留该稿 (4) 的逆矩阵比较，得到
$$
                         C_-\preceq (1+C d)\,G^{t-d}|_D .
$$
这里 $G^{t-d}|_D$ 为齐次零源正向磁截断在 $D$ 的压缩。确实有限图在该稿内立方的基准磁矩阵范数有共同上盖，故用本页 (2) 后沿该稿同一步骤取极限即可。对正半定紧算子按依次的特征值比较，再用 (6)。也可先对有限秩压缩作同一比较。均值上盖由 GKS。$d\mathbf1+L$ 的范数至多 $2d$，故 (1) 中分母有正下界，分子至多为 $C(d^2|D|+\|f\|_2^2)$。这就证明 (7)。

**范围。** (7) 是针对最终跨层作用保正的上盖。一般有号算子的中心化矩母函数不在该结论内。没有借正相的上盖把未加耦合的两份临界切线认作同律。
