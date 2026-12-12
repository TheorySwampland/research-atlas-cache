# 临界数字表上最佳磁预测的精确首项

取主稿的三维最近邻临界零场无限自由态。以下是基于[原格输入](../../REFERENCE.md)的候选证明，未独立核完上游。只用[数字表 (1)–(3)](../bridge/digit.md)的几何和二点估计、[有号首项 (1)–(2)](../../higher/signed.md)、[定倍分离的密度双向上界](../../box/posterior.md)和该稿所引实背景比较。不用同翻下盖、后验行和或尺度律。

## 结论

用 $r_n=B^n$，$U_n=E_n$，$M_n=|U_n|$，$b_n=g_{r_n}$。每级的数字集合均可变，统一有 $M_n b_n^2\asymp1$。允许把整列乘同一个固定格倍率，此时 $r_n$ 同乘该数。记
$$
 c_n=\frac1{M_n}\sum_{i,j\in U_n}G(i-j),\qquad
                        c_n-c_{n-1}\asymp1.
$$
每站读取 $Y_i=\pm1$，给定全格后独立，条件均值为 $\theta\sigma_i$，$0<\theta\le1$ 为任意固定数。$\theta=1$ 就是真自旋。$\mu_n$ 是表 $Y_{U_n}$ 的律。以 $\ell$ 为原格远端磁系数，先对私有噪声取平均再作用。用唯一的 $f_n$ 表示
$$
 E[f_n(Y)F(Y)]=\ell(F)
    =\lim_{|z|\to\infty}\frac{E[\sigma_z F(Y)]}{G(z)}
                   \qquad(F\text{ 只读本表}).
$$
于是 $E f_n=0$，$f_n$ 翻号奇，$\|b_n f_n\|_\infty\le C$。令
$$
 \alpha_n=\frac{E f_n^2}{M_n}
     =\frac1{M_n}\sup_{\operatorname{Var}F>0}
                    \frac{\ell(F)^2}{\operatorname{Var}F}.
$$
则当 $n\to\infty$，
$$
 \boxed{\qquad
   \alpha_n^{-1}=c_n+O_\theta(\log(n+2)),\qquad
   \left\|b_n\left(f_n-\frac1{\theta c_n}
                   \sum_{i\in U_n}Y_i\right)\right\|_2
             \le C_\theta\frac{\sqrt{\log(n+2)}}{n+1}.
 \qquad}                                                       \tag{1}
$$
常数还可依赖数字表的基数及统一原格估计。特别地，换成有号权，乃至任意非线性函数，都不能把单位磁荷的方差压到 $o(n/M_n)$。均匀平均 $\sum_iY_i/(\theta M_n)$ 的方差是 $(c_n+\theta^{-2}-1)/M_n$，首项最优。

另令 $S_n=\partial Q_{6r_n}(o_n)$，中心 $o_n$ 取构造格块的左下角，故 $U_n\subset Q_{r_n}(o_n)$。对任意壳图样 $\xi$，
$$
 p_n^\xi(y)=\frac{\Pr(Y_{U_n}=y\mid\sigma_{S_n}=\xi)}{\mu_n(y)}-1,
 \qquad h_n=\sup_\xi\|p_n^\xi\|_{2,\mu_n}.
$$
有
$$
 h_n\le C_\theta(n+1)^{-1/2},\qquad
 \sup_\xi\left\|\tfrac12(p_n^\xi(y)+p_n^\xi(-y))\right\|_{2,\mu_n}
                  \le C_\theta(n+1)^{-1}.                         \tag{2}
$$
第一式也上盖表和壳外全部自旋间的最大相关，互信息至多 $C_\theta/(n+1)$。第二式对翻号偶读数更强。$p_n^\xi$ 及 $\log(1+p_n^\xi)$ 均有与 $n,\theta$ 无关的一致上确界范数，由定倍分离的双向密度比较及加独立叶得到。

## 小信息区的迭代

先在假设 $h_n\le\epsilon$ 对所有 $n\ge n_0$ 成立时证明 (1)–(2)。这里 $\epsilon$ 是稍后一次选定的统一小常数。最后两步将给出先弱读、再真读的证明，解除这一假设。

记 $m=n-k$，其中 $k\ge1$ 固定。在 $U_n$ 内有 $N=M_n/M_m$ 个完整的平移子块 $U^{(j)}$，每个都全等于 $U_m$。它们各自的 $S_m^{(j)}$ 两两分离且落在 $S_n$ 内。记 $d=b_n/b_m$，有 $Nd^2\asymp1$，比较常数与 $k$ 无关。用 $\pi=\mu_m^{\otimes N}$，$D=d\mu_n/d\pi$。$\|\log D\|_\infty\le C_k$，下文 $O_k$ 一律允许依赖固定的 $k$。给出这些子壳全部真图样后各内区条件独立。给每个点表 $y_j$ 写
$$
 P_j=p_m^{\sigma_{S_m^{(j)}}}(y_j).
$$
给定 $y$ 后各 $P_j$ 是子壳函数，均值零。给定子壳后则是各自表上的中心化函数，二范数至多 $h_m$。故
$$
 \begin{aligned}
 D(y)&=E\prod_j(1+P_j),\\
 D(y)p_n^\xi(y)&=(E_\xi-E)\prod_j(1+P_j),\\
 D(y)f_n(y)&=\ell\left(\prod_j(1+P_j)\right).
 \end{aligned}                                                     \tag{3}
$$
$E_\xi$ 表给定大壳，最后一行由先给全部子壳后再读无穷远端得到。按 $\pi$ 取范数时，上述三式展开后任何含 $l$ 个不同 $P_j$ 的项，其二范数分别至多 $h_m^l,\,2h_m^l,\, C h_m^l/b_n$，用独立坐标和有号首项的一次范数上界即可。第一行没有单项，故 $\|D-1\|_{2,\pi}\le C_k h_m^2$。

第二行的单项是 $E_\xi P_j$。在子壳到大壳间应用有号首项，得
$$
 E_\xi P_j=f_m(y_j)E_\xi\sigma_{o_j}
                +\text{余项},\qquad
 \|\text{余项}\|_{2,\mu_m}\le C d B^{-k\eta} h_m .                \tag{4}
$$
这里 $o_j$ 为子壳中心，$|E_\xi\sigma_{o_j}|\le C b_n$，$\ell(P_j)=f_m(y_j)$。余项先逐个 $y_j$ 用 $C d B^{-k\eta} E|P_j|$，再用 Minkowski。常数与充分大的 $k$ 无关。单项之间在 $\pi$ 下正交，且由 (3) 第三行，$F=\sum_j f_m(y_j)$ 恰是其全部单项之和。去掉左边密度 $D$ 的代价在第二、三行分别至多 $C_k h_m^2$ 和 $C_k h_m^2/b_n$，只需用 $p_n^\xi$ 和 $b_n f_n$ 的一致上盖。将 $p_n^\xi$ 从 $\pi$ 换回 $\mu_n$ 时，也可直接写
$$
 \big|\|p_n^\xi\|_{2,\mu_n}-\|p_n^\xi\|_{2,\pi}\big|
       \le \|(\sqrt D-1)p_n^\xi\|_{2,\pi}\le C_k h_m^2 .
$$
故有
$$
 \begin{aligned}
 h_n&\le C\sqrt{\alpha_m}+ C B^{-k\eta} h_m+C_k h_m^2,\\
 e_n&\le C B^{-k\eta} e_m+C_k h_m^2,\\
 \|b_n(f_n-F)\|_{2,\mu_n}&\le C_k h_m^2 ,
 \end{aligned}                                                     \tag{5}
$$
其中 $e_n$ 是 (2) 中偶部的上确界。偶部的界用 (4) 于 $P_j$ 的偶部，其磁荷为零。第三行允许 $k=1$，不需远近投影。

每个 $f_m(y_j)$ 都是 $f_n$ 在第 $j$ 张表上的条件期望，故有精确恒等式
$$
 \alpha_n=\alpha_m-\frac1{M_n}
    \sum_{i\ne j}E_{\mu_n}[f_m(y_i)f_m(y_j)]
                    +\frac1{M_n}\|f_n-F\|_{2,\mu_n}^2.              \tag{6}
$$
由 $\alpha_m\le C h_m^2$，任一 $f_m$ 条件于自身子壳后有一致上盖 $C h_m^2/b_m$。前一个不等式由 $f_m=\ell(p_m^{\sigma_{S_m}}(y))$ 及 Minkowski 得到，后一个用 $E f_m=0$ 和 Cauchy。故在 (6) 中先给两块各自的子壳，再用 (5)，得到
$$
                     |\alpha_n-\alpha_{n-k}|\le C_k h_{n-k}^4.    \tag{7}
$$

## 各量按自己的大小收费

取 $k$ 充分大使 (5) 前两行的 $C B^{-k\eta}$ 足够小。由 (7)，再要求 $\epsilon$ 足够小，则
$$
                 h_n^2\le C_k \alpha_n+\tfrac18 h_{n-k}^2.
$$
固定 $0<\lambda<1$ 使 $\lambda^k>1/2$。令
$$
 L_n=\max\left\{\epsilon^2\lambda^{n-n_0},
                 \max_{n_0\le j\le n}\lambda^{n-j}\alpha_j\right\}.
$$
直接归纳有 $h_n^2\le C_k L_n$，初始前 $k$ 项用 $\epsilon^2$。由 (7) 取步长一，$|\alpha_n-\alpha_{n-1}|\le C_k L_{n-1}^2$。当 $L_{n-1}=\alpha_{n-1}$ 时，$\alpha_n\ge\lambda L_{n-1}$，因为 $L_{n-1}\le C\epsilon^2$ 且 $\epsilon$ 可再缩小。于是 $L_n=\alpha_n$。这一情况迟早发生，因为用线性平均有 $\alpha_n\ge(c_n+\theta^{-2}-1)^{-1}$，而若从不发生，$L_n$ 将指数衰减。故充分晚时
$$
 h_n^2\le C\alpha_n,\qquad
 |\alpha_n-\alpha_{n-1}|\le C\alpha_{n-1}^2,\qquad
                         e_n\le C\alpha_n.                          \tag{8}
$$
第三式用 (5) 的第二行迭代。确实，前两式使任何固定步长 $k$ 的 $\alpha_{n-k}/\alpha_n$ 都可通过选择 $\epsilon$ 而最终压到 $1+\delta$ 以下，$\delta>0$ 任意预给。初始项的指数尾可由线性下盖吸收。所有选取的步长和 $\epsilon$ 一次固定，与 $n_0$ 及 $\theta$ 无关。

为改进 (5) 的第三行，还需
$$
                        \|b_n f_n\|_{4,\mu_n}\le C\sqrt{\alpha_n}.  \tag{9}
$$
写 $w_n=\|b_n f_n\|_{4,\mu_n}$。$b_n(f_n-F)$ 有 $C_k$ 的绝对上盖及 $O_k(h_m^2)$ 的二范数，两者插值得四范数至多 $C_k h_m$。将 $b_n F$ 在 $\mu_n$ 下的四次矩换为在 $\pi$ 下计算，误差至多
$$
 \|D-1\|_{2,\pi}\|b_n F\|_\infty^2\|b_n F\|_{4,\pi}^2
           \le C_k h_m^2\|b_n F\|_{4,\pi}^2 .
$$
开四次根并用算术几何平均，以 $2\|b_n F\|_{4,\pi}+C_k h_m$ 上盖真四范数。独立中心化相加给
$$
 \|b_n F\|_{4,\pi}^4\le N d^4 w_m^4+C\alpha_m^2 .
$$
因此 $w_n\le C d^{1/2}w_m+C_k\sqrt{\alpha_m}$。取充分大的固定步长 $k$，如 (8) 的末式得到 (9)。

由 (3) 第三行，两个不同 $P_j$ 的乘积在取磁荷时必须一奇一偶。更具体地，关于 $y_j$ 的偶部在整体壳翻号时也是偶，奇部是奇，$\ell$ 消去偶函数。因而
$$
             \|b_n(D f_n-F)\|_{2,\pi}
                     \le C_k(h_m e_m+h_m^3)\le C_k\alpha_m^{3/2}.
$$
把 $D f_n$ 换成 $f_n$ 时用 $D(f_n-F)=(D f_n-F)-(D-1)F$。将 $(D-1)F$ 按 (3) 展开，每项至少有两枚不同的 $P_j$，以及一枚 $f_m(y_i)$。若 $i$ 也在这组下标中，所需的界为
$$
            \|P_i b_m f_m(y_i)\|_{2,\mu_m}
                \le \|P_i\|_{4,\mu_m} w_m .
$$
这里要求 $\|P_i\|_{4,\mu_m}\le C\sqrt{\alpha_m}$。下面单列证明以避免对二范数作错误的幂次插值。

记 $v_n=\sup_\xi\|p_n^\xi\|_{4,\mu_n}$。在 (3) 第二行的单项中，(4) 的余项有四范数至多 $C d B^{-k\eta} v_m$，仍是先逐图样用有号首项再取 Minkowski。和的四范数由独立中心化相加得至多 $C B^{-k\eta} v_m$。主项的四范数由 (9) 上盖为 $C\sqrt{\alpha_m}$。余项以外所有多项及去掉 $D$ 的修正有一致绝对上盖 $C_k$ 和二范数 $O_k(h_m^2)$，故四范数至多 $C_k h_m$。从 $\pi$ 到 $\mu_n$ 的四范数转换与 (9) 相同。于是
$$
                v_n\le C B^{-k\eta} v_m+C_k\sqrt{\alpha_m}.
$$
取充分大的固定步长得所需的 $v_m$ 上盖。回到 $(D-1)F$，即使有重复下标，$b_n$ 单位下每项的二范数仍至多 $C_k\alpha_m^{3/2}$。由 $D$ 的一致正下界得
$$
                \|b_n(f_n-F)\|_{2,\mu_n}\le C_k\alpha_m^{3/2}.     \tag{10}
$$

## 远壳投影的线性化

令
$$
 Z_n=\theta^{-1}\sum_{i\in U_n}Y_i,\qquad
 T_n=b_n(f_n-\alpha_n Z_n),\qquad
 a_n=\sup_\xi |E_\xi T_n|.
$$
由定义 $\ell(T_n)=0$。声称
$$
                              a_n\le C\alpha_n^2.                 \tag{11}
$$
将 $T_n$ 展开为 $b_n(f_n-F)$、$d\sum_j T_m(y_j)$ 和 $b_n(\alpha_m-\alpha_n)Z_n$。首项中心化，条件于大壳后的均值至多其二范数乘 $h_n$，由 (8)、(10) 得 $O_k(\alpha_n^2)$。第三项同阶，因为 $|E_\xi Z_n|\le C M_n b_n$，且有 (7)。对中间各项，先条件于子壳，所得壳函数中心化、上确界至多 $a_m$，且磁荷仍为零，因远站在子壳外。再用有号首项到大壳，其条件均值绝对值至多 $C d B^{-k\eta} a_m$。故
$$
                      a_n\le C B^{-k\eta}a_m+C_k\alpha_n^2,
$$
取充分大固定步长即得 (11)。

用 $k=1$ 回到 (6)。对 $i\ne j$，先给第 $i,j$ 两块各自的子壳，$b_m f_m(y_i)$ 的条件均值可换成 $b_m\alpha_m Z_m(y_i)$ 的条件均值，误差为 $O(\alpha_m^2)$，两者均为 $O(\alpha_m)$。因此
$$
 E_{\mu_n} f_m(y_i) f_m(y_j)
     =\alpha_m^2 \sum_{u\in U^{(i)},\,v\in U^{(j)}}G(u-v)
                 +O(\alpha_m^3/b_m^2).
$$
不同块的独立叶在均值上正好消去 $\theta^{-1}$。用 (10) 支付 (6) 末项得
$$
 \boxed{\quad
 \alpha_n=\alpha_{n-1}-(c_n-c_{n-1})\alpha_{n-1}^2
                                  +O(\alpha_{n-1}^3).
 \quad}                                                          \tag{12}
$$
因 $c_n-c_{n-1}$ 有统一正下界，所有常数按前述次序一次选定，最后让 $\epsilon$ 足够小，得到 $\alpha_n\lesssim_\theta(n+1)^{-1}$。这里若小信息假设从 $n_0$ 才开始，常数也可依赖起始有限段。对 (12) 取倒数相减再求和，得到 (1) 第一式。由
$$
 E(f_n-Z_n/c_n)^2/M_n=\alpha_n-c_n^{-1}
                               +(\theta^{-2}-1)c_n^{-2}
$$
得到第二式。(8) 给出 (2)。所有递推只用了有限个预定步长，(8) 的最终比较常数可先按这些步长固定，(9)–(12) 的指数衰减初始项因线性下盖最终可略。因而 (12) 的余项常数与最后选取的 $\epsilon$ 无关。

## 外壳只需测一枚符号

将 $S_n$ 的自旋收为同一枚自由站 $W$，内区保留原键。写 $\nu^\xi$ 为给定任意壳图样时的表律，$\nu^\pm$ 为全正负，$\bar\nu=(\nu^++\nu^-)/2$ 为接线图的表律。定倍分离使所有这些律和 $\mu_n$ 有共同双向密度界。令
$$
                           V_n(\theta)=E_{\rm wire} E[W\mid Y]^2.
$$
则
$$
                          h_n^2\asymp V_n(\theta).                 \tag{13}
$$
事实上 $E[W\mid Y]=(\nu^+-\nu^-)/(\nu^++\nu^-)$，故 $V_n$ 与 $\|d\nu^+/d\nu^- -1\|_{2,\nu^-}^2$ 一致可比。$R_\xi=d\nu^\xi/d\nu^-$ 递增，由铁磁性给出任意内外二元坐标在固定其余已读坐标后的条件正关联，故边际表对数超模。尤其
$$
 \|R_\xi\|_{2,\nu^-}^2=E_{\nu^\xi}R_\xi
       \le E_{\nu^+}R_\xi\le\|R_+\|_{2,\nu^-}\|R_\xi\|_{2,\nu^-}.
$$
得 $\|R_\xi-1\|_{2,\nu^-}\le\|R_+-1\|_{2,\nu^-}$。$\mu_n$ 是 $\nu^\xi$ 的混合，故 (13) 成立。这里不需要把任一中间图样本身看成两极图样的混合。

## 先弱读再真读

在接线图中，按任意次序逐个揭示 $Y_i$。令 $u_i=\operatorname{Cov}(W,\sigma_i\mid\text{当前记录})$，信息增加前不含待测 $Y_i$。每个 $u_i$ 非负，随着揭示为上鞅，因为全协方差公式的扣项是两个递增条件均值的协方差。$W$ 的预测平方在揭示这一站叶时的平均增量为
$$
                      E\frac{\theta^2 u_i^2}
                         {1-\theta^2 E[\sigma_i\mid\text{当前记录}]^2}.
$$
任意记录只增加共同实场或固定站。按实背景比较，
$$
  0\le u_i\le C b_n,\qquad
 \frac{u_i}{\operatorname{Var}(\sigma_i\mid\text{当前记录})}
                \le C b_n                                         \tag{14}
$$
于未固定的 $i$。后式为钉住 $\sigma_i$ 两种值时 $W$ 的均值半差，其零场上界是接线臂。于是对 $\theta\le1/2$，
$$
                        V_n(\theta)\le C\theta^2 M_n b_n^2
                                      \le C'\theta^2 .
$$
取一个足够小的固定 $\theta_0>0$，(13) 使全部 $h_n$ 满足小信息前提，故 $V_n(\theta_0)=O((n+1)^{-1})$。

给出全部弱叶后，写 $u_i^*$ 为此时的条件协方差。由揭示时的下盖、上鞅性和 Jensen，
$$
                  \theta_0^2\sum_i(E u_i^*)^2
                        \le V_n(\theta_0).
$$
随后再逐一给出所有真实自旋。由 (14)，每步增加的预测平方至多 $C b_n E u_i^*$，因为此时信息公式的分母正是条件方差。给定全部真自旋后弱叶不再提供外壳信息。于是
$$
 V_n(1)\le V_n(\theta_0)+C b_n\sqrt{M_n V_n(\theta_0)}/\theta_0
                                          =O((n+1)^{-1/2}).
$$
任意 $0<\theta\le1$ 的表都能从真自旋加独立噪声得到，故 $V_n(\theta)\le V_n(1)$。再用 (13)，所有固定 $\theta$ 从足够晚的 $n_0$ 起满足小信息前提。至此 (1)–(2) 的证明完成。

## 接口与限制

当 $E_n$ 的形状在两层中相同，仅按固定倍率放大时，两侧分别有 (1)–(2)，各自的 $c_n$ 仍是本层的二点和。对任一层，哪怕允许任意平方可积的有号非线性读数，也不可能同时做到系数为一且均方根为 $O(g_{r_n})$。这直接排除[分支相对上界 (5)](../tree.md)在整张临界表上以统一常数闭合的做法。两层独立时将另一层平均掉即可作同样判断，方差不会上升。

$h_n$ 只比较外壳与内表的实际先验记录。不能从 $h_n\to0$ 推出同翻率低，或在全记录的任意外场下也有同阶上界。亦未在两个格距之间比较差值 $c_n(X)-c_n(Y)$。
