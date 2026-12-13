# 用同一组记录分开半周奇偶

沿用[协方差传递 (1)–(4)](fold-residual.md)。设 $d=(r_i/r_j)^2$，记 $\mathcal R^\pm$ 为给定记录后平均协方差在两份 $U$ 类型上的算子。则对任意 $\varepsilon>0$，只要 $r_j/r_i$ 充分大，就可在中间选固定上限数目的上述记录，使
$$
         \boxed{\qquad
             \|\mathcal R^-\|\le\varepsilon d,\qquad
             \|\mathcal R^+-P_{ij}^+\|\le\varepsilon d .
                   \qquad}                                                  \tag{1}
$$
记录依赖两端半径，但与所读函数无关。关键是两份估计使用相同的实际分区记录。在共同的全局偶、$M$ 偶空间里，$\mathcal R$ 也按 $U$ 分块，因为整组给定资料在 $U$ 下不变。

## 对不变的一支

令 $A=\sum_s\lambda_s$，对所选记录求和。用[协方差传递 (4)](fold-residual.md)，在有序乘积中展开各 $P-\Lambda$，则
$$
          d^{-1}\|\mathcal R^+-P_{ij}^+\|
                   \le C\big(\exp(C\rho^\gamma A)-1\big)+C_n L^{-2}.          \tag{2}
$$
确实每一项如果用了 $m$ 个减项，剩余就由 $m+1$ 段**完整未改传递**给出，按该稿 (1) 各付一个常数和这一段的半径比平方。每个减项代替固定倍率的一段，按 (3) 加上该倍率的补偿常数，付 $C\lambda_s\rho^\gamma$。于是只是上式所列指数，不在每个未改小段多付一个常数。

## 对变号的一支

有
$$
             d^{-1}\|\mathcal R^-\|
                    \le C e^{-c A}+C_n L^{-\zeta} ,                         \tag{3}
$$
$\zeta>0$ 可减小。$U$ 奇且 $M$ 偶意味着在 $UM$ 镜面反射下奇。故每一道空档的传递 $P$ 在此支可用[旋转后的秩一 (2)](displacement-sector.md)及[位移幂](displacement-power.md)。下面指定这份秩一的左右向量。

设空档的半径为 $a<b$。用[同侧磁对 (1)](fold-hit.md)的 $X$ 在半径 $a$ 以内固定比例、$b$ 以外固定比例各取一个，分别投到近侧的分隔层得 $x,y$。它们的二次范数统一有界，$\langle P x,y\rangle\asymp (a/b)^2$。可将空档传递换成
$$
                    P_* v= P x\,
                          \frac{\langle P v,y\rangle}{\langle P x,y\rangle}.
                                                                            \tag{4}
$$
其误差范数至多 $C(a/b)^2 L^{-\zeta}$。确实先除以 $(a/b)^2$，归一后的算子有固定上盖，分母有正下盖。(4) 在这一范围随算子 Lipschitz 变化，在秩一算子上就是原算子。取足够好的秩一逼近即证。空档端部选择的磁对只是为指定方向，不作为所给分区记录的一部分。

在负支的有序乘积里把全部空档换成 (4)，包含最左和最右。与全部小段保持 $P$ 的基准乘积比较，每个小段使用 $P-\Lambda$ 正好将整体乘以
$$
                  1-\xi_s,\qquad
          \xi_s=\frac{\langle\Lambda^- f,g\rangle}
                         {\langle P^- f,g\rangle} .
$$
$f$ 是左边空档的 $P x$ 除以该空档的半径比平方，$g$ 是右边空档的 $P^* y$ 作同样归一。于是二者范数统一有界。分母是两边远端标准磁对的配对除去两个空档的尺度因子，按[标准消息](fold-hit.md)有固定正上下界。分子由[协方差稿 (3)](fold-residual.md)求得。$E[f Z_s], E[g Z_s]$ 各有固定正上下界，因为分别是远端标准磁对和小盒中心对的真实配对除去相应空档尺度因子，正是[同侧两腿 (1)](fold-hit.md)。夹层宽度的倍率已固定。故 $\rho$ 充分小时，
$$
                           c\lambda_s\le\xi_s\le C\lambda_s<1/2.
$$
取基准乘积时，换秩以前是原始 $P_{ij}^-$，范数至多 $C d$。对两份乘积，换秩费用均至多 $C_n L^{-\zeta}d$，因为固定 $n$ 后每个空档都有完整的两次幂，夹层数固定。乘上各个 $1-\xi_s$，代回[协方差稿 (4)](fold-residual.md)即得 (3)。

## 常数选择

先定 $A_0$ 大使 $C e^{-c A_0}<\varepsilon/3$。再取 $\rho$ 小，确保 (3) 中各局部比较及 $C(\exp(C\rho^\gamma(A_0+1))-1)<\varepsilon/3$。由[滑动幂 (2)](input.md)，
$$
                    c\rho^{4\beta}\le\lambda_s\le C\rho^{4\alpha}<1 .
$$
选 $N$ 使 $N c\rho^{4\beta}>A_0$。再选 $L$ 大到对所有 $n\le N$，(2)–(3) 的余项均小于 $\varepsilon/3$，并确保第一个记录半径已经足够大。全部长宽比足够大时从内向外依次选至多 $N$ 个满足空档要求的记录，$A$ 首次达到 $A_0$ 即停。此时 $A_0\le A\le A_0+1$。用这一停取方式，不必把同一 $\rho$ 下不同起始尺度的 $\lambda_s$ 假定为同一数值。由此得 (1)。
