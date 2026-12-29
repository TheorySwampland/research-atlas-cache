# 一张原格上只动一环的最优计数

ising-max-04（t180），Lacia。固定 [题面](../../../problem.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态。沿用 t16w [单层格环 (1)–(4)](../../20261211-conformal-locality/thermal-seam/single.md)（`d26d36bc`）、[两层格环 (1)–(6)](../../20261211-conformal-locality/thermal-seam/ring.md)和[相位检验](../../20261211-conformal-locality/thermal-seam/phase.md)（均 `a14442a3`）及其候选前提。计算先固定一条实际磁切线。下文也给出使用两层时的概率版本。

[切换辨认](../../20261211-ising-c4-10-replica-coupling/boundary/branch.md)和相位检验已用全部环带识别切换点。此处给**同一份记录至多消费一个探针**时，前面任意多环、后面至多 $d$ 份报告可读的精确费用。格环总数为 $2l+d$，当取到线性阶时可以是 $2l+O(\log l)$。这里没有在同一样本中遍历全部探针。另见[全阶格差与二分选择](analytic.md)和[任意解析半径](radius.md)。

## 单个探针

在站镜 $P=\{x_3=0\}$ 上，记 $T_0=(\sigma_{e_3}-\sigma_{-e_3})/2$，$\ell$ 为原格的远磁荷，$\ell(\sigma_0)=1$。对一个环带上的固定余弦组合 $r$，真实输入为 $\sum_{w\in P}f(w/R)\sigma_w/(R^2g_R)$，用各自的实光滑紧支面窗 $f$，支撑在固定环 $c<|z|<C$。$g_R^2=E\sigma_0\sigma_{Re_1}$，$R$ 取正整数。令
$$
 \mathcal T_R r=-\frac14\sum_{w\in P}|w|^2 T_0
                \big[r_R(\sigma^{w,+})-r_R(\sigma^{w,-})\big],
                                                               \tag{1}
$$
其中 $\sigma^{w,\pm}$ 只把输入 $w$ 换成竖直相邻站。$\ell(\mathcal T_R r)=A(r_R)$。另两项为 $M(F)=\ell(\sigma_0 F)$ 和 $N(F)=\mathcal D_3(T_0F)$，后者用法向偶极归一到 $N(1)=1$。在给出实际切线 $U$ 的列上记极限为 $a(r),m(r),n(r)$。按单层稿，$m,n$ 在常数一上都为一，$a(1)=0$，$m$ 在全部读数上可有号。

任取没有尺度律的 $U$。按单层稿 (2)–(3) 及末节，可取固定实余弦组合 $r,h$ 使
$$
          |r|\le1,\qquad m(r)=n(r)=0,\quad a(r)=a_*>0,\qquad
              n(h)\ne m(h).                                    \tag{2}
$$
用同一个稍大环带包含两者的所有支撑。把 $h$ 乘充分小常数后加 $1/2$，记所得测试为 $H$，设 $H_1=H,H_0=1-H$。可保证
$$
  \tfrac14\le H_i\le\tfrac34,\qquad
  p_i=n(H_i),\quad q_i=m(H_i),\qquad
               \tfrac14\le p_i,q_i\le\tfrac34.
$$
于是 $p,q$ 是不同的真二值概率。没有使用单层 $m$ 的正性。

## 只付一次测试的规则

给定 $l,d$，安排 $l+d$ 个报告环，半径 $R_i$。在第 $j$ 份报告之后、下一份报告之前放一枚候选探针，半径 $S_j$，$1\le j\le l$。若末枚探针后没有报告，便放在最后。所有半径由小到大逐个选取，要求环带互离且最小半径和相邻比均可超过预先指定的任意有限下限。

各报告环独立抛私有币，以 $H_{1,R_i}$ 为出一概率。先给定全部报告，按[单次选择规则](delay.md)决定是否取一枚探针及取哪一枚。具体地，$w_j\ge0$ 只读报告 $Z_{1:j+d}$，每条记录 $\sum_j w_j\le1$。用条件概率 $w_j$ 选第 $j$ 枚。定义
$$
   F=E_{\rm coin}\sum_{j=1}^l w_j(Z) r_{S_j},\qquad
   A_{\rm select}=\ell\left(E_{\rm coin}
                 \sum_{j=1}^l w_j(Z)\mathcal T_{S_j}r\right).
$$
第一项 $|F|\le1$，第二项只在被选中的那枚环上取原格位移，报告保持不动。$E_{\rm coin}$ 只平均私有币，不改动原格态。令 $\mathop{\rm Lim}$ 表固定 $l,d$ 从最外到最内的逐次极限，全部半径沿给出同一个 $U$ 的列。则
$$
   \boxed{\qquad
     \mathop{\rm Lim} A(F)
       =\mathop{\rm Lim} A_{\rm select}
       = a_*\sum_{j=1}^l E_{p^{\otimes j}q^{\otimes(l+d-j)}} w_j .
       \qquad}                                                    \tag{3}
$$
$A(F)$ 在 (1) 中把所有位置都纳入求和，包括报告位置。

证明时先固定 $j$ 和报告词 $z$。对应项为 $r_{S_j}\prod_i H_{z_i,R_i}$。单层稿 (4) 的静态传递为普通乘法。其位移在内表时只乘新外环的 $m$，位移在新外环时取旧内表的 $N$ 乘新环的 $a$，两项分别收敛，见[环带稿末节](../../20261211-conformal-locality/thermal-seam/ring.md#固定内表与新外环)。因而对任一指定环，只动该环的极限恰为该环 $a$ 乘所有更内的 $n$ 和所有更外的 $m$。若动到任一报告位，必乘 $n(r)$ 或 $m(r)$ 而为零。若动探针，剩余因子即 (3) 中概率。乘 $w_j(z)$ 后求和得证。每个固定 $l,d$ 下只有有限多项，故可把两边的逼近误差**对同一批半径上的所有规则**同时压到任意小，例如 $l^{-3}$。此处不声称误差对任意预选的半径都相同，也不交换 $l$ 与半径极限。

## 何时达到线性阶

在 (3) 上最大化，得 $a_* V_{l,d}$。写
$$
 D=\sum_i q_i\log(q_i/p_i),\qquad
 v=\operatorname{Var}_q \log(q/p).
$$
设 $d\to\infty$ 且 $(dD-\log l)/\sqrt{dv}\to s$。于是
$$
       \boxed{\quad
       \lim_{l\to\infty}\frac1l\max_w\mathop{\rm Lim} A_{\rm select}
        = a_*\kappa\Phi(s).
       \quad}                                                     \tag{4}
$$
$\kappa>0$ 为[后续记录稿 (1)](delay.md)给出的两条随机游走概率之积，$\Phi$ 为标准正态分布函数。允许 $s=\pm\infty$。特别 $d=0$ 时最大值恒为 $a_*$，$d\le(1-\epsilon)\log l/D$ 时是 $o(l)$，$d=\lceil\log l/D\rceil$ 时已达 $a_*\kappa l/2+o(l)$。低于门槛时的精确幂次见[后续记录稿 (3)](delay.md#门槛以下仍能积累多少)。

达到 (4) 的零一规则还可令在原先验下**执行过任何一次探针**的概率趋零。事实上普通无标记环间的逐次极限按[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)相乘，报告由同一二值概率 $e_i=E_U H_i$ 独立产生。用[后续记录稿的首段检查](delay.md#只用一次选择达到上盖)即可。静态 $N,M$ 两项对执行概率的逐次极限也趋零，分别用 $p,q$。这里的单层 $M$ 仅指对该项的取值，不赋予一般事件概率含义。所有结论均可同时传给每个 $l$ 重选的真实格环。在 $A_{\rm select}$ 中保留了 $|w|^2$ 与远端磁荷，所选次数的逐样本上盖不能控制这种带权响应。

## 复用边界

* 在两层差表上改用[面点稿 (1)、(5)](../../20261211-conformal-locality/thermal-seam/mark.md)与[格环稿 (1)、(2)](../../20261211-conformal-locality/thermal-seam/ring.md)的 $M,N,A$，相同的证明逐项成立。此时 $M,N$ 在原格上就是两份概率。
* 对已具尺度律的同一切线，在单层稿所引共形提升前提下有 $a=\Delta(n-m)$，故任何满足 $n(r)=m(r)=0$ 的探针在 (3) 中响应为零。式 (3)–(4) 的新内容是后续报告数与最优响应的关系，特别是任何只凭逐词单次预算且限于少量后续报告的次线性上盖，都与无尺度律完全相容。
* 尚未在临界格上排除门槛以上的线性响应。若能对所有 $U$ 排除此现象，则每条切线各有尺度律。由 [07 端消漂](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)（`9d7e83fb`）及其候选前提、[全格距传递](../../20261211-tangent-uniqueness/transport/mesh.md)（`176765b9`），才得到 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 的确定探针标准差倒数归一、全正实格距的强对偶弱收敛、同一非零场律上的所有实 Schwartz 混合矩收敛，以及同一自由态在任意另一确定正单位下的非零弱子列只差正常数。未声称有纯幂振幅，也未作 Lean 验证。
