# 粗格取样与平方根对数的壳增益

本端 Lacia，条件证明。用[粗格滤子与横移平均 (1)](mean.md)、[格质量递推 (4)–(9)](density.md)及其全部候选前提。固定实际切线的单位对数轨道窗，取所用上游适用的扇区，$x$ 为原点推进 Gaussian 测试的固定有限张成。先取同侧，另一侧反射，再合并。这里 $\alpha$ 可取 $(0,1/3)$ 中任一固定数。

## 结论

仍用[热宽壳的格均值 (1)](window.md#壳估计)记 $U(t)$，有
$$
  \boxed{\quad U(t)\le C_x\exp(-c_x\sqrt t),\qquad t\ge0 .\quad}      \tag{1}
$$
因而对任一固定横窗宽度 $I$、$A\ge2$，
$$
 \boxed{\quad
  \sup_{\substack{c\in\mathbb R,\ f\in C_c^\infty(c+I)\\
                                    \|f''\|_2\le1}}
       A^{5/6}\|\mathbf1_{\{A\le a\le2A\}}H_f x\|
               \le C_{x,I}\exp(-c_{x,I}\sqrt{\log A}) .
      \quad}                                                        \tag{2}
$$
(1)、(2) 均允许中心按标签作可测平移。对每条指定切线，内部位置谱几乎处处，标量概率 $\nu$ 满足
$$
 \boxed{\quad
   \liminf_{r\downarrow0}
       \frac{\log(\nu([y-r,y+r])/r)}{\sqrt{\log(1/r)}}>0
                   \qquad (\nu\text{ 几乎每个 }y).
        \quad}                                                      \tag{3}
$$
相应地，Lebesgue 几乎处处上极限严格负。指数常数只在固定测试上使用，转到共同谱后并不要求对所有谱点一致。

## 两个格宽

采用[格质量稿 (4)–(5)](density.md#热耗散)的 $m,q,W,X_s(\lambda),Y_s(\lambda)$ 及 $r=e^{-s}$、$A_y=rq$。取 $n\ge1$，固定 $b_0$ 足够大使 $b_0\min(\alpha,1-\alpha)>5$，只需
$$
                         |\log\lambda|\le b_0n .
$$
取 $B=50(b_0+1)$、$D=10$、$\epsilon=\alpha/2$，$C_0$ 取[粗格稿 (1)](mean.md#结论)给出的常数，允许增大使 $C_0>100B$。在
$$
       s\in\mathcal I=[t+C_0n,t+C_0n+L],\qquad
              h=e^{C_0n}r\le e^{-t}
$$
工作。$L\ge1$ 最后固定，不依赖 $n,t$。粗格 $I_j$、$F_j,p,Z_j,P_y$ 如该稿。定义
$$
    X_s^P(\lambda)=\mathbb E_x\int\omega(y-w)
                   \mathbf1_{\{m\le\lambda\}}W P_y^2\,dy .
$$
对任意 $0<\delta_0<1<M_0$，
$$
 \begin{split}
 X_s(\lambda)\le\;& C_{\delta_0,M_0} X_s^P(\lambda)
        +C\lambda^\alpha
              (\delta_0^\alpha+M_0^{\alpha-1}) U(t)
        +C_x e^{-C_0 n}.
 \end{split}                                                         \tag{4}
$$
在 $\delta_0\le Z_j\le M_0$ 上由 $p$ 的正下盖即得。若 $Z_j<\delta_0$，在粗格上积分 $W$ 至多为 $C H_{F_j}$ 加 $C b \exp(-c(h/r)^2)$，因为 $F_j$ 在该格及两侧至少 $h$ 的余量上为一。对后一个尾项求和时，不能逐格付同一个 $b$。具体地，把 $\Lambda$ 的取样点 $z$ 固定，余项只来自 $|y-z|\ge h$，将各格的积分并成一次积分后用 $\omega\le1$，总费用仍至多 $C b\exp(-c(h/r)^2)$。第一项则在每格不超过 $C\min(H_{F_j},\delta_0\lambda h)$，以粗格上的权加和后由 $F_{-\log h}(\delta_0\lambda;w)$ 的常数倍控制，因为 $F_j$ 只覆盖固定枚粗格。若 $Z_j>M_0$，由 $W\le Cm$，在 $m\le\lambda$ 时整格费用至多 $C\lambda h\le C M_0^{-1}\min(H_{F_j},M_0\lambda h)$。同样求和得 (4)。

## 极化时保留一枚滤子

按[格质量稿 (7)](density.md#随密度改变能量门槛)取 $B_y=A_y\chi(m/\lambda)$，$K=\sqrt{2a}$。记 $u_y=P_y B_y x$，$\kappa=(\lambda h^3)^{-1/2}$。在该稿 (7) 的交叉项外，粗格项直接用 Cauchy，得
$$
 \begin{aligned}
 r\Gamma(A_y,P_y^2 B_y)&\ge
      \mathbf1_{\{m\le\lambda\}}W P_y^2
       -C|q|\lambda^{-1/2}\sqrt W\mathbf1_{\{\lambda\le m\le2\lambda\}}
       -C\sqrt r\,\kappa |B_y|\sqrt W ,\\
 \|u\|_w^2 &\le r^2Y_s(\lambda),\\
 r\|K u\|_w^2+r\|K P_yu_y\|_w^2
      &\le C\big(X_s(2\lambda)+
                (\lambda^{-1}+r^3\kappa^2)Y_s(\lambda)+C_x r\big).
 \end{aligned}                                                       \tag{5}
$$
第一行与末行的新增项都用 $\Gamma(P_y,P_y)\le C\kappa^2$。在 $K^2$ 作用到 $x$ 的项仍以 $|B_y|\le C b$ 支付。这里 $r^3\kappa^2=e^{-3C_0n}/\lambda$，故热平均后新增的交叉误差至多
$C e^{-3C_0n/2}\lambda^\alpha U(t)$，由 $\overline Y(\lambda)\le C L^{-1}\lambda^{1+\alpha}U(t)$ 及 $X_s(2\lambda)\le C\lambda^\alpha U(t)$。在粗格项的 Cauchy 中用 $B_y$ 支于 $m\le2\lambda$。

取 $\varphi\in C_c^\infty((1/2,2))$ 组成两倍尺度的单位分割。对第一行实极化，主项为
$$
          r\Re\int\omega(y-w)
                     \langle K A_y x,K P_y^2B_y x\rangle\,dy .
$$
按 $S=2^j$ 分壳，单项可写成
$$
             r\Re\int\omega(y-w)
                     \langle P_y\varphi(K/S) K^2 A_y x,u_y\rangle\,dy .
                                                                    \tag{6}
$$
零谱项由 $K$ 消掉。原配对绝对可和，由型域和有限重叠可知。对 $|\log(Sr^{3/2})|\le Bn$ 用[粗格稿 (1)](mean.md#结论)，其乘子改成 $v^2\varphi(v)$。记 $V=\sqrt{U(t)}+e^{-10n}$、$T=S r^{3/2}\sqrt\lambda$。其第一槽在 $\|\cdot\|_w$ 中至多
$$
         C_x r^{-(1+3\alpha)/2} S^{1-\alpha}
                  \max(T^\epsilon,T^{-\epsilon}) V .                \tag{7}
$$
其余壳直接用[原始五分之六阶壳](shell.md)给 $A_y x$ 的 $C_x r^{-3/2} S^{-5/3}$ 上盖，$S<1$ 用 $C_x$。这与[格质量稿 (6)](density.md#随密度改变能量门槛)的外端处理一致。

固定 $R\ge2$，最终取 $L=R^2$。对 $T\le R$ 将 (7) 直接乘 $r\|u\|_w$，按几何级数求和，总费用至多
$$
                 C_x V R^{1-\alpha+\epsilon}
                         \lambda^{(\alpha-1)/2}\sqrt{Y_s(\lambda)}
                          + C_x(e^{-Bn/3}+r^2)\sqrt{Y_s(\lambda)} .
$$
其中外端余项在热平均后使用，具体由 $S<r^{-3/2}e^{-Bn}$ 的壳求和得 $C_x e^{-Bn/3}\sqrt{Y_s(\lambda)}$，另有 $S<1$ 的 $O_x(r^2\sqrt{Y_s(\lambda)})$。这两项在热平均后合并到 $C_x e^{-Bn/4}$。只要求 $\log R\le n$，于是上述外端都在 $T<R$。

对 $T>R$，在 (6) 第一槽的 $\varphi(K/S)$ 左侧插入 $\widetilde\varphi(K/S)$，其中 $\widetilde\varphi$ 为光滑紧支于正轴、在 $\operatorname{supp}\varphi$ 上为一。将它移过 $P_y$ 后，在第二槽可用 $C S^{-1}\|K u\|_w$。由[粗格稿 (7)](mean.md#从粗格条件回到壳前乘子)，移序余项费用至多
$$
    C_x r\frac{\kappa}{S} r^{-3/2}S^{1/3}
                        r\sqrt{Y_s(\lambda)}
        =C_x (r/h)^{3/2}\lambda^{-1/6}
                              T^{-2/3}\sqrt{Y_s(\lambda)} .
$$
这里对误差用未乘滤子的原始壳，求和后平均仍可忽略。对主项用 (7)，几何求和给
$$
       C_x V R^{-\alpha+\epsilon}
                             \lambda^{\alpha/2}\sqrt r\,\|K u\|_w .
$$
在 $S>r^{-3/2}e^{Bn}$ 的最外端可从原配对直接用未乘滤子的壳，上盖求和为 $C_x e^{-2Bn/3}\sqrt r\,\|K P_yu_y\|_w$。所有按 $S$ 的求和都在每个 $s$ 上先完成，$S$ 与热时间无需同步选格。

## 递推与回传

由 (5)、(6) 及[热耗散 (4)–(5)](density.md#热耗散)，取 $\mathcal I$ 的归一平均，$L=R^2$ 给出
$$
   \lambda^{-\alpha}\overline X^P(\lambda)
        \le C_x R^{-\alpha+\epsilon}U(t)+C_x e^{-4n}.                \tag{8}
$$
这里 $C_x$ 不随 $R$ 增长，只需 $\log R\le n$。例如低端主项用
$\sqrt{\overline Y}\le C R^{-1}\lambda^{(1+\alpha)/2}\sqrt{U(t)}$，正好剩下 $\lambda^\alpha$。高端由
$\overline{r\|K u\|_w^2}\le C\lambda^\alpha U(t)+C_x e^{-C_0n}$。交叉项给 $C\lambda^\alpha U(t)/R$。含 $K^2 x$ 的项为 $O_x(r)$。上述外端余项都在给定的 $B,C_0$ 下小于所需总余项。

由[格质量稿的格上比较](density.md#格上的递推)，
$$
  U(t+C_0 n+L)
      \le C_\alpha\sup_{\lambda,w}\lambda^{-\alpha}\overline X(\lambda).
$$
代入 (4)、(8)。在 $|\log\lambda|>b_0n$ 用 $X_s(\lambda)\le C_x\min(1,\lambda)$。先取 $\delta_0$ 小、$M_0$ 大，使 (4) 中第二项的总系数足够小，再取固定 $R$ 大，最后取 $n_0\ge\log R$。对所有 $n\ge n_0$ 得
$$
    U(t+C_0n+R^2)\le e^{-2}U(t)+C_x e^{-3n}.
$$
从 $t_{n_0}=0$ 起令 $t_{n+1}=t_n+C_0n+R^2$，于是 $t_n\asymp n^2$，$U(t_n)\le C_x e^{-n}$，由单调性得 (1)。

对 (2) 用[格质量稿末节](density.md#回到任意横窗)的同一证明，改用 $J=c\sqrt{\log P}$，$c>0$ 取充分小。该稿 (10) 的常数先对 $x,kx$ 各取一次，再令 $c$ 小到中段 $O(J)$ 的误差由所得指数支付。对 (3) 用该稿的[整数半径求和](density.md#从截断均值到两种取样)，在 $s$ 处阈值改为 $e^{\pm c\sqrt s}$，$c$ 足够小则仍可和。对每份测试可有不同的 $c$，回传的事件是下极限严格正和上极限严格负，对每份测试都成立，故失败事件的同一谱投影在稠密族上为零。单位换元对这些下极限和上极限不变。

结论只给伸展指数，仍允许非原子的奇异连续概率。没有把 (2) 当作固定正幂，也未由此证明压力消失。
