# 单路径的普通梯度趋于对数正态乘子

依[规则表 (1)–(4)](array.md)，另用 t16v 的[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)。以下每一固定终深仍先取规则表的逐次大半径极限，随后令 $n\to\infty$。这个次序下的结论允许在原格逐个 $n$ 选足够远的实际表。时钟参数 $A>0$ 固定。

## 均匀站

记原始实输入为 $z_i=\lambda\sigma_i+\tau_{ki}$。各次方差、门系数均在求导时固定。令 $F=W_n$ 是按[规则表 (2)](array.md)更新后的单个实函数。在 $M$ 枚最终位置上独立于场均匀选 $I$，定义
$$
                P=M\,\partial_{z_I}F .
$$
记 $\widetilde P$ 为起步后的相应变量的极限。具体地，用[标量稿 (3)](flow.md)中 $q=1$、$u=1/2$、$V=V_{\rm in}$ 的起步变量，取 $J$ 是独立均匀的 $D$ 内位置，则
$$
   \widetilde P=
       1+\epsilon_0(f(J)\cos(\eta_0 U_f/\sqrt B)-c).
$$
它在 $[1/2,3/2]$ 内且均值一。零起步时等于一。

主段定义普适常数
$$
 \begin{aligned}
 m&=\exp(-\eta^2\|w\|_2^2/2),\\
 \Delta&=\tfrac12\|w\|_2^2(1+\exp(-2\eta^2\|w\|_2^2))-m^2>0 .
 \end{aligned}
$$
$\Delta$ 是 $w(J)\cos(\eta G(w))-m$ 的方差，严格正性用 $w\ne0,\eta>0$。则取 $\mathcal N$ 为独立于 $\widetilde P$ 的标准正态数，有
$$
   \boxed{\quad
       P\ \Longrightarrow\
          \widetilde P\exp(A\sqrt\Delta\,\mathcal N-\tfrac12 A^2\Delta),
       \qquad E P^r\longrightarrow E\widetilde P^r\,
                    e^{r(r-1)A^2\Delta/2}
             \quad(r\in\mathbb R).
   \quad}                                                           \tag{1}
$$
包括任意固定负阶。这里是均匀抽一站的梯度，**没有**断言给定同一张原始自旋表后的经验律集中，或带磁荷标记时仍有这个分布。

## 复制时的独立性

对任一步，均匀叶先选一枚均匀子块 $s$，再在其中取独立均匀位置。由链式法则
$$
        P'=P_{\rm old}^{(s)}
          \big[1+\epsilon(f(x_s)\cos(\eta S_f/\gamma)-c)\big] .    \tag{2}
$$
固定旧表后，当 $R\to\infty$，括号与旧梯度渐近独立。事实上从 $S_f/\gamma$ 中删掉所选 $s$ 项的绝对代价至多 $C_{\rm old}/(N b_R)=o(1)$，因为旧读数有界、$\gamma/b_R$ 趋于固定正数，$N b_R^2$ 也趋向正数。删去后，其余读数与这块相距比旧表直径任意大的倍数，按相对混合，任意有界连续测试与该块测试的协方差一致趋零。两层独立，固定 $k$，故两份误差都可用。再将删去的项恢复，其分布极限就是规则表 (3)，与所选 $s$ 无关。对 $s$ 均匀平均即得这个独立性，位置在极限中也与上述两者独立。

由每步连续性和固定深度的有界正上下界，按外到内的次序取极限后，$P$ 与下式同律，
$$
                P_0\prod_{i=0}^{n-1}(1+\epsilon R_i),\qquad
 R_i=w(J_i)\cos(\eta U_{w,i}/\sqrt{B_i})-c_i .                     \tag{3}
$$
这里 $P_0$ 是本次 $q$ 下的起步梯度，所有因子相互独立。各 $R_i$ 用相应的标量递推状态，每个 $J_i$ 都独立均匀。特别 $E R_i=0$、$|R_i|\le C_w$、$EP_0=1$。状态参数由原本的平均场律递推，未随已经取到的梯度因子改变。

## 方差与极限

由[标量稿 (8)](flow.md)，$B_i\gtrsim_A\min(i+1,\sqrt n)$。因此 $U_{w,i}/\sqrt{B_i}$ 在二次空间中与相应 $G_i(w)$ 的差为 $O(B_i^{-1/2})$，不用 $u_i$ 收敛。故 $n^{-1}\sum_i E R_i^2\to\Delta$。对任意固定复数 $r$，取实对数定义复幂，由有界 Taylor 余项，
$$
 \log E(1+\epsilon R_i)^r
     =\tfrac12 r(r-1)\epsilon^2 E R_i^2+O_r(\epsilon^3).
$$
对数取一附近的分支。$n\epsilon^3\to0$，相乘后对实 $r$ 得矩结论，对纯虚 $r$ 得对数的特征函数结论，故有 (1)。

同样用一次微分，或对 $r$ 的紧圆盘作一致收敛后取一阶导数，得到
$$
        E[P\log P]\longrightarrow
               E[\widetilde P\log\widetilde P]+A^2\Delta/2 .
$$
在 (3) 中 $EP=1$，故左侧也是用该密度改变均匀站和原记录的联合律后所得的相对熵。用 $\chi=\log(E P^2/(E P)^2)$ 记普通梯度的二阶代价，则在[规则稿 (5)](array.md) 的见证上
$$
              \lim_{A\to\infty}\lim_{n\to\infty}
               \frac{|L_{n,A}|}{\sqrt\chi}
                  \ \ge\ c_\eta c_w/\sqrt\Delta>0 .               \tag{4}
$$
所以要用梯度代价直接排除不同固定倍率极限，足以对这一族给 $o(\sqrt\chi)$ 的对数磁荷比上盖，甚至允许小于右侧的首项常数。前件未得。与 t16v [梯度相对熵 (7)](../../20261211-tangent-uniqueness/defect/decimation/entropy.md) 的熵不同，这里输入为实线性和上的导数，且两层权比经 $\lambda$ 校准。该稿还有原表二点行和因子，在本文表上增长很快。
