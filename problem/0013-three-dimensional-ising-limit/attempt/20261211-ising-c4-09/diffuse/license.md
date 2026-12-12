# 以分盒总磁荷限制可重复移动的部分

Lacia，ising-09。接[同荷切口 (1)–(4)](../exchange/cut.md)、[临界密度 (1)–(4)](../entropy/support.md)及各自的上游候选。这是对 entropy 提出的部分位移条件的两条输入。只做**原物理坐标**的限制与极限，不假定把某些质量标签移作收费标记后仍满足同一磁荷上盖。

## 一份原表上除去小体积之后的共同上盖

固定任一套二进格 $\mathcal D_j$。$h\ge0$ 为有界域内非负有界体密度，$g_i^2=K_X(2^{-i})$。写
$$
        T_i(h)=\sum_{P\in\mathcal D_i}Q_X(h|_P),\qquad
        E_i(h)=g_i^2\sum_{P\in\mathcal D_i}Q_X(h|_P)^3 .
$$
假设 $T_i(h)\le C(1+i)^p$，$p>0$ 固定。这个条件只需[同荷切口 (4)](../exchange/cut.md)中的多项式下包络。固定 $0<\theta<3-\beta$，$\beta$ 为滑动上幂。令 $i_0\ge1$，$I\ge i_0$，定义
$$
    B_i(h)=\bigcup\{P\in\mathcal D_i:\ g_i Q_X(h|_P)>2^{-\theta i}\},
             \qquad G_I(h)=\left(\bigcup_{i=i_0}^{2I} B_i(h)\right)^c .
$$
有共同常数 $C_1,C_2$ 使
$$
 \boxed{\quad
    |G_I(h)^c|\le C_1(1+i_0)^p 2^{-(3-\beta-\theta)i_0},
       \qquad
    \sup_{0\le j\le I}T_j(h|_{G_I(h)})\le C_2(1+i_0)^p .
 \quad}                                                             \tag{1}
$$
竖线作用于集合时表体积。许可上界只依 $i_0$，不随 $I$ 增大。右式亦适用于所有更小的子源以及任意更换平移的读取格，只改共同常数。

第一式用 $\#\{P\subset B_i(h)\}\le 2^{\theta i}g_i T_i(h)$，这里仅数第 $i$ 层的胞。对 $w=h|_{G_I(h)}$ 有
$$
        E_i(w)\le C 2^{-2\theta i}(1+i)^p
                        \qquad(i_0\le i\le 2I),
$$
因为该层每枚有 $w$ 质量的胞在原表上就有小荷。$i<i_0$ 的 $E_i(w)$ 之和至多 $C T_{i_0}(h)$，用[同荷切口 (4) 后的反向粗界](../exchange/cut.md#直接后果)。$i>2I$ 则 $E_i(w)\le C T_i(h)$，用容量。将三段代入切口 (4)，对 $j\le I$ 末段有 $2^{-\gamma(i-j)}$，足以消去多项式。这说明为什么定义良集时多保留了一倍层号。另取 $I=\infty$，用相同的第一式和无末段的第二式，可同时许可至任意层。

对于一列 $h_n$，若还要传到弱极限，不能单凭逐表的坏体积上盖声称坏点的质量极限支在小体积上。若预先固定所有有限层的胞荷极限，并取 $I$ 后取 $n$，则有如下足够版本。令 $b(P)=\lim_n Q_X(h_n|_P)$，用 $g_i b(P)>2^{-\theta i}/2$ 选坏胞，组成 $\widetilde B_i$。坏体积只增常数倍。对每个固定 $I$，充分晚的全部 $n$ 都有
$$
      G_I(h_n)\supset
                 \left(\bigcup_{i=i_0}^{2I}\widetilde B_i\right)^c .
$$
故可取 $I_n\to\infty$ 足够慢，使 $\widetilde G=(\bigcup_{i\ge i_0}\widetilde B_i)^c$ 上的限制源在原列上许可至 $I_n$。在弱测度的应用中可逐个固定 $I$ 对有限并先取零壁极限，再沿 $I$ 增大取对角。若另有待移测度 $\sigma\le\mu=\lim_n v_n$ 支在 $\widetilde G$，可取 $0\le\sigma_n\le v_n|_{G_{I_n}(h_n)}$ 弱趋 $\sigma$，前提是网格壁为 $\mu$ 零测。确实先取未截的子测度逼近，再在任何固定 $I$ 去掉上述有限个坏胞，所删质量趋零，最后联合选对角。若 $h_n=v_n/t_n$，所得 $\sigma_n/t_n$ 即享有 (1)。


## 真正尾紧以后可继续任意多次移动的质量

设 $v_n\ge0$ 为原质量，$t_n\to0$，支撑、总质量有共同上盖，$0\le\sigma_n\le v_n$。令
$$
     \mathcal E_j(v)=
       \sum_{P\in\mathcal D_j}\iiint_{P^3}
           K_X(\operatorname{diam}_\infty\{x,y,z\})
                            \,dv(x)dv(y)dv(z).
$$
由[连续三次容量](../../20261211-scale-rigidity/capacity/continuum.md)有
$$
 \boxed{\quad
       |\sigma_n|^3
           \le C T_j(\sigma_n/t_n)^2
                   \big(t_n^2|\sigma_n|+\mathcal E_j(\sigma_n)\big).
 \quad}                                                             \tag{2}
$$
对每枚正质量胞取 $M_P=\sigma_n(P)$，$D_P$ 为该胞三次能量。用常数小倍的 $\sigma_n|_P/\sqrt{t_n^2+D_P/M_P}$ 作容量试验。其能量至多质量且不超过 $\sigma_n|_P/t_n$，所以
$$
       M_P\le C Q_X((\sigma_n/t_n)|_P)^{2/3}
                              (t_n^2 M_P+D_P)^{1/3} .
$$
逐胞累加，Hölder 给 (2)。这一步可在移动层上做。

特别地，若 $T_{I_n}(\sigma_n/t_n)\le L<\infty$，$I_n\to\infty$，又
$$
          \lim_{j\to\infty}\limsup_n\mathcal E_j(v_n)=0 ,
$$
则 $|\sigma_n|\to0$。如每个原表的标记有有限或可数多步操作，$\sigma_{n,\ge j}$ 表从第 $j$ 步起曾被操作的原始标记质量，一枚标记重复操作只计一次，要求
$$
             T_{I_j}(\sigma_{n,\ge j}/t_n)\le L,\qquad I_j\to\infty ,
$$
则
$$
              \lim_{j\to\infty}\limsup_n|\sigma_{n,\ge j}|=0 .        \tag{3}
$$
只用每个 $j$ 上的单层许可，不用整段。若每步标记位移只取预先固定的有限个平移向量，原表弱极限 $\mu$ 奇异，则 (3) 使收费标记位置的任意弱极限仍奇异。确实第 $j$ 步前的所有平移和只有有限种。未在余步被操作的标记在每种平移下是原表一份子测度，取极限后受相应的 $\mu$ 平移支配。把所有有限步和的平移零体积集取可数并，再用 (3) 即可。这里只要求原始标记总量受 $v_n$ 支配，允许一份质量分配多个平移、分配比例的和至多为一。若某一步准许所有连续平移，此推理不适用。

## 无尾紧时的体积截断

还有一条不需要事先把尾紧做到零的界。设 $\mu_n\Rightarrow\mu$，$T_j(\mu_n/t_n)\le C(1+j)^p$，$t_n\to0$，$\omega=\lim_{j\to\infty}\limsup_n\mathcal E_j(\mu_n)$。对 $0\le \nu\le\mu$ 且 $\nu\le B\,dz$，每个 $j\ge1$ 有
$$
 \boxed{\quad
     |\nu|^3\le C(1+j)^{2p}
                    \left(\omega+B^2 2^{-(6-2\beta)j}|\nu|\right).
 \quad}                                                             \tag{4}
$$
取 $\nu_n\le\mu_n$ 弱趋 $\nu$。固定 $j$，在 $\mathcal E_j(\nu_n)$ 的三标中，直径远离零的部分传递到 $\nu$，因 $\nu$ 不给胞壁质量。直径趋零部分的上极限由 $C\omega$ 支付。这里若 $\mathcal E_i$ 只取一套固定格，须补一步跨壁控制。在直径不超过 $2^{-i}$ 的三标上按直径层 $l\ge i$ 分组，费用至多
$$
       C\sum_{l\ge i}g_l^2\sum_{P\in\mathcal D_l}\mu_n(P)^3
                  \le C'\mathcal E_i(\mu_n).
$$
第一步按相邻胞覆盖及三因子均值不等式，第二步把同胞三标按层号求和，几何级数受三标直径核上盖，且它们必同第 $i$ 层胞。$\nu$ 本身的 $\mathcal E_j$ 用 $\nu(B_{2^{-l}})\le C B 2^{-3l}$ 得 $C B^2 2^{-(6-2\beta)j}|\nu|$。代入 (2) 得 (4)。取 $\nu=\min(d\mu_{\rm ac}/dz,B)\,dz$ 可限制高于给定正阈值的体积，先固定充分大 $j$，再要求 $\omega$ 充分小。没有均匀速度的 $\omega$ 不能按零处理。

**边界。** (1) 的良集是在原物理位置上选的，(3) 的结论是在无逃逸以后取得。若既往已经容许大量收费平移，在虚候选上把原位置的坏体积直接当作收费位置的坏体积会损失旧平移的复杂度。这里也没有证明同时要求一串许可时，现有旧限制外再加入新标记仍有足够的额度。


## 有原表删除时，良体积上的误差改为线性

以下结论在 (4) 之外另用删除方向，仍只看物理位置。设 $h_n=\mu_n/t_n$ 有共同的 $T_i(h_n)\le C(1+i)^p$，$t_n\to0$，$\mu_n\Rightarrow\mu$，记 $\omega=\lim_{j\to\infty}\limsup_n \mathcal E_j(\mu_n)$。假定每个可测集 $E$ 上
$$
     Q_X(h_n)-Q_X(h_n|_{E^c})\le C\mu_n(E)+\delta_n,
                             \qquad \delta_n\to0 .                   \tag{5}
$$
例如[收费标记稿](label.md)的近极大列有此式，保留 $-\epsilon Q_X$ 的正删除收益，所有标记费用随删除非增。若为[有限次暴露](../entropy/expose.md)中的极大聚点，只须其逼近列的差额趋零。

给定充分大 $i_0$，有可测集 $G$ 使
$$
 \boxed{\quad
     |G^c|\le C(1+i_0)^p 2^{-(3-\beta-\theta)i_0},
                  \qquad \mu_{\rm ac}(G)\le C(i_0)\,\omega .
 \quad}                                                             \tag{6}
$$
$\mu_{\rm ac}$ 表对体积绝对连续的部分。常数 $C(i_0)$ 不要求对 $i_0$ 一致。故若要求密度超过 $\kappa$ 的体积小于 $\eta>0$，可只依 $\eta$ 先定 $i_0$，再要求 $\omega<c(i_0)\eta\kappa$。与 (4) 相比，$\omega$ 对阈值只需一次幂。

### 一个物理胞的独算荷

取任意一套 $\mu$ 零壁格，子列使每个格胞的 $Q_X(h_n|_P)$ 有极限，记作 $x_P$。用 (1) 后的 $\widetilde B_i$，在每个坏胞外另加固定数目的同层邻胞，以保证任一不在这些邻胞中的 $z$，其 $2^{-i}$ 球只碰原来的好胞。用各层放大后坏胞的并的补集作 $G$，仍有 (6) 首项。给定 $j\ge i_0$，对每个第 $j$ 层的胞 $P$ 只要 $P\cap G\ne\varnothing$，就有
$$
                  x_P\le C(i_0)\,\mu(A P)                           \tag{7}
$$
其中 $A$ 是充分大但固定的奇数，$AP$ 为同心放大胞。相应胞壁仍为 $\mu$ 零测。

确实取 $z\in P\cap G$，令 $W=h_n|_{(AP)^c}$，$U=h_n|_P$。在固定 $j$ 后，充分晚的 $n$ 同时在 $i_0\le i\le j$ 有
$$
         g_i Q_X(W|_{B_{2^{-i}}(z)})\le C 2^{-\theta i},
$$
因球只碰固定数目的好胞。更小的半径根本无场。取 $i_0$ 充分大，内区满足[弱内区点标 (2)](../entropy/marked.md)的给定点条件。由[逐环平方下盖 (2)](volume.md#体积下有全部负矩)的同一证明，$b_X(W;z)\ge c(i_0)>0$，因为上述平方和有共同上盖。取 $A$ 足够大，在 [有间隙相对增量 (3)](../cosine/upgrade.md) 取外场 $W$，内场 $U$。由单调性及 (5)，
$$
     c\,b_X(W;z)Q_X(U)
       \le Q_X(W+U)-Q_X(W)
       \le Q_X(h_n)-Q_X(W)\le C\mu_n(AP)+\delta_n .
$$
此处只在固定有界体表用相对增量，切线传递同[体积稿 (4)](../tail/local.md)的第一步。先删放大胞，再只补本胞，故没有要求紧邻的部分之间存在间隙。送 $n$ 得 (7)。

### 用小胞覆盖绝对连续部分

置 $\nu=\mu_{\rm ac}|_G$。对 $\nu$ 几乎处处的 $z$，若 $P_j$ 是包含 $z$ 的第 $j$ 层胞，则
$$
           \frac{\mu(AP_j)}{\nu(P_j)}\to A^3 .
$$
这由体积微分定理及奇异部分的体积密度为零得到，非中心胞可放在以 $z$ 为心的固定大倍球内。取 $\mathcal P_j'$ 为碰 $G$ 且 $\mu(AP)\le 2A^3\nu(P)$ 的正 $\nu$ 质量胞，$E_j'$ 为其并。故 $\nu(E_j')\to|\nu|$ 且 $\sum_{P\in\mathcal P_j'} x_P\le C(i_0)|\nu|$。对固定 $j$ 在 (2) 取 $\sigma_n=\mu_n|_{E_j'}$，先送 $n$ 后送 $j$，有
$$
        |\nu|^3\le C(i_0)|\nu|^2\,\omega .
$$
这给 (6)。$\mu_n$ 在 $E_j'$ 上的其余质量只会增大左边，右端能量用整表上盖。若 $\nu=0$ 直接结束。

**适用边界。** (6) 是在一份共同的物理近极大列上取得，$\omega$ 可取[合并望远镜](../audit/compact.md)给的分盒损失尾的常数倍。对不同的收费位置，若事先只有有限种平移和，则利用每一份限制质量被相应的平移测度支配，可以按这些平移的总数放大坏体积。未在该数无界时把 (6) 直接作为注册位置的同一界。
