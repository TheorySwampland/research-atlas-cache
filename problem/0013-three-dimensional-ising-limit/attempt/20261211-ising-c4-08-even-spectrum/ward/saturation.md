# 有界剖面的二阶速度饱和

使用 [02 的热核](../../20261211-ising-c4-02-entropy/heat.md)、[二重对易子 (1)–(3)](../../20261211-ising-c4-02-entropy/metric.md) 及本目录的[增广网](algebra.md)、[有界测度](measure.md)。这些均取为候选输入。以下得
$$
  \boxed{\quad R_g=0,\qquad
    D_g=G_{(g')^2},\qquad
    \tfrac12[H_g,[a,H_g]]=\tfrac12 H_{(g')^2}
                \quad(g\in C_b^\infty(\mathbb R),\ g\text{ 实}).\quad} \tag{1}
$$
二重对易子按型，先在 $b$ 紧带读。此证明不要求 $R_g$ 保持任何法向能量域，也不使用 $h=\kappa$、严格偶投影指数或两光线色散。关键是把[两生成元的向内包含](semigroup.md)用于**有界测度的二阶矩**。

## 一枚薄条带

记 $\mathcal N=\mathcal M(W)$，$p_z(y)=(y-z)^2$，并在共同谱演算中写
$$
 Q_z=b((Y-z)^2+h),\qquad
 Q_z^*=b((Y-z)^2+\kappa),\qquad T=Q_z-Q_z^*=b(h-\kappa).
$$
这里上标星只标明矩算子，均为自伴。$\ker b$ 上取零。$Q_z^*$ 是 $H_{p_z\chi_j(\cdot-z)}$ 的单调极限，其中 $\chi_j$ 为光滑紧支截断，取值在 $[0,1]$，在 $[-j,j]$ 为一，递增至一。按[测度 (1)–(2)](measure.md) 的零一阶矩得到所示 $Q_z^*$。故对 $c\ge0$，
$$
              \operatorname{Ad}e^{icQ_z^*}\mathcal N\subset\mathcal N .
$$
更强的是任意固定 $c>0$ 有
$$
            \boxed{\quad
           \bigvee_{z\in\mathbb R}\operatorname{Ad}e^{icQ_z^*}
                                   \mathcal N=\mathcal N .\quad}    \tag{2}
$$

证明 (2)。写 $S_c=\{-1/(2c)<u<0,\ v>0\}$。由内菱形生成，
$$
       \mathcal M(S_c)=\bigvee_z\mathcal M(W_{cp_z})
                    =\bigvee_z\operatorname{Ad}e^{icQ_z}\mathcal N .
$$
确实，任一紧含菱形的下顶可向过去微移至仍在 $S_c$ 的 $(u_0,v_0,y_0)$。取 $z=y_0$，该点落在 $W_{cp_z}$，其未来仍在 $u<0$ 的部分也落在其中。反向包含显然。

另一方面，[02 的条带 (1)](../../20261211-ising-c4-02-entropy/review/slab.md) 给 $\mathcal M(S_c)=\operatorname{Ad}e^{icT}\mathcal N$。简述所用特例。$W_{c(p_0-p_0\chi_j)}$ 递增耗尽 $S_c$，因为横向无穷处的曲率为 $c$，而紧含 $S_c$ 的菱形与该曲率的限制留正余量，中间有限横轴最终剖面为零。由[抛物线的代数共轭](algebra.md#与抛物线强对易)，这些代数恰为 $\mathcal N$ 被 $e^{ic(Q_0-H_{p_0\chi_j})}$ 的共轭，酉及其伴随强趋 $e^{icT}$ 及其伴随。递增的共轭代数的并生成即极限酉的共轭代数，两个包含分别取正、逆共轭的强极限。在两份 $\mathcal M(S_c)$ 公式中消去共同的 $e^{icT}$ 即得 (2)。这里未判定条带本身是否生成整个楔。

## 支配刚性

一般地，设 $R\ge0$ 与每个 $Q_z^*$ 强对易，$\operatorname{Ad}e^{itR}\mathcal N\subset\mathcal N$ 对 $t\ge0$ 成立，且有 $R\le C b\kappa$。取 $C>0$。则对每个 $z$，
$$
                 0\le R\le C Q_z^* .
$$
[两生成元引理 (1)](semigroup.md) 取 $P=C Q_z^*$，得 $P-R$ 的正向酉群也向内。故对 $t>0$，
$$
       \operatorname{Ad}e^{it C Q_z^*}\mathcal N
          \subset \operatorname{Ad}e^{itR}\mathcal N
          \subset\mathcal N .
$$
取全部 $z$ 的并，按 (2) 得两包含均撑到整个 $\mathcal N$，亦即 $e^{itR}$ 对楔作自同构。若又 $R\Omega=0$ 且 $e^{isB} R e^{-isB}=e^s R$，则 $R=0$。事实上保真空自同构的实现与模群交换，而模群是推进，故 $e^{itR}=e^{it e^s R}$，令 $s\to-\infty$ 即证。

## 应用于二重对易子

按 02 的记号 $\mathsf L=2ba=k^2+M^2$，$H_g=bG_g$，
$$
   D_g=\tfrac12[G_g,[\mathsf L,G_g]],\qquad
   R_g=b(G_{(g')^2}-D_g).
$$
[02 的式 (3)](../../20261211-ising-c4-02-entropy/metric.md) 给正向楔包含、推进权一与
$$
             0\le R_g\le b\|g'\|_\infty^2,\qquad
             R_g\le b\|g''\|_\infty^2\kappa .
$$
第一上盖保证消灭真空。$R_g$ 与所有 $H_f$ 强对易，因此也与由单调极限得到的每个 $Q_z^*$ 强对易。上节适用，得 $R_g=0$。用 $a=\mathsf L/(2b)$ 代回即是 (1)。$b=0$ 处为零，$b>0$ 拆去公共因子得内部等式。对实有界光滑 $f,g$ 极化，由 $H_f,H_g$ 强对易还得
$$
                     [H_f,[a,H_g]]=H_{f'g'}                         \tag{3}
$$
在同一紧带及法向半阶型域成立。混合两项相等可直接在该域展开，因为 $G_f,G_g$ 均保持 $\operatorname{Dom}\sqrt{\mathsf L}$。

**范围。** (1) 通过向内共轭的解析延拓排除了 [02 窄条稿](../../20261211-ising-c4-02-entropy/audit/strip.md) 所对应的非零正差，未用一般接触项守恒来排除 $\delta'(u)$，也未由二阶式自动主张一阶对易子本质自伴。若在单切线或另外的平均方式使用，需先在相同的网和 Hilbert 空间接入上述有界剖面输入。
