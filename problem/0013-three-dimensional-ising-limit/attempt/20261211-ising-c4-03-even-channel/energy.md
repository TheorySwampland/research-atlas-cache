# 一步物理能量与单站热浴在远读数上渐近成比例

本端 `ising-c4-03`。固定题定三维临界自由态。采用[平均秩一](annealed.md)、[两次翻号](derivative.md)、[热浴局部化](locality.md)，并用 ising-c4-05 在 `4c6016c` 的[层热浴 (1) 及其条件方差界](../20261211-ising-c4-05/layer.md)。这是条件推导，尚未独立审读所有上游证明。此前的全空间双侧常数比较在这里仅用于特定的远端预测。本页要取得一个与读数和格宽都无关的**同一比例常数**。

## 结论

令 $\eta$ 为真实零层自旋，$\pi$ 是它的边际，$\xi$ 为与之相邻的下层，$\nu_\xi$ 是给定下层的 $\eta$ 条件律。$T$ 是从 $\eta$ 向 $\xi$ 的条件期望，平移后在 $L^2(\pi)$ 中作用。写
$$
 \begin{split}
 \mathcal D(u,v)&=\langle u,(I-T^2)v\rangle
                       =E_\xi\operatorname{Cov}_{\nu_\xi}(u,v),\\
 \mathcal E(u,v)&=\sum_i E_\pi[
                 \operatorname{Var}_{i,\pi}({\bf1}_{\eta_i=+})\,D_i u\,D_i v] .
 \end{split}
$$
第二式的方差给定**本层其余全部站**，$D_i$ 为置正减去置负。$\Gamma_\eta$ 记给定零层后的正半空间协方差。

取与[两次翻号稿](derivative.md) 相同的一对有界远端读数 $F,G$。$u=E[F\mid\eta]$、$v=E[G\mid\eta]$。置 $i^+=i+e_3$，
$$
       \mathcal B(F,G)=\sum_{i\in\Pi}
          E_\pi[\Gamma_\eta(\sigma_{i^+},F)\Gamma_\eta(\sigma_{i^+},G)] .
$$
存在只依赖本模型的常数 $c_D,c_E>0$，使
$$
 \boxed{\quad
   \begin{split}
      \mathcal D(u,v)&=c_D\mathcal B(F,G)+o(R^{-1}),\\
      \mathcal E(u,v)&=c_E\mathcal B(F,G)+o(R^{-1}).
   \end{split}\quad}                                                \tag{1}
$$
两种余项对每个固定几何范围和统一上确界的读数都一致。故 $\mathcal D-(c_D/c_E)\mathcal E=o(R^{-1})$，允许带号的混合配对。结论给绝对余项，没有假定每个读数都能激发 $R^{-1}$ 量级。单站磁标 $F=G=\sigma_{z_R}/g_R$ 可用清洁小盒预测读出，确实能激发这一量级。

## 真平面局部改动的共同主项

写 $z_{i,t}=i+t e_3$。若 $A$ 是只读上半空间连同底面上原点固定有限块的有界函数，把它水平平移到 $i$ 记为 $A_i$。对于两枚这样的函数 $A,H$，有一个常数 $\lambda(A,H)$ 及 $\delta>0$ 使
$$
 \begin{split}
   & E_\pi[\Gamma_\eta(A_i,F)\Gamma_\eta(H_i,G)]\\
   &\quad=\lambda(A,H)\,
        E_\pi[\Gamma_\eta(\sigma_{i^+},F)\Gamma_\eta(\sigma_{i^+},G)]
                 +O_{A,H}(s_i^{-3-\delta}),\qquad s_i=R+|i| .
 \end{split}                                                        \tag{2}
$$
$\lambda$ 有如下原格定义。令 $B_t=\sigma_{z_t}/g_t$，取
$$
  \lambda_t(A,H)=
     \frac{E_\pi[\Gamma_\eta(A,B_t)\Gamma_\eta(H,B_t)]}
          {E_\pi[\Gamma_\eta(\sigma_{z_1},B_t)^2]} .
$$
分母 $\asymp t^{-3}$，分子绝对值至多 $C_{A,H} t^{-3}$。对后者可取包住 $A,H$ 的固定内半径 $r_0$ 使用[平均秩一稿](annealed.md) 的 (2) 及平方上盖。$B_t$ 可用对应清洁盒壁预测替换。对 $T'\ge C t$，以 $B_t$ 为外参考、$B_{T'}$ 为两枚外读数，内参考为 $B_{r_0}$，用该稿 (1) 先后取 $(A,H)$ 和 $(\sigma_{z_1},\sigma_{z_1})$，得到
$$
              |\lambda_{T'}(A,H)-\lambda_t(A,H)|\le C_{A,H}t^{-\delta}
                  \qquad(C t\le T'\le 2C t).
$$
这里只比较固定倍数，分母与 $t^{-3}$ 可比。按倍径迭代，任意 $T'\ge C t$ 可写成有限个 $C$ 倍和一个介于 $C$ 与 $C^2$ 间的倍率，最后的比较仍只需固定倍数。故 $\lambda_t$ 收敛且误差 $O(t^{-\delta})$。现在取 $t\asymp c_1s_i$，$c_1$ 足够小，$F,G$ 都在所需外区。用相同两次秩一公式，先乘 $\lambda_t$ 作差，再换极限，得 (2)。求和的误差是 $O_{A,H}(R^{-1-\delta})$。底面局部有界权可乘进第一枚 $A$ 中。

若 $B$ 是固定有限个零层站，把 $\eta$ 只在 $i+B$ 改成一份指定图样 $\omega$，则
$$
 u(\eta^{i+B,\omega})-u(\eta)
     =\frac{\Gamma_\eta(J_{B,\omega}^i,F)}{E_\eta J_{B,\omega}^i},\qquad
 J_{B,\omega}^i=
   \exp\!\left(\beta_c\sum_{a\in B}(\omega_a-\eta_{i+a})\sigma_{(i+a)^+}\right).
 \tag{3}
$$
这里 $E_\eta$ 是上半空间期望。$J$ 及其倒数一致有界，常数可依赖 $B$。分母及其倒数作为底面函数可以在上确界范数中任意好地用局部函数逼近。事实上改变远底面会以趋零的相对误差改变固定近区全部图样概率，见[实场赔率 (3)](../20261211-tangent-uniqueness/box/posterior.md)。

因此，沿全部 $i$ 求和时，(3) 给出的两份改动之积再乘一枚共同平移的连续有界底面权，总有
$$
       c\,\mathcal B(F,G)+o(R^{-1})                                \tag{4}
$$
的形式。说明极限常数的取得。权和分母先按固定精度 $\epsilon$ 换成局部函数。每个 $i$ 未乘权的两个分子二次范数都是 $O_B(s_i^{-3/2})$，故总误差至多 $C_B\epsilon/R$。用 (2) 求和，先送 $R\to\infty$ 后 $\epsilon\to0$。用下文的磁标检验 $\mathcal B\gtrsim R^{-1}$ 保证所得常数随精度为 Cauchy。水平平移前的权、改动集和指定图样都必须独立于 $i,R,F,G$。

另允许权读取 $\xi,\eta$ 两层的连续函数。先给定 $\eta$，将 $\xi$ 积掉。给定 $\eta$ 后下半空间同样有远底面连续性，故所得权是 $\eta$ 的连续函数。由单点有限能，$\operatorname{Var}_{i,\pi}({\bf1}_{\eta_i=+})$ 有一致正下界。其连续性可用给定其余面记录后该站的两符号赔率，分别在上下半空间作一次有限场改动，连同同层的四个邻站计算。故 (4) 已经给出 (1) 的热浴一行。

## 物理一步

给定 $\xi$ 及 $\eta$ 的任意部分，余下 $\eta$ 表满足[局部化稿](locality.md) 的共同假设。条件方差界和有限能由[层热浴稿](../20261211-ising-c4-05/layer.md)；单站概率 $p_i$ 的影响 $|D_j p_i|$ 由可求和的 $C K(i-j)$ 上盖，$K$ 是自由半空间第一层二点。确实在只剩两站可变时，翻动一站对另一站预测的影响等于两站协方差除以所翻站的方差。上界用任意场下的协方差比较，在删站后恢复自由半空间。$p_i$ 是 $\eta,\xi$ 的连续函数，理由与上一节相同，但下方只读 $\xi_i$。

先在 $\eta$ 的有限方片 $D$ 内，给定片外自旋，对片内条件表用[局部化 (1)](locality.md)。再对其余全部记录平均。由 Cauchy 和[两次翻号 (1)](derivative.md)，右侧总误差至多
$$
                     C(\varepsilon+C_T\ell^{-1/2})/R .             \tag{5}
$$
因此可先选 $T$ 后选 $\ell$，再固定足够大的 $m$。让 $D$ 穷尽平面，左端的条件协方差平均趋向 $\mathcal D(u,v)$。给定 $\xi$ 后，远处钉扎对每个固定近区的影响一致趋零，按实场赔率即可，所以 $\nu_\xi$ 的尾是平凡的，或直接先取局部函数再用二次逼近。右端每个固定 $i$ 的块算子在 $D$ 足够大时就是整面上的同一个块算子。和式的远尾一致小，因为由局部化稿 (2)–(3)，所有块梯度的二次范数平方和至多 $C_T N(v)^2$，再与 $\sum_{i\ {\rm 远}} E|D_i u|^2$ 作 Cauchy。

所得主式为
$$
       \sum_i \int_0^T E\left[p_i(1-p_i) D_i u\,
                   D_i P_t^{W_i(m)} v \right]dt ,
 \tag{6}
$$
这里 $P$ 是给 $\xi$ 后仅在 $\eta$ 的固定块 $W_i(m)$ 上的速率一热浴。对两种起始 $i$ 站符号，有限块上的时间 $t$ 转移行之差对各终态求和为零。因此
$$
 D_i P_t^{W_i(m)}v
       =\sum_\omega c_\omega^i(t,\eta,\xi)
                    [v(\eta^{W_i(m),\omega})-v(\eta)] .
$$
系数是概率行差，平移自固定模板。其关于两层记录的连续性由有限矩阵指数及 $p_j$ 的连续性得到。$D_i u$ 也写成两份置位改动之差。积分后 (6) 是有限多个 (4) 的和。因此对每个 $\varepsilon>0$，有常数 $c_\varepsilon$ 使
$$
       \limsup_{R\to\infty} R
       \sup_{F,G}|\mathcal D(u,v)-c_\varepsilon\mathcal B(F,G)|
                                                           \le C\varepsilon .
$$
常数的选择可以用一对固定几何的磁标校验，见下文。这些常数不依赖读数几何。每个固定几何常数 $c,C_0$ 只改变误差前因子和允许使用外区的门槛，(2) 中的极限系数与几何无关。

## 磁标检验

取 $F=G=\sigma_{z_R}/g_R$，用清洁盒代表使其有固定上界。$u=T^R\eta_0/g_R$。由层传递及轴向凸性，
$$
   \mathcal D(u,u)=(g_{2R}^2-g_{2R+2}^2)/g_R^2\asymp R^{-1}.
$$
[真实二阶 (3)](../20261211-ising-c4-05/second.md) 同时给 $\mathcal E(u,u)\asymp R^{-1}$，其 (4) 说明 $D_i u$ 与 $\Gamma_\eta(\sigma_{i^+},F)$ 一致可比，故 $\mathcal B(F,F)\asymp R^{-1}$。对一般读数，$\mathcal B=O(R^{-1})$ 用[两次翻号稿](derivative.md)中一次振幅的相同上界。代入两种近似，$c_\varepsilon$ 在 $\varepsilon\downarrow0$ 时必为 Cauchy，且两种极限系数均有限、严格正。证明 (1)。

## 边界

给出平面后下一层的热浴只用来拆解 $\mathcal D$，与式 (1) 中真正单面边际 $\pi$ 的热浴 $\mathcal E$ 不同。结论只给正高度远端读数的投影，不给全部微观函数上的算子范数等价，也未由能量比的收敛推出同一临界模型在任意两个格宽上的同律。
