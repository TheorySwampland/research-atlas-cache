# 远处不可见读数的商与有限环谱

在[后验](rigidity-posterior.md)、[平移](rigidity-shift.md)和[分离差分](rigidity-smooth.md)的同一有限环 $A$ 上工作，$Tq=q$，$\mathfrak n^{n+1}=0$，$q_*$ 为常数项。取充分大的**奇数**倍率 $b$，粗胞分成以它为中心的 $b^3$ 枚细胞。用 $R=R_q$ 表给定全部粗字母后的细读数算子，$R_*=R_{q_*}$。以前述稿件和[球面空间](../../20261211-conformal-locality/radial/space.md)的实模型前件为条件。本页只用一次逆向条件算子，构造有限环上的精确线性标记。

## 空间

记 $\mathcal S$ 为迅速局域的标量字母读数空间，即存在 $J=\sum_{l\ge0}J_l$，其中 $J_l$ 只读 $Q_l(0)$，满足每个整数 $p\ge0$ 的半范数有限

$$
             |J|_p=\inf\sum_{l\ge0}(1+l)^p\|J_l\|_\infty .
$$

下文也可固定**线性**分解，按在 $Q_l$ 外冻结为同一基准字母所得的相邻近似取差。其 $p$ 次费用至多 $C_p |J|_{p+2}$，对任一原分解比较冻结后的尾即得。复合读数、任一固定整格平移、$R$ 与 $\ell_q$ 均连续，最后两项用[单步空间尾 (1) 及读出 (5)](rigidity-shift.md)。有限环时用 $\mathcal S\otimes A$ 并分量计价。

写 $P_L(q)=\gamma_q^{Q_L}$ 为以真外表重抽整个 $Q_L$ 的条件期望算子。定义

$$
       \mathcal N_q=\{J:\ \|P_L(q)J\|_\infty=O_N(L^{-N})
                                    \text{ 对每个 } N\}.
$$

以下用两条局域控制。

* $P_L(q)$ 的每个输出半范数由输入的某个固定半范数乘 $L$ 的固定多项式控制。更精确地，给定 $p,N$，有 $p'$ 使

$$
    |P_L(q)J|_p
      \le C(1+L)^p\|P_L(q)J\|_\infty+
                              C_{p,N}(1+L)^{-N}|J|_{p'}.             \tag{1}
$$

* 因而 $\mathcal N_q$ 也可用每个输出半范数快速下降来定义。

为核对 (1)，先在 $Q_{2L}$ 外冻结，计第一项。再逐层放开。半宽 $h\ge 2L$ 外表变化使 (3) 的有限盒密度各阶改变至多多项式乘 $e^{-c(h-L)}$，见[分离差分稿](rigidity-smooth.md#条件外表的费用)。读数自身的变化则至多 $2\sum_{l>h}\|J_l\|_\infty$，只乘有限盒的多项式费用。按 $h$ 加权求和即得。上确界的粗多项式上盖直接用该稿 (3)。

由相容性 $P_M P_L=P_M$ 对 $M\ge L$ 成立，故 $J-P_LJ\in\mathcal N_q$。对任一固定平移，取包含原盒的稍大新盒再用相容性，知 $\mathcal N_q$ 保持平移。还有

$$
                    P_L(Tq)R_q=P_L(Tq)R_q P_{bL}(q).                \tag{2}
$$

证明和[后验 (5)](rigidity-posterior.md)相同。给定 $Q_L$ 外的粗胞不读任何 $Q_{bL}$ 内的细胞。先在实图表证明，逐阶取系数。由 (1)–(2)，$R\mathcal N_q\subset\mathcal N_q$。另由 $\ell_q P_L=\ell_q$ 和连续性，$\ell_q$ 在 $\mathcal N_q$ 上为零。$J\in\mathcal N_q$ 与任一相距 $s$ 的固定快速局域测试的配对为 $O_N(s^{-N})$，只需把后者截在半径 $s/4$ 内再对前者用 $P_{\lfloor s/2\rfloor}$。平移后测试的半范数至多损失固定多项式。

## 基点的径向坐标

对 $J_l$ 先在[精确报告](../../20261211-ising-c4-07-radial-comparison/spectrum/lift.md)上平均给定场的私有数，再投到半径 $a_l=10(1+l)$ 的球面。写

$$
 W_l=U_{0,a_l}^{-1} E[J_l\mid\mathcal G_{a_l}],\qquad
            m_d(J)=\sum_l a_l^d\operatorname{pr}_d W_l ,
$$

$\operatorname{pr}_d$ 为径向能量 $d$ 的正交投影。因为 $|W_l|\le\|J_l\|_\infty$，各 $m_d$ 连续。若 $\sum J_l=0$，把截至 $l=L$ 的项先传到同一半径 $a_L$，上盖为 $a_L^d\sum_{l>L}\|J_l\|_\infty$，趋零。因此 $m_d$ 与分解无关。类似定义也适用于原场局部读数。

以下两式为基本性质，写 $\mathcal N_*=\mathcal N_{q_*}$，

$$
         \mathcal N_*=\bigcap_d\ker m_d,\qquad
                       m_d R_*=b^{-d}m_d .                         \tag{3}
$$

若所有 $m_d(J)=0$，先取 $a_l<L/8$ 的项，将它们传到半径 $L/2$。对 $d\ge N$ 的部分，由谱上盖及最后一段固定径向时间的有界核，从二次范数换成上确界后总费用至多 $C_N L^{-N}\sum_l(1+l)^N\|J_l\|_\infty$。对 $d<N$ 的有限多个分量，内项的系数之和等于负的尾项之和，因而同样快速下降。外字母条件均值经球面分隔至多付这一上确界，剩余 $a_l\ge L/8$ 的原尾直接用上确界。得到对 $J\in\bigcap\ker m_d$

$$
          |P_L(q_*)J|_p\le C_{p,N}(1+L)^{-N}|J|_{p'(p,N)}.         \tag{4}
$$

这里先取更大的 $N$ 再用 (1)。

反过来，令 $v$ 是能量 $d$ 的球面态，以 $U_{0,4L}v$ 测试 $J$。它有统一上确界，且可以用薄开壳读出。给定全部字母后的投影，可换成只读 $Q_L$ 外字母的函数，误差 $C L^3 e^{-c L}\|v\|$。确实每改动一枚内字母，后验只重权一枚局部的有界似然比，分母有正下界，用[条件协方差 (2)](../../20261211-ising-c4-07-radial-comparison/spectrum/project.md)即得指数界。将内字母逐个冻结即可。所以若 $J\in\mathcal N_*$，该配对乘 $(4L)^d$ 仍趋零。对 $J$ 截去 $a_l\ge L$ 的项后再传到所测球面，所得极限正是 $(m_d(J),v)$，证第一式。

对半径 $C(1+l)$ 内的有界原场读数 $F$ 或细层读数，其条件投影 $\mathcal P_A F$ 到所有本层字母后满足

$$
   m_d(\mathcal P_A F)=m_d(F),\qquad
             |\mathcal P_A F|_p\le C_p(1+l)^{p+c_0}\|F\|_\infty .   \tag{5}
$$

后一式可将[条件投影 (1)](../../20261211-ising-c4-07-radial-comparison/spectrum/project.md)的连通指数展开在半宽 $C'(1+l)^3$ 之前只用概率上盖，之后的余项按指数求和。此法给幂次 $3p+c_0$ 也足够。若取上面所写的 $p+c_0$，改用逐枚外字母重权。距支撑 $k$ 以外每改一枚外字母，按条件协方差上盖至多 $Ce^{-ck}\|F\|_\infty$，此时把单个似然比作固定小支撑项。按距离求和，支撑半径只付 $C(1+l)+k$ 和多项式的壳点数。前一式用 $U_{0,R}v$ 测试，$F$ 支撑固定时，条件协方差误差乘 $R^d$ 仍趋于零。$R_*$ 正是从细层到粗层的这种投影，原长度改为 $1/b$，故 (3) 第二式成立。

## 非共振的左右逆

令 $\lambda=b^{-d}>0$，$\mathcal H_d$ 是对应的径向空间，不存在此能级时令它为零。定义 $U_d:\mathcal H_d\to\mathcal S$ 为半径一的代表投到全部字母。由 (5)，$m_e U_d=\delta_{ed}1$（不同能级时理解为零映射）。有连续算子 $G_d$ 使在 $\mathcal S/\mathcal N_*$ 上

$$
  (R_*-\lambda)G_d=G_d(R_*-\lambda)=1-U_d m_d,
                 \qquad m_d G_d=0 .                               \tag{6}
$$

确实，对每个 $W_l$ 在 $\mathcal H$ 中取

$$
            Z_l=(S_{\log b}-\lambda)^{-1}
                           (1-\operatorname{pr}_d) W_l ,
$$

只在正交补上求逆。因 $S_{\log b}$ 紧自伴且 $\lambda>0$，逆有界。又 $Z_l=\lambda^{-1}(S_{\log b} Z_l-(1-\operatorname{pr}_d)W_l)$，有界核和有限维能级的上确界估计给 $\|Z_l\|_\infty\le C_d\|J_l\|_\infty$。把它换回半径 $a_l$，按 (5) 投到字母并求和，使用开头的固定线性分解，即定义 $G_d$。所有 $m_e$ 坐标正是原坐标乘以 $(b^{-e}-\lambda)^{-1}$（$e=d$ 时改为零），故 (3) 给 (6)，并且 $G_d$ 保持 $\mathcal N_*$。$\lambda>1$ 时也照用，所有能级均非共振。

## 远处不可见读数的提升

对 $J\in\mathcal N_*$ 写 $P_{-1}^*=1$ 为恒等算子，$P_j^*=P_{2^j}(q_*)$。令

$$
           \sigma_q J
              =\sum_{j\ge0}(1-P_{2^j}(q))P_{j-1}^* J .
$$

由 (1)、(4) 及有限盒多项式界，此式在所有半范数快速收敛，是 $\mathcal N_*$ 上的连续线性映射。常数项由嵌套条件方程相消，等于 $J$。对 $P_L(q)$，前面 $2^j\le L$ 的项都严格消失，余下支撑尺度大于 $L$ 的项仍快速下降。因此 $\sigma_q J\in\mathcal N_q$。

反向若 $J\in\mathcal N_q\cap(\mathcal S\otimes\mathfrak n^k)$，则其第 $k$ 层在 $\mathfrak n^k/\mathfrak n^{k+1}$ 上的每个实坐标都落在 $\mathcal N_*$，因为 $P_L(q)J$ 在这层就是 $P_L(q_*)$ 作用。逐层减去相应的 $\sigma_q$ 提升，得到

$$
                        \mathcal N_q=\sigma_q(\mathcal N_*\otimes A)
                                                                    \tag{7}
$$

右侧用 $A$ 线性延拓。特别在形式环中，不能直接把基点的不可见方向略去，(7) 是其可提升的理由。

## 读出与标记

给每个固定能级 $d$，有连续 $A$ 线性读出 $L_d:\mathcal S\otimes A\to\mathcal H_d\otimes A$、反向标记 $M_d$ 及有限矩阵 $C_d$，使

$$
 \begin{aligned}
      L_d\mathcal N_q&=0,\qquad L_d R=C_d L_d,\qquad L_d M_d=1,\\
           R M_d-M_d C_d &\in\mathcal N_q,\\
    (L_d,M_d,C_d)\bmod\mathfrak n&=(m_d,U_d,b^{-d}1).
 \end{aligned}                                                       \tag{8}
$$

第二行指值域包含关系。若有有限正交对称群保持 $q$ 及规则，可让 (8) 等变。

先造 $L=L_d,C=C_d$。常数项已有。假定等式模 $\mathfrak n^k$ 已成立。以下修正都在 $\mathfrak n^k/\mathfrak n^{k+1}$ 中计算。先把 $L\sigma_q$ 在此层的误差取负，借 (4) 与连续性，它是 $\mathcal N_*$ 上由某个 $|\cdot|_p$ 控制的线性泛函组。用 Hahn–Banach 逐坐标延拓到全 $\mathcal S$ 并加到 $L$ 上。由 (7) 新的 $L$ 在所需层消去 $\mathcal N_q$。记此时 $L R-C L$ 在该层的误差为 $\Delta$。它消去 $\mathcal N_*$，因 $R$ 保持 $\mathcal N_q$，可对 $\sigma_q$ 先计算。现在改

$$
                    L\gets L-\Delta G_d,\qquad
                    C\gets C+\Delta U_d .
$$

新误差为 $\Delta-\Delta G_d(R_*-\lambda)-\Delta U_d m_d$，由 (6) 为零。且 $G_d$ 保持 $\mathcal N_*$，前一步的消去仍成立。有限次后即得。

再取 $M=U_d$ 逐层修正。假定 $L M=1$ 且 $R M-M C=\sigma_q W$ 在此前各层成立，$W$ 取值于 $\mathcal N_*\otimes A$。在新一层先加 $U_d$ 乘 $1-LM$ 的该层误差，使 $LM=1$。记 $RM-MC-\sigma_q W$ 的该层误差为 $Y$。由 $LR=CL$ 得 $m_d Y=0$。改 $M\gets M-G_dY$，不动 $LM$，而新误差由 (6) 落在 $\mathcal N_*$，可加进 $W$。常数项的误差也按 (6) 落在 $\mathcal N_*$。如此逐层完成。有限对称下所有基点构造可取等变，线性延拓与各层修正可用群平均保持等变。
