# 只读最大非平凡特征值的微扰

采用[后验算子微分](jet.md)、[零精度各图的强传递](detect.md)、[算子范数极限](limit.md)及其中的候选输入。固定同一张有界开方片 $D$。任一实际切线以 $K(1)=1$ 计，$\xi$ 是其磁迹。读一个实数
$$
 \rho_X(b)=\sup_{EF=0,\,E F^2=1}
          E\big|E[F\mid\sqrt b\,\xi+W]\big|^2
        =\|\mathscr P_b|_{\mathbf1^\perp}\| ,
$$
$W$ 独立标准白噪声。也就是磁场与报告之间的最大相关系数的平方。对任意非零 $0\le b\in L^\infty(D)$，有 $0<\rho_X(b)<1$，取到上确界，且 $t\downarrow0$ 有任意固定阶的右 Taylor 展开。确实下界可用线性预测，取到由紧性，上界由[超收缩 (1)](compact.md)用于 $1+\epsilon F$ 在二阶给出 $\rho_X(b)\le q-1$，先对有界的中心化 $F$ 再用稠密性。

## 领先项决定面二点

令 $C_j:F\mapsto\kappa(F;\xi^{\otimes j})$ 表 $L^2(D^j)$ 值附根核，$K=C_1 C_1^*$。以下乘法记号也可表相应的乘法算子。由[首项 (1)](detect.md)，
$$
     \rho_X(tb)=t\lambda(b)+O_b(t^2),\qquad
       \lambda(b)=\|\sqrt b K\sqrt b\| .                             \tag{1}
$$
算子紧，核在 $b>0$ 的支撑平方上几乎处处严格正。故最大特征值单，归一特征向量可取严格正。具体可将实极值向量取绝对值，若有正负两部分则二次型严格增加，而非负本征向量由核严格正，两个正交的极值向量不可能同时满足此性质。$\mathscr P_{tb}/t$ 下文都限于中心化空间。其零点极限 $C_1^* b C_1$ 也有单最大特征值，故[范数微分](jet.md)给 $\rho_X(tb)/t$ 的任意阶右微分，可直接在隔离圆上展开预解式。没有使用 Taylor 级数本身收敛。

若知道所有接近一的 $b$ 的领先项，即知道 $K$。在 $b=1$ 记单位正本征向量为 $v$，$\lambda=\lambda(1)$。右本征方程可改用 $Kb$，该算子与 $\sqrt b K\sqrt b$ 相似。按 $\langle v,v_b\rangle=1$ 归一，求两次导数得
$$
 \begin{aligned}
       \partial_h\lambda&=\lambda\int_D h v^2,\\
       \partial_l\partial_h\lambda
          &=2\lambda\langle lv,\,
                 (\lambda-K)^{-1}_{v^\perp}\,K\, hv\rangle .
 \end{aligned}                                                       \tag{2}
$$
逆在 $v$ 上取零。第一式确定 $v$。第二式的两端 $lv,hv$ 各自稠密，故确定 $v^\perp$ 上的 $J=K/(\lambda-K)$，从而确定 $K=\lambda J/(1+J)$ 在此空间的限制，连同 $v$ 上的值确定整个 $K$。

## 首次不同的高阶量

用 $U_l^X$ 表 $l$ 点有号磁累积量核。取两条实际切线 $X,Y$，设偶数 $m\ge4$，二者在 $D$ 的 $m$ 阶以下累积量相同。取任意非负、非零、有界 $u$ 支在 $D$，令
$$
  b=\frac{u}{Ku},\quad V=\int_D u Ku,\quad
  U_{j+1}^{X,u}(\mathbf x)=\int_D u(y)U_{j+1}^X(y,\mathbf x)\,dy .
$$
$Ku$ 在 $D$ 上有正下界，故 $b$ 有界。此时 $\lambda(b)=1$，因为 $\sqrt b\,Ku$ 是严格正的本征向量，$\mathscr P_{tb}/t$ 在零处的首向量为 $e=\xi(u)/\sqrt V$。设 $\Delta$ 表 $X$ 的量减 $Y$ 的量。各阶 $t^l$、$l<m-1$ 的 $\rho$ 系数相同，而且
$$
 \boxed{\begin{aligned}
 V[t^{m-1}]\Delta\rho(tb)
   ={}&\frac1{(m-1)!}\int_{D^{m-1}}
            \Delta\!\left[(U_m^u)^2\right](\mathbf x)
                                    \prod_i b(x_i)\,d\mathbf x\\
     &+\sum_{\substack{j+k=m\\j,k\ge3\ \text{奇}}}\frac1{j!\,k!}
        \int_{D^m}\Delta U_m(\mathbf x)\,
               U_{j+1}^{u}(\mathbf x_{\le j})U_{k+1}^{u}(\mathbf x_{>j})
                                    \prod_i b(x_i)\,d\mathbf x .
 \end{aligned}}                                                     \tag{3}
$$
第二行的两枚低阶核为两律共有，求和按有序拆分。$m=4$ 时只有第一行。两行都绝对可积，亦允许把 $u,b$ 换成复有界函数作代数积分。确实 $U_m$ 在 $D^m$ 平方可积，由[共同碰撞 (5)](square.md#两份核的共同碰撞)或[实场树界 (1)](tree.md)逐直径求和。其余高阶核先积分独立一槽，仍平方可积，第二行两份低阶在不交变量上。

## 费用只够一对高阶槽

写
$$
        t^{-1}\mathscr P_{tb}=T_1+\sum_{j\ge2}t^{j-1}T_j ,
                 \qquad T_1=C_1^* b C_1 ,
$$
等式一律按有限 Taylor 系数读。由[有向图微分](jet.md#每项可以由输入往输出收缩)，每个 $T_j$ 为有限个 $C_a^* L C_d$ 之和，$1\le a,d\le j$，中间 $L$ 只用不超过 $j$ 阶的纯磁核和乘法。若 $a=j$ 或 $d=j$，全部 $j$ 条边都碰同一端，故不可能有中间点，只剩
$$
                       C_j^* b^{\otimes j} C_j/j! .                 \tag{4}
$$
系数来自逐步添平行边，每次只有一对端点可选。按[附根 Gram 式](tree.md#任意二次目标的附根核)，$C_a C_d^*$ 只用不超过 $a+d$ 阶的纯核，其最高项正好为 $U_{a+d}$、系数一。另一端点值 $C_a e$ 是 $U_{a+1}^u/\sqrt V$。

为核对从单个图到本征值的费用，置 $Q=I-|e\rangle\langle e|$，$\Lambda(t)=\rho_X(tb)/t$，$B(t)=t^{-1}\mathscr P_{tb}-T_1$。按 $e,Q$ 分块消元，得
$$
 \Lambda(t)=1+\langle e,B(t)e\rangle+
  \left\langle e,B(t)Q\big(\Lambda(t)-Q(T_1+B(t))Q\big)^{-1}_{Q}
                                  Q B(t)e\right\rangle .            \tag{5}
$$
逆在 $Q$ 空间计算。逐有限阶展开，出现由 $T_j$（$j\ge2$）组成的链，每次耗费 $j-1$ 次幂。插入的低阶标量 $\Lambda-1$ 也各耗费至少一幂。两端固定为 $e$，中间连接的零阶算子是 $(I-T_1)^{-1}_{e^\perp}$ 或其幂，在 $e$ 方向为零。每种均为 $I+C_1^* L_0 C_1$，$L_0$ 只依赖 $K,b$。例如对 $U=\sqrt b C_1$，把 $T_1=U^*U$ 的乘子 $f$ 写为 $1+z g(z)$，$g(0)=f'(0)$，$g(1)=-1$，再用 $U^*g(UU^*)U$ 即可。因有谱隙，乘子只需在实际谱上有界。

因此在总费用至多 $m-2$ 时，任何内部纯核只到 $m-1$ 阶。若要由某一端的 $C_a e$ 或 $C_a C_1^*$ 达到 $m$ 阶，必须有一枚 $T_{m-1}$ 用尽全部费用，链仅长一，得 (4) 的平方，正是 (3) 首行。若由一次连接达到 $m$ 阶，必须两枚 $T_j,T_k$ 恰好相邻、$j+k=m$，连接取 $I$，两端各出现 (4)。这耗尽了所有费用，故 (5) 在该处只取一次零阶逆，符号正，系数一。端点奇偶使 $j,k$ 同为奇数。取 $C_j C_k^*$ 的单块项即得 (3) 次行。同一计算按费用递增也说明，(5) 中所用的更低阶标量相同，不会带来额外差异。

[下一页](jump.md)用 (3) 的多参数边界值恢复 $U_m$，不用事先知道首向量本身。
