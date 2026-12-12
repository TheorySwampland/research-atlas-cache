# 两条带缺失造成的上下整面信息

**ising-c4-05 子研究，Lacia 的条件证明。** 使用[增量二次变差 (1)](variation.md)、[线标记 (1)–(6)](line.md)、[双侧积分式 (1)](integral.md)、本端[整面条件相对响应 (3)](../information/strip.md)、[单孔似然 (4)](../action/strip.md)及[跨板平方 (1)–(2)](../action/fisher.md)。沿用各篇候选前提。与[两枚方孔 (1)–(4)](../action/mirror.md)相比，本页直接计算上下记录之间的条件互信息，允许孔沿一条线保持固定长度。

## 给定带外时的整面互信息

固定任一实际切线，取整面 $A=\eta_T,B=\eta_{-S}$，$T,S>0$。两面均可保留全部磁迹。中面上挖去 $U=(-d,d)\times I$ 以及可选的 $V=(-d,d)\times J$，其中 $I,J$ 为相隔正距的固定有界区间。记余部 $o$，$D=I\cup J$，也允许 $D=I$。$A,B$ 给定完整中面 $\xi$ 后独立。使用[首胞单位](unit.md) $C_d=C(X_{[d]})$，记 $\mathcal M_H^D$ 为[弧长能量](variation.md)，$J_T(y,z)$ 为[跨板平方稿](../action/fisher.md)中给定中面后的相对预测改动核，$J_S$ 按下侧反射。则有
$$
 \boxed{\quad
       \frac{I_o(A:B)}{d^4 C_d^2}
          \longrightarrow \frac12\iint_{D\times D}
              J_T(y,z) J_S(y,z)\,\mathcal M_H^D(dy)\mathcal M_H^D(dz)
                                      \qquad\text{于 }L^1(\pi).
       \quad}                                                       \tag{1}
$$
$J_T,J_S$ 在固定位置紧片上有确定上盖及统一 Hölder 模，允许 $y=z$。

令 $\mathsf I_\varnothing=I(U:V\mid o)$，$\mathsf I_T,\mathsf I_{-S},\mathsf I_{T,-S}$ 分别另给上、下及上下两份报告，**均已对所给条件平均**。则
$$
 \boxed{\quad
   \lim_{d\downarrow0}\frac{
      \mathsf I_\varnothing-\mathsf I_T-\mathsf I_{-S}+\mathsf I_{T,-S}}
                              {d^4 C_d^2}
       = E\iint_{I\times J} J_T(y,z)J_S(y,z)
                                \,\mathcal M_H^I(dy)\mathcal M_H^J(dz)\ge0 .
       \quad}                                                       \tag{2}
$$
该极限随 $T,S$ 分别增大而非增，混合矩形差非负。先取带宽极限再令 $T,S\downarrow0$ 时，右边趋于 $\iint_{I\times J} j_X^\circ(|y-z|)\,dy\,dz$，为[未给报告时的极限](integral.md)按同一分母归一后的一半。

## 任何分类下的一阶增量

先给上面作有限分类，标签 $a$。写
$$
  p_a=P(A\in a\mid\xi),\quad p_a^o=P(A\in a\mid o),\quad
   \alpha_a(y)=\lim_{l\downarrow0}
      \frac{E[A_l^y\mid\xi,A\in a]-E[A_l^y\mid\xi]}
                    {\Gamma_\xi(A_l^y,H)} .
$$
$A_l^y$ 是标准小磁窗，不是上面分类。零概率标签可忽略。下侧记作 $q_b,q_b^o,\beta_b$。所有下列误差对标签个数和概率统一。$a_i$ 是线标记稿中第 $i$ 胞的几何权，与标签 $a$ 无关。沿每段从左至右逐胞给出，先 $I$ 后 $J$。记 $D_i$ 为相应的条件鞅增量，$z_i=D_i u_H$。置 $S_D=\sum_{i\in D}a_i^2$。有
$$
 \begin{aligned}
     &p_a=(1+O(d^{p-1}))p_a^o,\qquad
        |\alpha_a(y)-E[\alpha_a(y)\mid o]|\le C d^\eta ,\\
     &\sum_i E\!\left[
         \left|\frac{D_i p_a}{p_a^o}
                    -E[\alpha_a(y_i)\mid o]\,z_i\right|^2
                                            \,\middle|\, o\right]
                            \le C d^{2\eta} S_D .
 \end{aligned}                                                       \tag{3}
$$
$p>1$ 取自由壁臂幂，$\eta>0$ 可缩小，$y_i$ 为胞心。下侧有同一结论。

为证，先在原格固定一枚胞。改变它对上侧远事件概率的相对变化至多 $C a_i$，见[整表改变 (3)–(4)](coupling.md)。沿全部胞望远镜得首个界。固定几何后 $d$ 充分小，所有 $p_a^o>0$ 的标签在补表中都有同样的相对下盖。由[整面响应 (3)](../information/strip.md)给 $\alpha_a$ 的确定上盖及 Hölder 模。以宽度 $r=d^\theta$ 的有限窗取代极限，代价为 $C r^{\eta_0}$。该窗投到清洁小壳后有界，与标签一起作远读数。改变一胞，对所需矩的绝对误差至多 $C (d/r)^p$，凡含标签指示的矩，误差另乘 $p_a$，由实场相对表或同一远似然比较。$p_a$ 自身的相对变化已控制，磁参考分母有多项式下盖。因此[双带积分稿 (5)](integral.md)同一选取 $\theta$ 的办法，使比值在整份补表中振荡至多 $C d^\eta$，不损失小概率标签。证次个界。

用[单孔似然 (4)](../action/strip.md)的保留条件一次矩版本，对每个胞得到
$$
  \left|\delta_j p_a/p_a^o
        -E[\alpha_a(y_j)\mid o]\,\delta_j u_H\right|
                                    \le C d^\eta a_j .
$$
这里 $\delta_j$ 改变一胞的全部记录。固定 $i$，把系数改成 $y_i$ 处所取的值，右边只需再乘 $C(1+|j-i|)^\eta$。两个区间沿公共网格计距离。按[增量稿 (6)](innovation.md)的冻结估计，
$$
       \left| D_i p_a/p_a^o-E[\alpha_a(y_i)\mid o]z_i\right|
               \le C d^\eta\sum_j(1+|j-i|)^{1-2p+\eta}a_j .
$$
取 $\eta<2p-2$，由 Young 即得 (3) 的末式。传到切线时先用固定 $d,r$ 及有限标签，有限组条件概率和磁预测均可用[片迹强逼近](../../20261211-tangent-uniqueness/fk/subplane.md)。分母 $p_a^o$ 可先限在大于固定小数处，随后去掉该限制。任意固定有限分类从连续性集的柱分类逼近，条件期望在二次空间收缩，有限窗比值在标签概率为正的部分依概率收敛，统一相对上盖传递全部不等式。最后用整面响应的统一误差换回极限。只需使用一列生成整面资料的有限分类。

## 两份得分的乘积

给定 $o$ 记
$$
     \nu_d=\frac{\sum_i E[z_i^2\mid o]\,\delta_{y_i}}{d^2 C_d}.
$$
$\nu_d$ 配任一固定连续权的一次极限为 $\mathcal M_H^D$。确实首段用[二次变差 (1)](variation.md)含另一段未给的版本。次段仅余一条未读带，使用同稿单带版本，再向 $o$ 投影。后者对固定一次函数强趋恒等。另有
$$
        \nu_d(D)\le C S_D/d^2,\qquad
                \{d^{-4} S_D^2\}_{d\downarrow0}\text{ 一致可积},
$$
可将边缘胞的原子放在相应区间闭包内，或以全质量计。首式按 (3) 后的单侧冻结界用于 $u_H$，次式用[线标记稿 (1)–(3)](line.md)中**各段单独**的弧长近似量二次收敛。

给定 $o$，按上下条件边际积归一，标签联合表的密度减一为
$$
 \begin{aligned}
    R_{ab}
       &=\frac{\operatorname{Cov}(p_a,q_b\mid o)}{p_a^o q_b^o}\\
       &= d^2 C_d\int \bar\alpha_a(y)\bar\beta_b(y)\,\nu_d(dy)
                                                 + O(d^\eta S_D),
 \end{aligned}                                                       \tag{4}
$$
其中横线为给 $o$ 的条件均值。第一行由给完整中面后的上下独立，第二行由两列鞅的同次增量配对及 (3)。各自增量的条件方差之和为 $O(S_D)$，故交叉误差也有该上盖。$S_D\le C d^{2p-1}$，因此熵可一致二次展开。将 (4) 平方、以 $p_a^o q_b^o$ 相乘并相加，得
$$
 I_o(A_{\rm fin}:B_{\rm fin})
   =\frac{d^4 C_d^2}{2}\iint
        J_{T,{\rm fin}}(y,z) J_{S,{\rm fin}}(y,z)\,\nu_d(dy)\nu_d(dz)
                                                +O(d^\eta S_D^2) ,
                                                                    \tag{5}
$$
其中 $J_{T,{\rm fin}}=\sum_a p_a\alpha_a(y)\alpha_a(z)$，另一面类似。这里已用 (3) 首行把系数及各边际换回整面版本，仍保留同一绝对误差。

固定 $d$ 先取递增的有限分类。完整中面已给时，$\alpha_a(y)$ 是[逐底面稿](../action/fisher.md)的 $\alpha_T(y)$ 再给分类的条件均值。用有限小窗的塔式先证，再取一致极限。因此 $J_{T,{\rm fin}}\to J_T$，对固定位置先取条件平方差期望，随分类单调趋零，固定 $d$ 仅需有限个胞心。互信息按递增生成分类单调趋于完整信息，(5) 的误差对全体分类一致。然后取 $d\downarrow0$，用紧片确定 Hölder 模、固定网格逼近与上述一致可积性得 (1)。

最后由互信息链式法则和完整中面上的条件独立，
$$
 \mathsf I_\varnothing-\mathsf I_T-\mathsf I_{-S}+\mathsf I_{T,-S}
       = I(A:B\mid o)-I(A:B\mid o,U)-I(A:B\mid o,V).
$$
各项有限，因为改变全部条带对任意上侧、下侧事件的条件似然比均在确定正界内，见 (3)，两侧在完整面上独立。对三项分别使用 (1)，去掉各段自身的平方项后，只余跨段积，得到 (2)。符号及压近极限由[逐底面平方 (1)–(2)、(7)](../action/fisher.md)给出。

**界限。** (2) 没有单独给 $\mathsf I_T-\mathsf I_\varnothing$ 定号。它也不判定[固定倾斜的有号导数](signal.md)的符号。
