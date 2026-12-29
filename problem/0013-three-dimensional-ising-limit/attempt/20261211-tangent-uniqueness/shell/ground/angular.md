# 一个任意阶的角频率检验

使用[刚体推进 (1)–(4)](boost.md)、[全律选择 (1)](selection.md)、07 [水平解析 (2)–(3)](../../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)及其候选输入。仅在最后一节采用 10 [对角与一次变化 (1)–(2)](../../../20261211-ising-c4-10-replica-coupling/orbit/tangent.md)的附加假设。目标是[完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。以下为工作稿。

## 同一条切线的多项式

固定一枚实际切线。以原点和半径一为中心及长度单位。记 $v=v_1$，$\lambda=\lambda_1$，$A=D^*D$，$B=L_{1+|y|^2}$，$H=B-\lambda$。真面空间取复化，内积对第二槽线性。令
$$
    \omega=\partial_1+\mathrm i\partial_2,\qquad
    J_+=J_1+\mathrm iJ_2,\qquad
    p=|\mathbf P|,\qquad \partial_j=\mathrm i\mathbf P_j .
$$
$J_j$ 分别自伴，$\partial_j$ 分别反自伴。真面平移为 $\tau_x$。各 $n\ge1$ 的 $\omega^n v$ 非零，处于翻号奇、水平转动角频率绝对值 $n$ 的扇区，且属于 $B$ 的算子域。有
$$
 \boxed{\begin{aligned}
       H\omega^n v&=2n\omega^{n-1}J_+v ,\\
       h_n:=\frac{\langle\omega^n v,H\omega^n v\rangle}
                          {\|\omega^n v\|^2}
          &=2n^2\,\frac{\langle v,A p^{2n-2}v\rangle}
                            {\langle v,p^{2n} v\rangle} .
 \end{aligned}}                                                     \tag{1}
$$

说明域。水平解析给 $x\mapsto\tau_xv$ 在 $B$ 型域中实解析，故每一水平导数均在型域。由搬移二次权的公式及推进配对，在型域对偶中
$$
       H\tau_x v
          =2x\cdot\tau_x Jv+|x|^2\tau_x A v .
$$
先将测试槽取为 $B$ 型域向量的平移光滑紧支卷积。它们在型域稠密，因为平移在有界段上是型范数一致有界的强连续族。对上式在零处取 $(\partial_{x_1}+\mathrm i\partial_{x_2})^n$，$|x|^2$ 项没有贡献，得到第一行的弱式，右侧的 $n-1$ 阶微分先读到测试槽。也可以对 $L_{y_i}$ 直接在水平导数上做型配对。

下面补上强域。为避免对 $Jv$ 先验要求指数水平尾，先求水平导数的递推图估计。对任意 $u\in\operatorname{Dom}B$ 和充分小实 $t$，一轴上有
$$
         B(\tau_t u-u)/t=(\tau_t-1)Bu/t
                           +2\tau_t J_j u+t\tau_t A u.
$$
这里 $J_j$ 在共同图上的有界性由[二次位置图 (1)](../../harnack/rotation/radial.md)对 $\sqrt{1+|y|^2}D u$ 再乘 $y_j/\sqrt{1+|y|^2}$ 得出，按[推进 (2)](boost.md)的核证明识别。对 $u=v$，第一项强收敛；进而 $B\partial_jv$ 存在。一般地，令 $u_\nu=\partial^\nu v$ 为实多重导数。已有 $\le l$ 阶在算子域时，弱微分搬移关系给
$$
      B u_\nu=\lambda u_\nu+
         2\sum_i\nu_i J_i u_{\nu-e_i}
          -\sum_i\nu_i(\nu_i-1)A u_{\nu-2e_i}\qquad(|\nu|\le l)
$$
（系数零的项删去）。因为 $J_i\tau_x=\tau_x(J_i+x_i A)$，等式右边中各 $J_i u_{\nu-e_i}$ 的平移差商在型对偶弱收敛到二次向量 $J_i u_{\nu-e_i+e_j}-\delta_{ij} A u_{\nu-e_i}$。这一步只需平移在型域可微及 $J_i$ 从型域到其对偶有界。故上面差商公式在型对偶给 $B u_{\nu+e_j}$ 由二次向量表示，完成归纳。也由递推及 $J_i$ 的搬移关系得到 $J_i v$ 的任意阶水平弱导数是二次向量，由水平谱演算即有强导数。复方向的迹项为零，证 (1) 首行。

第二行用 07 水平乘子的平方分割等式，分别作用于 $\omega^n$ 的实虚乘子。先以半径 $R$ 的光滑截断乘该多项式，指数型上盖使 $R\to\infty$ 的梯度项和型值均通过。复多项式 $[\mathrm i(p_1+\mathrm i p_2)]^n$ 的梯度模平方为 $2n^2p^{2n-2}$。动量在零之外，因为真面平移混合而 $v$ 已中心化。转动及翻号性质由 $v$ 的对称性给出。

## 一阶与任意阶

假如有某个 $n\ge1$ 使 $\omega^n v$ 是 $B$ 的本征向量，那么
$$
                    J_i v=\frac{h_n}{2n}\partial_i v
                               \qquad (i=1,2).                      \tag{2}
$$
这是由 (1) 消去 $\omega^{n-1}$，再取实、虚部。消去时只需 $J_+ v$ 和 $\omega v$ 中心化，前者由推进保持真空。反过来有比例 $c$ 时对每个 $n$ 都有 $h_n=2nc$ 且 $\omega^n v$ 为相应本征向量。

所以仅需对**每条实际切线各有一个** $n$ 满足单频，无须预定或统一限制次数，也无须先指定谱值，就可用[比例稿 (1)](ratio.md)和[全律选择](selection.md)接回 C。一个充分条件是该角频率、翻号奇扇区中 $H$ 的谱底不小于 $h_n$。对该扇区作任意有界试探的变分上盖均可反测此条件。没有断言一般单频必是该扇区的最低频。

## 对角假设下的严格反测

再假设 10 [对角条件 (1)](../../../20261211-ising-c4-10-replica-coupling/orbit/tangent.md)。这里只需其中 $E(1,1,x)=0$ 对所有实 $x$，不需半径微分。由径向协变，$J_i v-\partial_i v$ 与全部 $\tau_xv$ 正交。故
$$
      h_n=2n,\qquad
      (B-\lambda-2n)\omega^n v
                   =2n\omega^{n-1}(J_+-\omega)v .                   \tag{3}
$$
确实第一式在 (1) 首行与 $\omega^n v$ 配对，按水平导数的闭包即可。因此若该切线在半径一不满足正确比例，则**每一**正整数角频率的翻号奇扇区在 $\lambda+2n$ 两边都有谱。准确地，$\omega^n v$ 本身的谱分布在两边都有严格正质量，这是平均值已确定且方差非零。反射给负角频率的同样结论。用[紧预解性](../../harnack/rotation/count.md)还可把两边的谱换成本征值。

若在每个半径都满足零阶对角条件，某条切线上有一个半径使比例不正确，则在该半径附近同样有严格反测，由 $J_i v_r-r\partial_i v_r$ 的固定测试配对的连续性。反之，每条切线在半径一只要有一个角频率的谱底达到 $\lambda+2n$，且有上述零阶条件，即可接回 C。未证谱底下盖，亦未证零阶条件。这里的频率是物理平面转动，不能把光向内部自旋上盖直接代入。
