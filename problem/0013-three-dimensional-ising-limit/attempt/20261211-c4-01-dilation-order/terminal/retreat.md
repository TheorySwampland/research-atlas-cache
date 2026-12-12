# 无原子时的近端小壁与外层能量

`ising-01` · Lacia。候选。采用[小相位递增 (4)](monotone.md#条件虚场的奇部本身递增)、[叶的薄层切分与外壁小片 (4)–(7)](linear.md#叶奇部的一份插值)、[给壁偶部 (2)](../rank/wall.md)及其各自输入。本页不要求同窗三次严格差。针对全排名最佳比单位的应用，使用[极值紧列 (1)](../rank/tight.md)和[紧列无原子 (1)](../audit/tight.md)的候选结论。

## 剂量接近一时的相位

$Z$ 为任意实际磁切线的正倍数，$g$ 为二点平方根，允许用一致可比的量。考虑一列长宽比有固定上盖的矩形盒 $D$，最长边 $r$，各自支在其中的非负有界密度 $v$，记 $d_D(x)=d(x,\partial D)$，$a_0$ 为[切分稿](cut.md)的壁距指数。假设 $\kappa\downarrow0$，$c_0>0$ 固定，且

$$
     F_Z(v)\le1-c_0\kappa,\qquad
     L=\kappa^{-1}\int_D
                g(d_D(x))(r/d_D(x))^{a_0}\,dv(x)\le L_*<\infty,
             \qquad g(r)J_Z(v)\longrightarrow0 .
     \tag{1}
$$

$L_*$ 可为任意固定常数。令 $1+e_D(t)+\mathrm i o_D(t)$ 为在实现切线的原格上给定盒壁图样、以全格配分归一后的条件消息，虚源 $t v$。格距及自由耗尽先按每一枚固定窗分别送极限。则

$$
   \boxed{\qquad
       \sup_{0\le t\le1}
       \left(\|o_D(t)\|_\infty+\|e_D(t)\|_\infty^{1/2}\right)
                                           \longrightarrow0 .
   \qquad}                                                         \tag{2}
$$

若再有 $\kappa J_Z(v)/|v|\to0$，(2) 的右端可用 $o(L)$。确实 $L$ 有正下界时直接由 (2)，$L\to0$ 时由[线性稿 (4)](linear.md#叶奇部的一份插值)，用 $g(r)|v|\lesssim\kappa L$ 即得。空窗不作比。

### 有限层内壁

以下固定一个任意小 $0<B\le1/16$。记 $\phi_j(t)$ 为第 $j$ 张壁全正时，壁内源 $t v$ 的条件相位，从 $t=0$ 起提升。初始外壁编号零，向内的壁只保留壁内源，壁站按[消息稿](message.md#从格上读取消息)去掉。取一个稍后固定的大整数 $N$，取 $\tau>0$ 使 $6N\tau<1/100$ 且所用同心内缩盒长宽比有共同上盖。第 $j$ 张壁沿 $d_D=s_j$，其中 $s_0=0$，$s_j\in[(3j-1)\tau r,3j\tau r]$，$1\le j\le N$。内缩取每张面都向内移 $s_j$。可以同时做到

$$
 \begin{aligned}
       &\int_{\{d_D>s_j\}} g(d_D(x)-s_j)\,dv(x)
                                       \le C_0\kappa L_*,\\
       &\int_{\{s_j<d_D<s_{j+1}\}}
              g\big(\min(d_D-s_j,s_{j+1}-d_D)\big)\,dv
                                \le C_N\tau^{a_0}\kappa L_* .
 \end{aligned}                                                      \tag{3}
$$

$C_0$ 可取与 $N$ 无关。确实 $d_D>6N\tau r$ 部分的费用至多是原权常数倍。近壁部分对每个 $s_j$ 在各自区间平均，$\int g(|d_D-s_j|)\,dv$ 至多 $C g(\tau r)$ 乘近壁质量，即 $C_N\tau^{a_0}\kappa L_*$。这是滑动上幂 $\beta<1$ 及原权的正幂给出的。每张各自选合用值，最后取 $\tau$ 小到使 $C_N\tau^{a_0}\le1$。$j=0$ 用原积分即可。

在每层的内自由图，删域单调性使源的 $F$ 至多 $1-c_0\kappa/2$，给格误差留出余量。全正壁在内图对该源的磁化由 (3) 至多 $C\kappa L_*$。按[鬼相位及导数 (1)](../../20261211-ising-c4-09/ghost.md#结论)，对全体这些层有

$$
       0\le\phi_j(t)\le\frac{C_4 L_*\kappa}{1-t+\kappa},
             \qquad
       0\le\phi_j'(t)\le C_4 L_*/\kappa\qquad(0\le t\le1).
       \tag{4}
$$

$C_4$ 与 $N,\tau$ 无关。若 $L_*=0$ 结论平凡。取 $\lambda>0$ 足够小，使 $C_4 L_*\lambda<B/2$。固定 $N$ 使 $C_4 L_* /(1+N\lambda)<B$。再取 $\tau$ 足够小，最后读充分晚的试验，故 $1-N\lambda\kappa>0$。

### 向内退一个剂量

对每个 $j<N$，若 $\phi_j(t)\ge B$，则

$$
                      \phi_{j+1}(t-\lambda\kappa)>B .              \tag{5}
$$

只在 $t\ge\lambda\kappa$ 时使用。由 (4)，在退后的剂量 $s=t-\lambda\kappa$ 仍有 $\phi_j(s)\ge B/2$。假如 $\phi_{j+1}(s)\le B$，内核在第 $j+1$ 张壁的条件消息减一在整段剂量 $[0,s]$ 上为 $O(B)$，且其奇部递增。具体地，按[相位稿 (4)](monotone.md#条件虚场的奇部本身递增)的证明，用 $|\partial_h\log\rho|\le \tan(4B)\partial_h\phi$ 沿有序变化积分，在 $[-b,b]$ 内 $\log\rho$ 的振荡至多 $2B\tan(4B)$，并在零实场取零。这里 $b$ 为第 $j+1$ 张全正壁的实际实场。故相位加模给该上盖，对整图零场边际平均再归一只改常数。

第 $j$ 到 $j+1$ 张壁间的薄层条件消息减一为 $O(C_N\tau^{a_0} L_*)$，由 (3) 和[壁稿 (2)](../rank/wall.md#有限图)，可令其任意小。按[线性稿 (6)–(7)](linear.md#外壁小片)的分区，内核条件消息投影至第 $j$ 张壁的奇部至多

$$
                      C\,\tau^{-2-\beta} g(r)J_Z(v)+o_{\rm grid}(1).
$$

这里只用内核在自身壁上的相位小及其奇部的递增性。用正系数将 $s$ 倍内源磁荷上盖到整窗最终值。该项在固定 $N,\tau$ 后趋零。合并内核和薄层时，精确的分母为一加两居中消息的配对，故与内核单独投影的误差至多 $C C_N\tau^{a_0}L_*$。全段的条件消息在一附近，因而无提升分支变化。先令此误差远小于 $B$，再使投影奇部远小于 $B$，得到 $\phi_j(s)<B/2$，矛盾。所有这些估计可先固定有限张壁与有限个剂量，再分别取足够晚格，整段一致小量只用上盖不需同时选无限多网格条件。

若 $\phi_0(1)\ge B$，逐次用 (5) 得 $\phi_N(1-N\lambda\kappa)>B$，与 (4) 矛盾。故 $\phi_0(1)\to0$。全段全正相位至多此值。由相位稿的同一模与振荡论证得到 (2)。此处假如只在一张内壁使用 (4)，上盖并不随 $\kappa$ 自动趋零。关键是 $N$ 允许依赖固定的 $L_*,B$。

## 末端有余量时的粗能量判据

取[全排名比较](../rank/transfer.md)正向最佳比一、反向大于一的共同短距场对族，要求 $g=g_Z\asymp g_W$ 全尺度一致。仅需 $F_Z\le F_W$ 和[极值紧列](../rank/tight.md)、[紧列无原子](../audit/tight.md)给出的下式

$$
             \lim_{\lambda\downarrow0}
                  \sup_{\substack{Z,W,u\ne0\\ F_W(u)\le1}}
                    \frac{\lambda J_Z((1-\lambda)u)}{|u|}=0 .
             \tag{6}
$$

所有窗是有界紧支非负体窗。设 $\kappa\downarrow0$，$F_W(f)\le1$。按[终端稿](stopping.md#按局部半径停树)设 $f$ 几乎每个 $x$ 有 $r_x>0$ 满足 $F_Z(f\mathbf1_{Q_{r_x}(x)})\le1-\kappa$，取 $R(x)=\sup_y(r_y/2-|x-y|_\infty)_+$。半径可每次试验限制在一份正紧区间。将粗尺度的三点能量范数定义为

$$
      \mathcal B_R(f)^2
         =\sup_{0<h\le f}\frac1{|h|}
           \int\sum_{\substack{s\in 2^{\mathbb Z}\\s\ge R(x)/6}}
                            g(s)^2 h(Q_s(x))^2\,dh(x).
$$

若 $\mathcal B_R(f)\le L_0\kappa$，$L_0$ 为任意固定有限常数，则

$$
      \boxed{\qquad
                \liminf_{\kappa\downarrow0}
                       \frac{1-F_Z(f)}{\kappa}\ \ge\ 1 .
      \qquad}                                                       \tag{7}
$$

这里每项可换不同的场对、不同窗与半径。证明不需要同窗三次序。$\mathcal B_R$ 的限制比[线性门槛](linear.md#判据)中只看单球更强，但无需预先指定 $L_0$ 小，且保留了全部一阶余量。

### 磁荷用较小系数归一

固定 $0<\epsilon<1$。令 $a=1+(1-\epsilon)\kappa$。若 $0<u\le f$ 且 $F_Z(u)\le1-\kappa$，则 $F_Z(au)\le1-\epsilon\kappa$，并有

$$
              J_Z(au)\le \rho_\epsilon(\kappa)|u|/\kappa,
                                  \qquad\rho_\epsilon(\kappa)\to0 .
              \tag{8}
$$

这是在[正分式](../../20261211-conformal-locality/choice/magnetic/odd.md)中比较 $a$ 和 $1-\kappa$ 两个剂量，最大比值在上界 $\lambda=1-\kappa$ 处，费用 $O_\epsilon(1)$，再用 (6)。

取固定小的 $\eta>0$。若 $F_Z(af)\ge1$，按[终端稿第一次接触](stopping.md#选取第一枚接触子窗)可取非零 $h\le f$，$F_Z(ah)<1$，使

$$
         J_Z(ah)=\eta |h|/\kappa,\qquad
         J_Z(au)\le\eta |u|/\kappa\quad(0\le u\le h).
         \tag{9}
$$

只须将原稿的右侧比较函数换成线性质量，(8) 保证接触子窗不会退化为空。

作[终端停树](stopping.md#按局部半径停树)，沿实际 $h$ 付切面费用。令 $b_C=g_C h(C)$，壁积分 $H_C$ 也按 $h$。由 $\mathcal B_R$ 的定义每棵树都满足

$$
        \sup_C b_C\lesssim L_0\kappa,\qquad
        \sum_C b_C^3/g_C\lesssim L_0^2\kappa^2 |h|.
$$

确实 $x\in C$ 时 $R(x)\le6 r_C$，取 $r_C\le s<2r_C$，$Q_s(x)$ 含 $C$。第一式用子窗 $h|_C$，第二式用 $h$ 及同一链每个二幂尺度只有固定多盒。故 $\sup H_C\lesssim L_0\kappa$，$K H\lesssim H$，见[切分稿 (2)](cut.md#树和估计)。还逐树有 $\sum_C H_C^3/g_C\lesssim L_0^2\kappa^2 |h|$，由同稿按原生成壁的几何收链，或[紧列稿 (5) 上方的求和](../rank/endpoint.md#允许按树截断)。

在各叶用 (8) 和 (1)–(2)，得到

$$
          \|o_D\|_\infty+\|e_D\|_\infty^{1/2}
                                     \le o(1) H_D/\kappa .
$$

常数对所有可能叶统一，否则抽一枚违例叶即违反 (2) 的相对小量版本。充分晚时将 $o(1)$ 换为 $\eta$。令 $A_C=\eta H_C/\kappa$。由 (9)，奇部主项可在每盒内按 $\eta h/\kappa$ 从下向上分配。用[明幂稿 (6)](threshold.md#只对偶部使用一次范数)的一致范数归纳，以 $A$ 替换该处的 $H$，得到 $\|o_C\|_\infty+\|e_C\|_\infty\lesssim A_C$。这里 $\eta L_0$ 预取充分小，常数与 $\eta$ 无关。

同一归纳给整段剂量的上盖，故可用[单次锥比较 (6)](logarithm.md#单次合并按真实磁荷支付)，按 (9) 得

$$
      p_{C,Z}\lesssim A_C^2 J_Z(a h\mathbf1_C)
                  \lesssim \eta^3 H_C^3/(\kappa^3 g_C).
$$

全树相加后

$$
      J_Z(ah)\le \big(\rho_\epsilon(\kappa)+C\eta^3 L_0^2\big)
                                                 |h|/\kappa .
$$

先选 $\eta$ 使第二项小于 $\eta/2$，再取 $\kappa$ 充分小，即与 (9) 矛盾。由此 $F_Z(f)<1/a$，送 $\epsilon\downarrow0$ 得 (7)。

## 近取等列的限制

在同窗三次严格差的附加前提下，[线性门槛 (1)](linear.md#判据)迫使接近首根的子窗中有球满足相应的单球下界。在 (6) 的前提下，任意 $\kappa\downarrow0$ 且 $1-F_Z(f)=o(\kappa)$ 时，每个上述局部余量选法都要满足 $\mathcal B_R(f)/\kappa\to\infty$。这一结论仍允许多个弱球逐层叠加，使外层能量远大于 $\kappa$。一般嵌套列的排除待证。
