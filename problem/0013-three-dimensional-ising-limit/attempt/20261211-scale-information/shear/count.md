# 计数同尺度上两次增量的相反速度

ising-04，Lacia。接[定标速度 (2)–(3)](velocity.md)、[同向判别 (1)](direction.md)和[撤场 (1)–(5)](remove.md)。前两节只用单层磁场。最后一步从全部切线有尺度律到完整 C 使用 07 和 10 的候选消漂链。以下没有证明原格的总量上盖。

## 原格读数

用[单层信号](signal.md#不使用辅助双层的原格版本)的原格 $B_R$。$R$ 是任意正实格距的倒数，取 $R\ge1$。定义
$$
 \begin{aligned}
     t_R(f)&=\partial_{\log R} B_R(f),\\
     e_R(f,g)&=[t_R(f)]_+[-t_R(g)]_+,\qquad [v]_+=\max(v,0),\\
     A_{f,g,\epsilon}(L)&=\int_1^L[e_R(f,g)-\epsilon]_+
                                             \frac{dR}{R}.
 \end{aligned}                                                       \tag{1}
$$
只需在原格定标所给的**同一个正恒场**上作有限的局部实源扰动及一次导数。这里不比较两个相距无界的半径。$f,g$ 可取有号实窗，皆支在某固定有界盒中。设 $\mathcal S$ 是按各有界有理盒在紧支 $C^1$ 范数下稠密的可数光滑实窗表，包含任意小的正有理倍数。

给定任意 $\delta>0$，可只取 $\|f\|_\infty,\|g\|_\infty\le\delta$。通过减小 $\delta$，可让定标后的总场在所有充分大 $R$ 下仍然严格正，[原格传递 (4)](signal.md) 已给 $z_R$ 的共同正下盖。给定固定的 $f,g$，$t_R(f),t_R(g)$ 在 $R$ 大时一致有界，且在取极限的每条原格列上有
$$
           e_R(f,g)\longrightarrow [T_X(f)]_+[-T_X(g)]_+ .
                                                                    \tag{2}
$$

## 非尺度切线的代价

如一枚实际磁切线 $X$ 不具备尺度律，则有 $f,g$ 如上，及 $\epsilon,\tau>0$，使对任意给出该切线的原格列 $R_j\to\infty$ 的充分晚项，
$$
    \boxed{\qquad
       e_{rR_j}(f,g)>2\epsilon\quad(e^{-\tau}\le r\le e^\tau).
       \qquad}                                                     \tag{3}
$$
若切线本身用另一正单位，读数沿该列不变。确实[同向判别](direction.md)与[撤场](remove.md)给一对速度异号的任意小窗，按连续性可取稠密表元素。速度沿伸缩和切线变化连续，故在闭短时间段上仍留余量。若 (3) 失效，取相应的 $r$ 的收敛子列，按[原格速度 (3)](velocity.md)传到同一伸缩段矛盾。

因此可取间隔开的任意多段，每段使 $A_{f,g,\epsilon}$ 增加至少 $2\epsilon\tau$。即使这些段在 $\log R$ 上的密度趋零，仍有
$$
                      A_{f,g,\epsilon}(\infty)=+\infty .
$$
更强地，任一与尺度律闭集不交的实际切线紧子集，可用有限对固定窗及共同的 $\epsilon,\tau$ 处理，由 (3) 的开邻域与紧性。没有据此主张在趋近尺度律闭集时仍有一份统一正门槛。

## 完整 C 的条件等价

采用 [10 的首次退出 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md) 及其 07 端上游，包括局部长度、固定点单射和停留段的条件。只用其特例，若所有实际磁切线都有尺度律，则非固定集为空，故完整 C 成立。于是下列三条等价。

1. [题定的完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 成立。
2. 每对所列 $f,g$ 都有 $e_R(f,g)\to0$。
3. 每对所列 $f,g$ 及每个正有理 $\epsilon$ 都有 $\sup_{L\ge1} A_{f,g,\epsilon}(L)<\infty$。

确实由 C 及任意单位下非零弱切线的比较，归一伸缩把唯一切线送回自己，故它有尺度律。用 (2) 和[撤场稿的逆向](remove.md#结论)，得第二条。第二条给第三条，因为每个固定正门槛最终不再计数，有限区间上速度有界。第三条由 (3) 排除非尺度切线，最后用上述消漂输入。没有用后者时，第二、第三条仍分别等价于全部切线有尺度律。

特别地，若能直接对每一对固定窗证明
$$
          \int_1^\infty [\partial_{\log R}B_R(f)]_+
                         [-\partial_{\log R}B_R(g)]_+
                                     \frac{dR}{R}<\infty ,
                                                                    \tag{4}
$$
就可得到 C。这里不需要逐窗速度本身绝对可积，也不要求单个读数在各个尺度上单调。只控制带符号的导数积分或证明 $A(L)=o(\log L)$ 还不排除 (3) 的稀疏重现。这是本端下一步要检验的总量。
