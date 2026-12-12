# 远环上的两种二次型与有号流

本端 ising-c2-08，Lacia。取三维最近邻单位耦合精确临界零场无限自由态的一枚实际磁切线。采用 02 [单磁奇异流 (1)–(4)][boundary]和[出入流 (1)–(8)][current]的候选前提，含相应奇扇区的无原子。**附加假设**仅在这里固定的 $z>0$ 有
$$
       u=J_X[(m^2+z)^{-1}],\qquad
         \mathcal J\kappa u=0,\qquad
         \mathcal J=MS,\quad \kappa=\mu(x^2).
$$
这里 $M$ 为全质量，$S$ 为有号静止自旋，$\mathcal J u=0$ 原本成立。还用 10 [单标记临界尾 (2)–(5)][cubic]和 02 [磁波图 (2)][variance]，实光滑紧窗柱函数的链式含义同 02。以下不假设全部磁子空间约化 $\kappa$。

令 $\xi=u/\|u\|$，$E$ 为这枚单位波的内部位置谱期望，$p$ 为其交换概率，$W=(M^2+z)^{1/2}$。$F$ 是任意固定实光滑柱函数，用有限个 $p(f_i)$，$f_i$ 实光滑紧支。用 $\epsilon=\pm1$ 表远环方向。02 出入流给正泛函 $I_\epsilon$，对 $g\in C_c^\infty(0,\infty)$，
$$
 \lim_{R\to\infty}R^3 E[F p(g(\epsilon x/R))]
             = I_\epsilon(F)\int_0^\infty g(t)t^{-4}dt .
                                                                    \tag{1}
$$
两份 $I_\epsilon(1)$ 相同且严格正，等于 $E[\kappa p(|x|)]$，由 10 的归一读数直接移项。写 $D=I_+-I_-$。$D(F)=E[\kappa LF]$，$Lp(f)=p((x^2+\kappa)f'-2xf)$。若对所有 $F$ 有 $D(F)=0$，02 已给按真长度条件化的整份圆周转动不变。

## 不含尖点取值的反测

小动量的**奇**项有
$$
 \boxed{\quad
   \lim_{q\downarrow0}
        \frac{\langle F\xi,\mu(\sin(qx))\xi\rangle}
             {q^3\log(1/q)}
                          =-\frac16D(F).
    \quad}                                                         \tag{2}
$$
实偶的对应式见 t16w [三次项 (2)](../../20261211-conformal-locality/escape/far/cubic.md)。这里分母多一枚对数。$F=1$ 读不到两端的差。对所有实紧窗柱函数，若在任何一列正 $q$ 趋于零时左侧为零，即得所需条件旋转。允许不同测试选不同列。

证明以 $\mu(x)=0$ 扣去 $qx$，在 $|x|\le1/q$ 留三次项。由 (1) 和正性，$E p(R\le |x|\le 2R)\le CR^{-3}$。故内区五次余项和外区常数、一次项的总费用均为 $O_F(q^3)$。每份 $R<|x|\le2R$ 上 $E[F p(x^3\mathbf1_{\rm 环})]$ 趋于 $(\log2)D(F)$，由 (1) 的弱收敛和两端点无极限质量可用锐窗。取二幂 Cesàro 和，首尾各至多一次有界的余项，得 (2)。同样对 $D$ 非零的必要条件是该归一在某个有限乘积 $F=\prod p(f_i)$ 保留非零极限，因有限盒上多项式稠密。

## 单侧和两侧的普通波

取非零实 $g\in C_c^\infty(0,\infty)$。写
$$
     Z_R^\epsilon=R^{5/2}F p(g(\epsilon x/R))\xi,\qquad
                         Z_R=Z_R^++Z_R^- .
$$
有
$$
 \boxed{\begin{aligned}
    \|Z_R^\epsilon\|&\to0,\\
    \|W Z_R^\epsilon\|^2&\longrightarrow
                           I_\epsilon(F^2) \int_0^\infty (g')^2t^{-4}\,dt,\\
   \frac{2}{R}\langle Z_R^\epsilon,\mathcal J Z_R^\epsilon\rangle
          &\longrightarrow \epsilon I_\epsilon(F^2)
                 \int_0^\infty t\left|\left(g(t)/t^2\right)'\right|^2dt .
 \end{aligned}}                                                     \tag{3}
$$
换成 $Z_R$ 时第二行把 $I_\epsilon$ 换成和，第三行把 $\epsilon I_\epsilon$ 换成差 $D$。自旋配对按 $W,W^{-1}$ 的型读。后两行各自的正积分皆严格正。特别，令 $0\le s<1$，则
$$
 \boxed{\quad
   \|W^{-s}\mathcal J Z_R^\epsilon\|/R\to\infty
                   \qquad\text{若 } I_\epsilon(F^2)>0 .
         \quad}                                                     \tag{4}
$$
允许取无穷值。换成 $Z_R$ 时 $D(F^2)\ne0$ 蕴含同样发散。由极化，若每个 $F$ 的两侧和满足 (4) 左边有有限下极限，便得 $D=0$。只需固定一枚 $g$。单侧上盖与此不同，即在真长度保持零自旋的假设下也会失败。

## 二次型计算

令 $G=p(g_R)$，$g_R(x)=g(\epsilon x/R)$，$P_R=p(RI)$，$I$ 为离零紧环并含两种符号的支撑。由 02 [二次采样 (7)][current]，$E P_R^2=o(R^{-5})$，故 (3) 第一行成立。$FG$ 在单点零概率消失，其作用消去磁源，故
$$
 \begin{aligned}
    \|W FG\xi\|^2&=E\,[p(v^2)-p(v)^2],
    &v&=F g_R'+G\sum_i F_i f_i',\\
    2\langle FG\xi,\mathcal J FG\xi\rangle&=E\,\mathcal B(FG,FG),\\
    \mathcal B(p(f),p(h))&=p(xf'h'-(fh)')+p(f')p(h)+p(h')p(f).
 \end{aligned}
$$
前者由 [02 (4) 的证明][boundary]及 $G\Phi=0$，后者将双重对易子在 $\xi$ 上配对并用 $\mathcal J\xi=0$。$F_i$ 是柱函数的偏导。每个 $R$ 分别在相应的图中使用，未取一致图前提。

第一式的 $p(v)^2$ 和含 $G\sum_i F_i f_i'$ 的平方是 $O_F(P_R^2)$，用相乘支撑分离或 Cauchy 处理交叉项。主项为 $R^{-2}E[F^2p((g'(\epsilon x/R))^2)]$。乘 $R^5$ 用 (1) 即得第二行。对第三行，
$$
 \begin{aligned}
 \mathcal B(FG,FG)
    &= F^2\mathcal B(G,G)+2FG\,\mathcal B(F,G)+G^2\mathcal B(F,F)\\
    &=\frac{\epsilon}{R}F^2
        p\big((t g'^2-2gg')(\epsilon x/R)\big)+O_F(P_R^2) .
 \end{aligned}
$$
因 $G$ 的窗与各固定窗最终不交，$\mathcal B(F,G)=O_F(P_R)$。乘 $R^4$ 用 (1)，所得常数
$$
      \int_0^\infty (t g'^2-2gg')t^{-4}dt
             =\int_0^\infty t\,|(g/t^2)'|^2dt
$$
由一次分部即得。两侧和可直接换 $g_R$ 为两个窗相加，非线性误差仍以同一 $P_R^2$ 支付。由 (3) 前两行 $\|W^s Z_R^\epsilon\|=o(1)$，与第三行配对即证 (4)。

以上还说明 $W Z_R^\epsilon$ 弱趋零，且任一固定质量带上都强趋零。因而在 (3) 给出的非零质量型极限中，不能用固定低质量的转动图替换全输出。并未据此推断自旋配对的所有贡献都来自高质量，后者还含无界自旋。未得到两端通量相等。

[boundary]: ../../20261211-ising-c4-02-entropy/pencil/boundary.md
[current]: ../../20261211-ising-c4-02-entropy/pencil/current.md
[cubic]: ../../20261211-ising-c4-10-replica-coupling/orbit/cubic.md
[variance]: ../../20261211-ising-c4-02-entropy/front/variance.md
