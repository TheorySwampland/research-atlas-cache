# 零平移极限中的原子质量

使用[同时相加](addition.md)、[原子数与完全正映射](count.md)的候选输入。取加回横向质心的容许纯原子子测度 $q\le p$，$L(E)=b q(E)$，$l_y=L(\{y\})$。如[占格稿](occupancy.md)，每个固定点无原子，即 $L(\{z\})=0$ 作算子恒等式对每个预定 $z$ 成立。谱点上的原子个数可以是无穷。本页另用 $b$ 与推进的一次权，但只为使有限光向能量向量稠密，实际证明中用 $b$ 的平移磨光就够。

## 结论

若 $F:[0,\infty)\to\mathbb R$ 连续，$F(0)=0$，且在零附近 $|F(t)|\le C t$，则对每枚有界 Borel 实窗 $f$ 定义
$$
                      S_{f,F}=\sum_{y:l_y>0} f(y)F(l_y).
$$
取[相加稿](addition.md#乘积态的极限表示)中的同一嵌入 $\mathcal I$。有
$$
             \boxed{\quad e^{it S_{f,F}}\mathcal I
               =\mathcal I(e^{it S_{f,F}}\otimes e^{it S_{f,F}})
                               \qquad(t\in\mathbb R).\quad}         \tag{1}
$$
特别可用 $F(l)=l^2$。此处必须取光向动量的实际份额 $l=bw$，其中 $w=q(\{y\})$。$b\sum w^2$ 没有同样的相加规则，见[总量的序 (6)](order.md#原子质量的幂不能直接作标记)。本页也没有证明 $\sum l_y^2$ 向内。

难点是先让两枚局域因子沿光线分离，测度弱收敛时一个极限原子可能由许多邻近原子合成。证明分两步，先用完全正映射排除质量转入任意小的原子，再在每个小格中排除两个不同的大原子。

## 小原子总量的一致界

令 $A\in\mathcal N,\ B\in\mathcal N'$，两者都在各自楔中对 $b$ 平移光滑。可用正向或负向的单侧光滑紧卷积，故两端真空向量仍稠密。记
$$
       B_s=\tau_{-s}(B),\qquad \psi_s=A B_s\Omega,\quad s>0,
                  \qquad T_d=\sum_y \min(d,l_y).
$$
对正乘子 $Z$ 记 $[Z]_u=\langle u,Z u\rangle$，按型读取。则
$$
       [T_d]_{\psi_s}\le C\left(
              \|A\|^2[T_d]_{B\Omega}+\|B\|^2[T_d]_{A\Omega}\right).
                                                                    \tag{2}
$$
于是 $\sup_s[T_d]_{\psi_s}\to0$ 当 $d\downarrow0$，因为 $T_d\le b$ 且逐点趋零。

先给通用的乘积估计。设 $\Phi:\mathcal N\to\mathcal N$ 是保真空的保幺完全正映射，$V A\Omega=\Phi(A)\Omega$。在 $\mathcal N\odot\mathcal H$ 上用
$$
       \langle C\otimes\xi,D\otimes\eta\rangle_\Phi
                           =\langle \xi,\Phi(C^*D)\eta\rangle
$$
去零空间并完备。$\mathcal N$ 左乘第一因子，$\mathcal N'$ 在第二因子作用，两表示交换且范数不增，分别用完全正性及右端的矩阵与 $\mathcal N'$ 对角作用交换验证。两等距映射
$$
              U(C\Omega)=C\otimes\Omega,\qquad W\xi=1\otimes\xi
$$
满足 $W^*U=V$ 和 $U\Omega=W\Omega$。$U$ 交织第一表示，$W$ 交织第二表示。将 $(U-W) A B_s\Omega$ 在中间插入两表示的乘积作用于 $U\Omega=W\Omega$，由三角不等式，
$$
       \sqrt{[1-\Re V]_{\psi_s}}
          \le \|A\|\sqrt{[1-\Re V]_{B_s\Omega}}
                            +\|B\|\sqrt{[1-\Re V]_{A\Omega}} .       \tag{3}
$$

令 $\phi(t)=\int_0^1 e^{iut}du$，$z_d(l)=d(1-\phi(l/d))$。对 $r>0$，
$$
                   V=\exp\left\{-r\sum_y z_d(l_y)\right\}
$$
实施上述完全正映射。按[计数稿](count.md#细格的独立正时间)先对有限分割各格独立使用强度 $rd$ 的 Poisson 个 $[0,1/d]$ 均匀正时间之和。细化分割，因 $z_d(0)=0$ 且 Lipschitz 常数一致，先保留任意有限个原子，剩余代价不超过其余原子的质量和乘常数。故极限就是所写的 $V$。它与 $b$ 对易。使用
$$
        |z_d(l)|\le C l,\qquad
        c\,d\min(1,l^2/d^2)\le\Re z_d(l)\le C\,d\min(1,l^2/d^2)
$$
在 (3) 两侧取平方，除以 $r$，送 $r\downarrow0$。右侧由 $C b$ 支配，左侧用 Fatou 即够。再对 $d, d/2,d/4,\ldots$ 求和。逐个 $l$ 上这些实部之和与 $\min(d,l)$ 上下可比，得 (2)。

## 每格内的大原子

取递增并分开各点的有限 Borel 分割 $\mathcal P_m$。对每个 $a>0$，记 $R_{m,a}$ 为至少有一格含两枚不同的质量 $\ge a$ 原子的谱投影。则
$$
                   \lim_{m\to\infty}\limsup_{s\to\infty}
                                   \|R_{m,a}\psi_s\|=0.             \tag{4}
$$
这一步不能直接使用[有限占格证明 (4)](occupancy.md#格内分裂)，因为每格都可能含有无穷多枚小原子。

固定小参数 $d>0$。令 $h$ 为正半轴内部的光滑紧支概率密度，$\chi(t)=\int h(r)e^{itr}dr$。对 Borel 集 $U$ 定义
$$
   E_U(A)=\int h(r)\operatorname{Ad}(e^{ir L(U)/d})(A)\,dr ,
      \qquad
   E'_U(B)=\int h(r)\operatorname{Ad}(e^{-ir L(U)/d})(B)\,dr .
$$
这两者在相应代数内范数不增，作用真空给乘子 $\chi(L(U)/d)$ 及共轭。这里 $E_U$ 用的是频率截断，无须为投影。重要的是
$$
       [L(U),E_U(A)]\in\mathcal N,\qquad
       \|[L(U),E_U(A)]\Omega\|=\|L(U)\chi(L(U)/d) A\Omega\| .
$$
确实群参数微分移到 $h$ 上，因支在正半轴内部，导数仍给楔内有界算子。另一端负向同理。各 $E_U$ 彼此交换，带撇的各自也如此。

任将每格 $D$ 拆为两份 $U,V$。先估计
$$
              \sum_D\|\mathbf1_{\{L(U)\ge a,L(V)\ge a\}}
                                                   \psi_s\|^2 .     \tag{5}
$$
上盖需对所有拆法一致。对每格写
$$
 \begin{split}
    A B_s={}&(A-E_D A)\tau_{-s}(B-E'_D B)
                       +A\tau_{-s}(E'_D B)\\
          &+(E_D A)\tau_{-s}(B)-(E_D A)\tau_{-s}(E'_D B).
 \end{split}
$$
首项去掉投影，按[同时相加 (2)](addition.md#乘积态的极限表示)先送 $s$ 到无穷再求极限，代价为
$$
       \sum_D[|1-\chi(L(D)/d)|^2]_{A\Omega}
                            [|1-\chi(L(D)/d)|^2]_{B\Omega}.
$$
固定 $d$，每因子至多 $C d^{-1}[L(D)]$，故和在 $m\to\infty$ 时趋零。这里两份位置边际均为无点质量的有限测度，乘积在相同格的极限就是对角质量。

第二项写 $B_0=E'_D B$，把 $A$ 拆成
$$
           E_U A+E_V A-E_U E_V A+(1-E_U)(1-E_V)A.
$$
对前一项，$A_0=E_U A$，只保留 (5) 中 $L(U)\ge a$ 的投影，由乘积法则，
$$
 \begin{split}
   a\|\mathbf1_{\{L(U)\ge a\}}A_0\tau_{-s}(B_0)\Omega\|
     &\le \|B\|\,\|L(U)\chi(L(U)/d) A\Omega\|\\
     &\quad +\|A\|\,\|L(D)\overline{\chi(L(D)/d)}B\Omega\|.
 \end{split}                                                        \tag{6}
$$
确实对左因子的交换子已是楔内有界算子，可与 $\tau_{-s}(B_0)$ 换序。在另一项使用 $L(U)\le L(D)$ 和与平移对易。若 $A_0=E_U E_V A$，只多一枚模不超过一的乘子。$E_V A$ 用 $V$ 取代 $U$。各条上盖平方后求和，因 $l^2|\chi(l/d)|^2\le C d l$，总费用至多
$$
        C d a^{-2}\big(\|B\|^2[b]_{A\Omega}
                            +\|A\|^2[b]_{B\Omega}\big).
$$
余下的双高项可将 $\tau_{-s}(B_0)$ 移到左侧，故只付
$$
           C\|B\|^2 \sum_D
        \left[\min(1,L(U)/d)^2\min(1,L(V)/d)^2\right]_{A\Omega}.
$$
此和在 $m\to\infty$ 时一致趋零。确实在每个谱点先保留有限个原子。最终它们分居各格，此后每格至少一子格只含未保留的质量，故总和受余下总质量除以 $d$ 上盖。一般上盖为 $b/d$，可用有界于该可积函数的收敛。此论证也可对每一列拆法逐列使用。第三项交换两端角色即可，因 $\tau_{-s}$ 与全部读数交换且将相反代数送入自身。最后一项直接按 $L(D)$ 作 (6)。

合并各项，(5) 在先 $s$ 后 $m$ 的上极限至多 $C_{A,B}d a^{-2}$，其中只有首项的聚簇误差涉及 $s$ 极限，且该项不依赖子格拆法。为读出 (4)，把每格内更细分割的子格分别独立投币决定归 $U$ 还是 $V$。若有两枚不同的质量 $\ge a$ 原子在同格，则在细分充分深后，至少以 $1/2$ 的概率计入 (5)。固定 $m,s$，对投币取平均并用 Fatou，故 $\|R_{m,a}\psi_s\|^2$ 至多 (5) 关于全部拆法的上确界乘二。最后送 $d\downarrow0$，证 (4)。

## 恢复实际质量

先取 $f$ 为简单函数，将它的水平集加入所有分割，记 $f_D$ 为格上值。先设 $F$ 为全轴 Lipschitz 且在零为零。若 $R_{m,a}=0$，则每格至多一枚原子质量不小于 $a$。将它与格内总量比较，所有误差之和满足
$$
       \left|\sum_D f_D F(L(D))-S_{f,F}\right|
             \le 2\|f\|_\infty\operatorname{Lip}(F)\, T_a .
$$
因 $|e^{ix}-e^{iy}|^2\le 2|x-y|$，(2)、(4) 给
$$
     \lim_{m\to\infty}\limsup_{s\to\infty}
       \left\|\left(e^{it\sum_D f_D F(L(D))}-e^{itS_{f,F}}\right)
                                                     \psi_s\right\|=0.
                                                                    \tag{7}
$$
固定分割时，左边的第一酉按相加稿交织到两端格质量相加后再取函数。为严谨，只需在任一固定张量上取格质量的有限表谱分布，$b$ 大端用紧性截去，其余用指数多项式一致逼近和分布弱收敛。两端的可数原子集合几乎必然不交，因为每个固定点无原子。故在张量侧先把两端各自有限个大原子放入不同格，余下总质量任意小，得到 $S_{f,F}$ 的和。在 (7) 中按商范数取极限，得 (1)。

最后，$\sup_{s>0}[b]_{\psi_s}<\infty$ 由乘积的光向平移导数一致上盖，故 $b$ 可一致截到有界段。$f$ 可由简单函数一致逼近。对一般 $F$，由 (2) 可一致忽略 $l_y<\delta$ 的代价，剩余质量段用分段线性函数逼近，近零段仍可保留 $C l$ 上盖，$\delta$ 以上的原子个数至多 $b/\delta$。张量一侧用同一逼近。因所用两端光滑真空向量稠密且酉均有界，得到完整的 (1)。

以上没有控制原子数无穷时随尺度变化的总数，仅控制它们在任意小的质量阈值以下合起来携带多少光向动量。
