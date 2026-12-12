# 远参考波与固定交空间的统一消失

Lacia，t16x。取题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的实际切线，按[最小磁权 (1)](../mellin/weight.md)选 $K,\pi,d_*=1/2+\delta$。采用 02 [高阶系数 (1) 及末节][coefficient]、[强振荡衰减 (1)][decay]、[单磁输入的热波图][magnetic]、06 [短长度 (1)][short]及各自候选前提。假设无穷多个固定整数 $a\ge1$ 的 $c_a$ 在 $\operatorname{supp}\pi$ 恒为一，沿用 t16w [远参考波 (1)–(2)][far]的编号。下文仍保留逐切线的输入。

## 固定交空间的估计

设 $X\in\operatorname{supp}\pi$，$\Phi_X=J_X1$，$T_X=J_X e^{-m^2}$，$\Pi_{R,j}$ 为磁翻号奇、$\Lambda\le R$ 及 $|S|\le j$ 三个闭子空间交的正交投影。$M$ 为内部质量，$\Lambda$ 为内部长度，$S$ 为整数静止自旋。任取 $R>0$、有限整数 $j\ge0$、$0<u\le 2$ 及 $\epsilon>0$，存在 $s>\delta$ 与 $C<\infty$，使对每个磁翻号奇的 $w$ 有
$$
  \boxed{\quad
       |\langle T_X,w\rangle|+\|\Pi_{R,j} w\|
           \ \le\ \epsilon\|(1+\Lambda)^{-u}w\|+ C\|M^s w\|.
       \quad}                                                       \tag{1}
$$
$s$ 可在充分接近 $\delta$ 的右邻域中任取，$C$ 可依赖 $s$。所有常数对 $X$ 一致。这里不要求 $w$ 来自单磁场，亦不要求 $w$ 自身的自旋有界。

因此 t16w 的远参考波 $b_i$ 及其每一固定阶伸缩导数 $w_i=D^k b_i$ 都满足
$$
 \boxed{\quad
  \int |\langle T_X,w_{i,X}\rangle|^2\,d\pi(X)
             +\int\|\Pi_{R,j} w_{i,X}\|^2\,d\pi(X)
                      \longrightarrow0 .
       \quad}                                                       \tag{2}
$$
确实取 $\delta<u<1/2$，远参考稿 (2) 给首项所需的统一加权范数及任一固定 $s>\delta$ 下的末项小量。先取 $i$ 的极限上界，再让 $\epsilon$ 下降到零。交投影可由几份可测投影的交替乘积取强极限。等式容许各纤维的测试随 $i,X$ 改变，包含任意变中心系数。

## 两次换测试

由最小磁权，在 $0<L\le1$ 有
$$
      h_X(L)=L^{-1/2}\sqrt{K_X(1/L)}
                   \le C_\nu L^{\delta-\nu}
                                 \qquad(\nu>0).                     \tag{3}
$$
实际用的是该稿 (1) 第二行在 $\sigma_{\log(1/L)}X$ 上的下盖，因该切线在 $L$ 处的二点正是 $K_X(1/L)^{-1}$。支撑双向不变由磁权的拟不变性。

取满足假设的整数 $a$，$q=\sqrt a$，置
$$
       V_{a,X}=J_X(1+m^2/a)^{-a},\qquad
       W_{a,X}=\mu_X(\cos(qx))V_{a,X}.
$$
由 02 系数稿 (1) 的高阶接口，输出在 $M\le L\le1$ 与 $\Phi_X$ 的差至多 $C_a h_X(L)L^{\eta_a}$，$\eta_a>0$。系数确为一，因为 $X^{[q]}$ 仍在支撑上。$T_X$ 同带误差至多 $C h_X(L)L^2$。取 $\nu<\min(2,\eta_a)/2$，由 (3) 将低质量二幂带平方求和，高质量只用两者的普通范数，得
$$
              \sup_X\|M^{-s}(W_{a,X}-T_X)\|<\infty
                  \qquad(\delta<s<\delta+\nu).                     \tag{4}
$$
这笔费用允许随 $a$ 任意增长。

另一方面有
$$
                \sup_X\|(1+\Lambda)^u W_{a,X}\|\to0
                                     \qquad(a\to\infty).             \tag{5}
$$
先取普通范数。$V_{a,X}-T_X$ 在普通范数下一致趋零，由紧质量段的一致收敛及 $(1+m^2)^{-1}$ 和共同质量谱幂上盖。$T_X$ 在变化切线上强连续，可张量一枚固定外波，先截正紧质量带使用共同磁测试，再用谱幂撤两端。故由 02 强衰减及紧性有 $\sup_X\|\mu_X(\cos(qx))T_X\|\to0$。为直接覆盖 $u=2$，在 $0<t<\infty$ 对热波用 02 单磁输入稿的
$$
      \|\Lambda^2 J_X e^{-tm^2}\|
                    \le Ct(t^{-\delta_-/2}+t^{-\delta_+/2}),
                  \qquad 0<\delta_-\le\delta_+<1/4 .
$$
这个向量在 $t=1$ 附近等度连续。可用该稿所用的单磁余弦分片，对 $-\partial_t e^{-tm^2}=m^2 e^{-tm^2}$ 的余弦逆像逐片付长度平方和质量幂，逆像的 Schwartz 界在 $[1/2,2]$ 一致。同时余弦分片直接给 $\|\mathbf1_{\Lambda>L}\Lambda^2 T_X\|=O_N(L^{-N})$ 对任意 $N$。具体取偶光滑二幂分割，$|t'|\asymp H\ge1$ 的逆像片在质量端是 $O_N(H^{-N})(1+m^2)^{-1}$，支在 $\Lambda\le C H$。以形状参数 $a$、率 $a$ 的 Gamma 概率对热波积分，该变量的均值一、方差 $1/a$，任意固定非负阶矩一致有界。因此 $\|\Lambda^2(V_{a,X}-T_X)\|\to0$ 一致。乘子与 $\Lambda$ 对易，先截 $\Lambda$ 再撤截断，得 (5)。

对 $v\in\operatorname{ran}\Pi_{R,j}$，06 短长度稿 (1) 给 $|c_X(v)|\le C_{R,j}\|v\|$ 及
$$
   \|\mathbf1_{M\le L}(v-c_X(v)\Phi_X)\|
       \le C_{R,j}\|v\|h_X(L)L^{\eta}
                  \qquad(0<L\le\min(1,1/R)).
$$
可先放大 $j$ 到至少二。同 (4) 得对所有充分靠近 $\delta$ 的 $s>\delta$ 有
$$
         \|M^{-s}(v-c_X(v)T_X)\|
                         \le C_{R,j,s}\|v\| .                       \tag{6}
$$
先对 $v$ 的单位球取上确界，再以 (4) 将 $T_X$ 换成 $W_{a,X}$，(5) 允许预选充分大的固定 $a$，得 (1)。没有把 (4) 的常数在 $a\to\infty$ 时带入任何极限。

## 边界

远参考稿另有 $\|\mathbf1_{\Lambda\le R}b_i\|\to R^\alpha/\sqrt{2\alpha}>0$。故真长度带内的列与每个固定上端的交投影渐近正交。这里还不能将 $\Pi_{R,j}$ 换成 $\mathbf1_{|S|\le j}\mathbf1_{\Lambda\le R}$。12 [交空间稠密性 (1a)][finite]允许逼近时提高 $j$，没有给 (6) 所用常数的共同界。

[coefficient]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[decay]: ../../20261211-ising-c4-02-entropy/front/decay.md
[magnetic]: ../../20261211-ising-c4-02-entropy/front/magnetic.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[far]: ../../20261211-conformal-locality/marginal/far.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
