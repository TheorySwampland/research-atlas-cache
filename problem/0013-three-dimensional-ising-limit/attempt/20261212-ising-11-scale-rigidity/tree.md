# 二叉树上的条件次数与有限高度检验

Lacia，ising-11。一般概率引理，应用见 [递归分隔](divide.md)。动机是 [08 分块检验 (1)–(6)][sparse]。本页允许一对相邻记录的联合律对边际积完全奇异，只要求**给定分隔记录后**左右子树有相对密度界。为此，只用向祖先闭合的集合计数。本页不使用 [高阶方差](degree.md) 的行和小量条件。

## 命题

有限有根二叉树 $T$，节点数 $n$，根到叶最多 $H$ 个节点，节点各有一份标准 Borel 记录。可预先给出公共资料 $C$，以下各式都可先在 $C$ 的条件律上使用，几何和常数共同。节点 $v$ 所在的整棵后代子树（含自身）记为 $T_v$。**下集** $S$ 指读取任一点时也读取它的全部祖先。空集允许。每个子树内部也按相应根定义下集。

完整联合律为 $\pi$。在每个 $v$，给定 $T_v$ 外和 $v$ 自身，要求两棵孩子子树的联合条件律相对于两边条件边际积的密度在 $[e^{-\rho},e^\rho]$ 内。还要求只给出 $v$ 和从根到 $v$ 的祖先时同一上盖。空子树视为常数。两种假设都在给定 $C$ 后使用。资料在每个节点内部仅作为一个整体出现。

写 $\mathcal P_j$ 为至多读 $j$ 个节点的下集上的函数的闭线性和，$P_j$ 为正交投影，$P_0$ 只读公共资料，$P_j=1$ 于 $j\ge n$。给定 $F\in L^2(\pi)$，记
$$
       \mathcal J_\pi(F)=\sum_{j=0}^{n-1}\|(1-P_j)F\|^2,\qquad
             D_v F= F-\mathbb E[F\mid C,X_{T\setminus T_v}] .
$$
则
$$
 \boxed{\qquad
        \mathcal J_\pi(F)\le e^{2\rho H}\sum_{v\in T}\|D_vF\|^2,\qquad
        \|(1-P_k)F\|^2\le \frac{\mathcal J_\pi(F)}{k+1}.
        \qquad}                                                       \tag{1}
$$
$0\le k\le n$。设 $G=P_k F$。有一份只使用上述下集的展开
$$
    G=\sum_{\ell=1}^{m}G_\ell,\qquad m\le(2n+2)^{k+1},\qquad
             \|G_\ell\|_2\le e^{C_1 k\rho}\|F\|_2 .                   \tag{2}
$$
若 $F$ 有界，另有
$$
 \boxed{\qquad
       \max_\ell\|G_\ell\|_\infty
          \le \|G\|_\infty
          \le (2n+2)^{k+1}\, 4^{k+1} k!\,
                           e^{C_2 (k+1)\rho H}\|F\|_\infty .
       \qquad}                                                       \tag{3}
$$
$C_1,C_2$ 为数值常数。近乘积在 (1) 只付**树高**，没有全树节点数乘 $\rho$ 的条件。相邻的父子资料不作密度比较。

## 二次误差按次数求和

先在有限表上证明 (1)。令根记录为 $s$，两子树为 $A,B$。固定 $s,C$ 后取两子树条件边际的独立积 $\lambda=\pi_A\otimes\pi_B$。在该纤维上，对 $j\ge1$ 可用次数 $j-1$ 的两树合计空间，即
$$
       \sum_{i+l\le j-1} \mathcal P_i(A)\otimes\mathcal P_l(B).
$$
这是因为只要读根就可任意依赖根值。反过来原下集也只能给出这些函数。对 $j=0$ 的代价直接为整棵树的方差。

在 $\lambda$ 上，记 $Q_i^A=P_i^A-P_{i-1}^A$，约定 $P_{-1}^A=0$，另一树同理。对 $j\ge1$ 的最佳逼近误差平方是 $i+l>j-1$ 上 $\|Q_i^A Q_l^B F\|^2$ 的和。故这部分距离平方对 $j$ 求和后正是
$$
       \sum_{i,l}(i+l)\|Q_i^A Q_l^B F\|^2
          =\int\mathcal J_{\pi_A}(F(\cdot,b))\,d\pi_B(b)
             +\int\mathcal J_{\pi_B}(F(a,\cdot))\,d\pi_A(a).         \tag{4}
$$
换到 $\lambda$ 上作逼近最多乘一次 $e^\rho$。右式在固定 $b$ 时把 $\pi_A$ 改为给定 $b$ 的真实条件律至多再付 $e^\rho$，因为每一项都是到同一线性空间的距离平方，$B$ 侧相同。随后对 $s,C$ 积分。因此
$$
 \mathcal J_\pi(F)
   \le\|D_{\rm root} F\|^2+
       e^{2\rho}\sum_{A,B}
        \mathbb E\big[\mathcal J_{\pi(\cdot\mid\text{该子树外})}
                         (F\text{ 在该子树的切片})\big] .            \tag{5}
$$
迭代时条件就是当前子树外全部资料。由 (5) 得 (1)，末式用距离的单调性。只在分隔完以后取两子树的乘积，且每进入下一层就恢复真实条件律。

一般记录可在纤维上直接作 (4)。具体选每节点的可数生成代数，有限个记录的有界柱简单函数在任一条件律下二次稠密。每一层所用的闭线性和可取可数个这样的函数的有理线性组合的闭包，复情形加虚部。纤维上的距离是可测的，可按可数顺序逐纤维选出逼近到给定精度的函数，参数依赖只读根、已给出的资料。将该选择截到前有限项而其余取零，按二次支配收敛得到原空间中的逼近。这也说明上述纤维里的距离确为原空间的相应距离。有限表的证明因而无需离散字母假设。

## 只切开选中的节点

为了避免逐层展开所有未读分枝，对下集 $S$ 定义概率核 $K_S$。保留 $x_S$，在剩下的每一棵最大子树 $T_v$ 上抽一份**整子树**记录，其律为给定 $v$ 的严格祖先后的边际。各子树在这一步独立。$K_\emptyset$ 取原律均值，$K_T$ 为恒等。每次均保留公共资料。由第二种分隔假设，以 $\pi_S$ 表真实边际，
$$
     e^{-2|S|\rho}\le
       \frac{d(\pi_S(dx_S)K_S(x_S,dx_{T\setminus S}))}{d\pi}
                  \le e^{2|S|\rho}.                                 \tag{6}
$$
确实从根开始，只在 $S$ 上将给定祖先与自身后的左右联合律换成相应独立积，每点至多付 $e^\rho$。所得律相对于原律的比值在 $e^{\pm|S|\rho}$ 内，边际亦然，恢复 $S$ 的原边际即得。未读子树内部不切开。即使记录连续，该论证只用正则条件核。逐次选取版本时祖先的边际相对于真实边际等价。

记 $\operatorname{tip}(S)$ 为 $S$ 的极大节点，满足它在 $S$ 中没有真后代。对 $G\in\mathcal P_k$ 有
$$
 \boxed{\qquad
     G=\sum_{\substack{S\text{ 下集}\\ |S|\le k}}
          \ \sum_{A\subset \operatorname{tip}(S)}
                    (-1)^{|A|}K_{S\setminus A}G .
       \qquad}                                                       \tag{7}
$$
若 $G$ 只依赖下集 $U$，$|U|\le k$，当 $S\not\subset U$ 时必有一枚极大节点在 $U$ 外。它和它的后代都不被 $G$ 读取，故含与不含该节点的两核在 $G$ 上相同。其它未读子树的核只依赖各自的祖先，这一点在有依赖的原律下必不可少。当 $S\subset U$，按 $V=S\setminus A$ 合并。可加回的 $A$ 是 $U\setminus V$ 极小节点的任意子集。故每一 $V\ne U$ 的系数和为零，留下 $K_U G=G$。由 (6) 和 Jensen 在二次闭包上传递。项数至多 $\sum_{j\le k}2^j\binom nj$，得 (2)。

## 高度

不妨设 $\|F\|_\infty\le1$。对 $0\le j\le k$ 定义
$$
        B_j=\max_{S\text{ 下集},\,|S|=j}
                         \operatorname*{ess\,sup}_{x_S}
                      \|G(x_S,\cdot)\|_{L^2(\pi(\cdot\mid x_S))}.
$$
逐纤维给定 $C$，$B_0\le1$。固定一份这样的 $S$，称剩余森林上读取 $k-j$ 个节点、与 $S$ 合起来为下集的函数之闭线性和为 $\mathcal L_S$。条件切片 $G(x_S,\cdot)$ 到 $\mathcal L_S$ 的投影等于 $F$ 的相应投影，故其范数至多一。确实可将任一上述读数乘任意有界 $S$ 函数再用正交性，通过可数稠密集得到几乎处处结论。

对 $i\in\operatorname{tip}(S)$，以 $R_i$ 表重新抽取 $T_i$ 的整份记录，使用仅给定严格祖先的真实边际，保留其它坐标。它们两两交换。若 $A\subset\operatorname{tip}(S)$，$R_A=\prod_{i\in A}R_i$。有
$$
    \left(\prod_{i\in\operatorname{tip}(S)}(1-R_i)\right)
                           G(x_S,\cdot)\in\mathcal L_S .             \tag{8}
$$
这里先对整份 $G$ 作用再固定 $x_S$。对只读 $U$ 的函数，若 $U$ 未含 $S$ 则乘积将它消去，若含 $S$，固定后至多读 $U\setminus S$ 中 $k-j$ 枚记录。重新抽取的子树不会引入其它枝上的新变量。$R_A$ 的有界性和切片闭包如下说明。

对非空 $A$ 令 $D_A=\bigcup_{i\in A}T_i$，只在这些 $i$ 的严格祖先处把两孩子改为条件独立，至多 $H|A|$ 次。所得律 $\widetilde\pi$ 与原律的相对密度在 $e^{\pm H|A|\rho}$ 内。在 $\widetilde\pi$ 下给定 $X_{S\setminus A}$，$D_A$ 的记录彼此按所列子树独立，且与其它剩余变量独立，条件分布恰用 $R_A$ 的各核。因此 $R_A$ 在 $\widetilde\pi$ 的二次空间为条件期望，回到 $\pi$ 仍有界。(8) 从线性和传到闭包时可先取二次收敛子列，再沿子列对几乎所有切片作二次极限。同一比较给
$$
 \begin{split}
  \|R_A G(x_S,\cdot)\|_{L^2(\pi(\cdot\mid x_S))}
     &\le e^{H|A|\rho}
          \|R_A G(x_S,\cdot)\|_{L^2(\widetilde\pi(\cdot\mid x_S))}\\
     &\le e^{H|A|\rho}
          \|G(x_{S\setminus A},\cdot)\|_
                {L^2(\widetilde\pi(\cdot\mid x_{S\setminus A}))}
      \le e^{2 H|A|\rho} B_{j-|A|}.
 \end{split}                                                        \tag{9}
$$
第二步用独立性及 Jensen。该步允许在一个子树内有父子之间的任意依赖。若只平均掉节点 $i$ 而保留它的后代，(9) 便可能失效。

取 (8) 在 $\mathcal L_S$ 的正交补上的投影，用 (9)，得
$$
       B_j\le 1+\sum_{a=1}^j\binom ja e^{2Ha\rho} B_{j-a}
            \le 4^{j+1} j!\, e^{2Hj\rho}.
$$
末式用 $\sum_{a\ge1}4^{-a}/a!<1/2$。在 (7) 中逐项按 (6) 及 $B_j$ 估计条件期望的模，给出 $\|G\|_\infty$ 的 (3)。每项本身又是 $G$ 的核平均，故上确界也各自不超过 $\|G\|_\infty$。证毕。

本页推导只涉条件律和投影。两种密度上盖都必须对精确记录成立。最大相关的小量不足以代替它们。没有要求原格点态具有有限字母的统一下界。

[sparse]: ../20261211-ising-c4-08-even-spectrum/screen/sparse.md
