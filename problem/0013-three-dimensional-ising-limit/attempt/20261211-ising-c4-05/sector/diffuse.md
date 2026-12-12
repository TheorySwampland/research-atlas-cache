# 标记原子落在单片能量小于线性阶的部分

**ising-05，Lacia，候选证明。** 用[移动方片 (1)](sparse.md)、[对数纵带 (1)–(3)](operator.md)和[固定幂 (1)](power.md)的候选前提。与本端[标记能量检测 (5)–(6)](../evolution/lift.md#可删掉的集合)的结论相容。那里限制每条纵片可删的宽度；这里按全平面计数并给出删完后的算子。

## 子空间与结论

沿用[对数纵带](operator.md)的自由超滤和 $\mathcal K$。取真面标记空间的 Hilbert 超积 $\mathfrak H$，固定切线，单项空间为 $L^2(\pi M)$。定义等距
$$
           I_*:\mathcal K\to\mathfrak H,\qquad
        I_*\left(\sum_i h_i\otimes\phi_i\right)
           =\left[\sum_i h_i(y)J_\delta\phi_i\right],
          \qquad J_\delta=D A^{-1/2}B_\delta^* .
$$
在连续紧支横窗的有限和上，范数等式由[推进强极限 (1)](../boost/strong.md)及极化，故延拓至 $\mathcal K$。在 $\mathfrak H$ 上，连续函数 $F(v,u)$ 逐项以
$$
                    v=|x|/\delta,\qquad
                    u=|x|/(\delta\log(1/\delta))
$$
作乘法。两条非负轴各作一点紧化，得到联合谱投影，令 $P_{\log}$ 表 $\{v=\infty,\ u<\infty\}$ 的投影。其压回即为 $\widetilde Q_{\log}$。这里不是在有限 $\delta$ 时取事件 $v=\infty$。

令 $P_S$ 为任一[允许删去的方片族](sparse.md)的逐项乘法投影。片数上盖为 $C_S/\delta$，常数可依赖族，但与尺度无关。只取确定集合。作投影上确界
$$
        P_{\rm cell}=\bigvee_S P_S,\qquad
        Q_* = I_*^* P_{\log}(1-P_{\rm cell}) I_* .
$$
这些投影彼此交换。取上确界时各项在超积内作用，不先在每个正尺度把所有可能的删片作并。则 $Q_*$ 与 $b$、$y$、$\lambda$ 的全部有界读数及横向平移强交换，且有固定 $P<\infty$ 和 $c>0$ 使
$$
        \boxed{\qquad
             c w_y^P\le Q_* \le \widetilde Q_{\log}\le1 .
            \qquad}                                                 \tag{1}
$$
这说明每枚原子的必要能量中至少有一份，连任意线性数量的移动方片都不携带。下节赋予这一说法精确的单片读数。

## 还原为单片质量

在源真面任取一份随尺度变化的边长 $\delta$ 的方格分割。对 $\zeta=[\zeta_\delta]\in\mathfrak H$，置
$$
        m_\delta(C)=\|\mathbf1_C\zeta_\delta\|^2,\qquad
        V_{\delta,l}=\bigcup_{C:\ m_\delta(C)>\delta/l} C ,
                    \qquad l\ge1 .
$$
这里可取任一范数一致有界的代表。则
$$
    \boxed{\quad
          P_{\rm cell}\zeta =
                 \lim_{l\to\infty}[\mathbf1_{V_{\delta,l}}\zeta_\delta] .
         \quad}                                                     \tag{2}
$$
确实 $V_{\delta,l}$ 至多有 $l\sup_\delta\|\zeta_\delta\|^2/\delta$ 个格，可扩至允许的方片族，因此右端极限存在且位于 $P_{\rm cell}$ 中。另一方面任一允许方片族至多碰到 $C'_S/\delta$ 个格，在 $V_{\delta,l}$ 外所能读到的二次质量至多 $C'_S/l$。故右端与 $\zeta$ 的差被各个 $P_S$ 消去，得式。该极限与方格和代表都无关。

例如取 $\zeta=I_*F$，$F$ 为上述稠密有限和，代表按定义选取。$0\le p_R(v)\uparrow\mathbf1_{\{v=\infty\}}$ 的递增连续逼近一般不存在，故这里从上取递减的连续窗 $p_R$，在 $v\le R$ 为零、$v\ge2R$ 为一。另从下取连续 $q_K(u)\uparrow\mathbf1_{\{u<\infty\}}$，在 $u\le K$ 为一、$u\ge2K$ 为零。按 (2)，
$$
 \langle F,Q_*F\rangle
   =\lim_{l\to\infty}\lim_{K\to\infty}\lim_{R\to\infty}
      \lim_{\rm ultra}
       \sum_{C:\ m_\delta(C)\le\delta/l}
             \int_C p_R(v)q_K(u)|\zeta_\delta|^2\,d\mu ,
        \qquad  \mu=\pi M .                                         \tag{3}
$$
因此 (1) 给出缩小单片质量门槛后仍保留的下盖。单片是二维真面方格，分母 $\delta$ 是边长。

## 交换与下盖

对任一 $S$，考虑 $I_*^*P_{\log}(1-P_S)I_*$。它与 $y$ 强交换，因 $I_*$ 交织连续横向乘法。与给定 $y$ 外全部光向能量 $b\mathbf1_{\{z\ne y\}}\lambda(dz)$ 的交换，用[对数纵带的提升](operator.md#加一份读出点)中不要求纵向掩膜光滑的证明。明确地，先用连续 $F(v,u)$，逐项权变成 $F(v,u)(1-\mathbf1_{S_\delta})$。在固定紧横片上，该权仍一致有界；外部能量支撑与横片留有正距时，t16x [互离位置 (5) 后的第二种证明](../../20261211-ising-kac-fold/path/strip.md#与横窗外的光向能量对易)照用。先紧截原始 $x$，由真实位置集中可撤去。再按联合谱逼近 $P_{\log}$。各族对有限并封闭，所以 $P_S$ 按包含关系成递增网，强趋 $P_{\rm cell}$。由此上述交换传给 $Q_*$。

与 $b$ 的交换须在取全部删片后使用。源面平移 $\sqrt2\delta t$ 交织到 $\mathcal K$ 上为 $e^{itb}$，因为在每个固定源上 $e^{it(b-\delta^2a)}\to e^{itb}$，符号取同[光动量稿](operator.md#光动量)。它置换所有允许删片，保持 $P_{\log}$。后者可先对 $u$ 作连续窗，再对 $v=\infty$ 用 Lipschitz 常数 $O(1/R)$ 的窗，平移对 $v$ 的改变有固定上盖。横向平移也置换全部删片，且保持 $P_{\log}$，在 $\mathcal K$ 上同时移动读出点与真面波。于是 $Q_*$ 与这些平移强交换。$b$ 及外部能量合起来给 $b w_y$，又有 $y$ 乘法，故与整份 $\lambda$ 交换。

在 $1\le b\le2$ 带上，用[删片 (1)](sparse.md)于 $\psi=b^{-1/2}\phi$。按[对数纵带 (1)](operator.md#光动量)的同一归一与连续闭包上盖，对每个 $S$ 得
$$
    I_*^*P_{\log}(1-P_S)I_*
           \ \ge\ c_\eta w_y\mathbf1_{\{w_y\ge\eta\}}
                         \qquad\text{在该带夹取后}.
$$
这里先对 $h\otimes\phi$ 证明，允许任意固定物理紧带的 $\phi$，再在 $b$ 带按普通范数逼近。对 $h$ 由连续横窗序延拓到 Borel 片，对互不交的横片可按平方相加，故传到该带上的全部标记向量。常数可取 $c_\eta=c_*\eta^M$，对所有删片族统一。取递增网得同一下盖于 $Q_*$。

其余 $b$ 带按[光动量稿](operator.md#光动量)以源平行推进归一。改变 $\delta$ 为固定正倍后，允许删片的子空间不变。确实每个旧方片只须常数个新方片覆盖，反之同理；$P_{\log}$ 也不变。用与 $b$ 及 $w_y$ 的交换，依次在 $b$ 及 $w_y$ 的二幂段求和，得 (1)。没有断言 $Q_*$ 是投影，也未从该交换推出其与法向动量 $a$ 交换。
