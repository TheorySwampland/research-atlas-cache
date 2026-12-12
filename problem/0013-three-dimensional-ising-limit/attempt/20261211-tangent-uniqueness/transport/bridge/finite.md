# 有限重标度时间的整条同翻费用曲线

沿用[费率 (1)](rate.md)的候选输入和 $m\ge2$ 的首差假设。仍固定 $k\ge2$ 的共同聚点列，$b_{kR}/b_R\to\lambda>0$，$\rho$ 是低阶磁荷配准比例。这里改用**一对**真站作种子。令 $E$ 为先用强度比 $\delta$ 一次、再用 $1+\delta$ 共 $j$ 次所得的规则表。每个终深重选实际半径。记 $\mathfrak J_E(a,b)$ 为[一次复制 (1)](../skeleton/decision.md)的双权远端费用。

若 $\delta\downarrow0$，
$$
        j\delta^2\to\infty,\qquad
          j\delta^{m+1}\to t,\qquad 0\le t<\infty ,
$$
则可同时选表使
$$
 \boxed{\qquad
      \mathfrak J_E(a,b)
           \ \longrightarrow\
              \frac{\min(\lambda a,\rho b)}{\max(\lambda,\rho)}
                                e^{-\Lambda_* t}.
 \qquad}                                                            \tag{1}
$$
收敛在 $a,b\ge0$ 的任一有界集上一致。$\Lambda_*$ 如[系数稿 (1)](coefficient.md)。特别 $\lambda=\rho$ 时 $\mathcal J_*(E)\to e^{-\Lambda_*t}$。若 $\lambda\ne\rho$，即使 $t=0$，也应保留 $\min(\lambda,\rho)/\max(\lambda,\rho)$。这里 $t=0$ 仍要求 $j\delta^2\to\infty$，不是没有任何复制的初值。

## 一标种子的下盖

首个报告输入矩阵为
$$
         H_1=\tfrac\delta2(1,\lambda)^{\mathsf T}(1,\lambda).
$$
若 $\lambda\ne\rho$，$X$ 和 $\lambda Y$ 的三次磁荷已不同，因为三次张量非零。若 $\lambda=\rho$，按[首差 (1)](escape.md)，$2m+1$ 阶不同。于是[乘积稿末节](../skeleton/product.md#固定失配时两个修正项的大小)给 $H_2\succeq c\delta^p I$，$p$ 为某个固定奇数。经过 $l_0=O(\delta^{-1}\log(1/\delta))$ 步，后续一直有
$$
       H_i/\delta=\operatorname{diag}(1/d_X,1/d_Y)+o(1).
$$
这是[主值稿 (4)](../skeleton/principal.md)的结论。前段中 $\|H_i\|\le C\delta$，用[乘积稿 (4)–(6)](../skeleton/product.md)的未投影标记下盖，起始的 $\mathfrak J(1,1)$ 为一，因 $l_0\delta^2=o(1)$，在第 $l_0$ 步有 $\mathfrak J(a,b)\ge(1-o(1))\min(a,b)$ 对所有权成立。实际表可按充分小误差达到上述比较。前段不在秩一的输入上使用法向投影。

令 $u=\lambda a$，$v=\rho b$。用[系数稿](coefficient.md)的正齐次函数 $V=(u+v)F_\eta((u-v)/(u+v))$，$\eta=\delta^{m-1}$，有
$$
    (1-\sqrt\eta)\,2\min(u,v)\le V\le2\min(u,v)
                              \le2\max(\lambda,\rho)\min(a,b).
$$
因此可以从 $l_0$ 处用系数 $(1-o(1))/(2\max(\lambda,\rho))$ 乘 $V$ 开始。后段按[系数稿 (4)](coefficient.md)每步保留 $1-(\Lambda_*+o(1))\delta^{m+1}$，裁负及实际表误差在固定 $t$ 内总计 $o(1)(a+b)$。这给出 (1) 的下盖。

## 上盖最后还要处理偏离根比值的质量

采用[费率稿](rate.md)的质量和比值。对任一叶读数 $V_l$，写
$$
       \alpha_l=\ell_X(V_l),\quad\beta_l=\ell_Y(V_l),\qquad
       M_l=\rho\alpha_l+\lambda\beta_l,\qquad
       x_l=(\lambda\beta_l-\rho\alpha_l)/M_l .
$$
两种原磁荷的总和各为一。取各叶的子集求和作为费用的候选读数，立即有
$$
      \mathfrak J_E(a,b)\le\sum_l\min(a\alpha_l,b\beta_l).
$$
只需把 $a\alpha_l\le b\beta_l$ 的叶送入第一项。任一 $x\in[-1,1]$ 满足
$$
 \begin{aligned}
   \min\left(\frac a\rho(1-x),\frac b\lambda(1+x)\right)
     \le{}& \min(a/\rho,b/\lambda)(1-|x|)\\
          &+ C_{\lambda,\rho}(a+b)|x|(1-|x|).
 \end{aligned}                                                       \tag{2}
$$
在 $|x|\le1/2$ 用 Lipschitz 及 $x=0$ 的等式，另半区直接用较小的 $1\pm x$。仅用 $\min(a/\rho,b/\lambda)$ 而忽略第二项，对一般 $x$ 并不成立。

预留 $n_\delta$ 个粗分裂段，选择
$$
       n_\delta\to\infty,\qquad n_\delta=o(j\delta^2),
               \qquad n_\delta\,\eta\to0.
$$
例如取 $\lfloor\sqrt{j\delta^2}\rfloor$。每段长度 $N^2$，$N=\lceil\delta^{-1}\rceil$。用其余步骤做[费率稿 (2)–(4)](rate.md)的分裂，到达共同深度时得到
$$
   \sum_l M_l (1-|x_l|)\le
             [2\min(\rho,\lambda)+o(1)]
                            \exp[-(\Lambda_*-\varepsilon)t+o(1)] . \tag{3}
$$
这里取任一固定小 $\varepsilon$ 后再减小 $\delta$。具体地，根读数是原站和，故 $M_0=\rho+\lambda$，$x_0=(\lambda-\rho)/(\lambda+\rho)$，补偿势 $P(|x_0|)\to1-|x_0|$。每个未完成的段至多少算 $(T+2)\delta^{-2}$ 次，$T$ 固定。首步 $q=\delta$ 的常权复制满足同一投影预算，证明只用了固定起始表的两种正磁荷和二阶矩。所有物理步骤均用同一组中心。

接下来用预留的各段作[粗分裂 (6)](escape.md)，每一分支都使用该规则，包括根比值附近的分支。按质量归一抽取一条随机路径，记当前比值 $x$、下一比值 $x'$。沿路 $x$ 为鞅，故 (3) 的左端不增。同时
$$
        E[(x'-x)^2\mid\text{当前}]
                 \ge c\,x^2(1-x^2)^2 .
$$
由 $E x^2\le1$，在 $n_\delta$ 个预留段的某个段首，所有当前节点有
$$
         \sum_l M_l x_l^2(1-x_l^2)^2\le C/n_\delta .
$$
在这个共同深度停下，余下层只作常权平均。按 Cauchy，(2) 中第二项乘 $M_l/2$ 求和仅有 $O((a+b)n_\delta^{-1/2})$。第一项乘 $M_l/2$ 求和由 (3) 上盖。于是
$$
       \limsup\mathfrak J_E(a,b)\le
                 \min(a/\rho,b/\lambda)\min(\rho,\lambda)
                                  e^{-(\Lambda_*-\varepsilon)t}.
$$
乘数恰为 (1) 中的乘数。对 $\varepsilon\downarrow0$ 作对角选择。各步只需有限个理想读数同时实现，预留段的停止层也按理想量事先确定。故可同时实现下盖。两端的权域误差均按 $a+b$ 计，另可由[一次复制稿](../skeleton/decision.md)的费用 Lipschitz 性在稠密权上对角化。得到 (1)。

[末次真实倾斜](terminal.md)给出再复制一次以后的非微分费用，包括先验两层响应大小不同的情形。这里的结果不要求两角匹配 $\lambda=\rho$，也没有证明任何首差能在实际格距对上发生。
