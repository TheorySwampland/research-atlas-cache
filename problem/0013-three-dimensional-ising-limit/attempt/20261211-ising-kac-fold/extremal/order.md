# 任意有号边界的一次翻转与局部磁荷的严格次序

固定最近邻临界零场三维自由态。采用 t13s 的[有号图样投影](../../20261211-tangent-uniqueness/higher/signed.md)、[分歧簇局部厚度](../../20261211-tangent-uniqueness/box/sector.md)和其中的全尺度输入。记 $g_r^2=G(0,r e_1)$，$B_r=B_r(o)$ 为最大范数格盒。$\ell(F)$ 为有号图样稿内端泛函，即
$$
            \ell(F)=\lim_{|z|\to\infty}
                     E(F\sigma_z)/G(o,z).
$$
下文的 $E$ 无下标表示原零场期望。

## 相对于任意小的磁化差

设 $F$ 为只读 $B_s$ 的任意实函数，$1\le s\le R/C$。在 $B_R$ 的内边界指定两张逐站有序的任意有号自旋图样，$+$ 表较大者，$-$ 表较小者。内盒中保持全部原键，无外场。写 $\Delta(F)=E_+F-E_-F$，$\Delta m=\Delta(\sigma_o)$。则有固定 $\gamma>0$ 满足
$$
 \boxed{\qquad
       |\Delta(F)-\ell(F)\Delta m|
          \le C (s/R)^\gamma\,\frac{E|F|}{g_s}\,\Delta m .
 \qquad}
 \tag{1}
$$
无须给 $\Delta m$ 任何下界。比[有号图样投影](../../20261211-tangent-uniqueness/higher/signed.md)的绝对误差多出 $\Delta m/g_R$ 因子量级。可允许相同边界上的任意有号固定背景，翻转点也可以被同一背景强烈屏蔽。

只需证明两境在一枚边界站 $b$ 不同，随后逐站相加。取 $t=\lfloor c_0 R\rfloor$，$c_0$ 足够小。核心是
$$
  \left\|\operatorname{Law}_+(\sigma_{B_t})
           -\operatorname{Law}_-(\sigma_{B_t})\right\|_{\rm TV}
                   \le C\,\Delta m/g_t .
 \tag{2}
$$

## 给定外部同号域中的正负符号

按两个边界分别独立抽 $\sigma,\tau$，令 $S=(\sigma-\tau)/2,T=(\sigma+\tau)/2$。分歧站集记为 $D$，一致站集为 $E_0$。两域使用双倍耦合的 FK 实键。边界上 $b$ 是唯一的 $D$ 站，$S_b=1$。其余边界均为 $E_0$ 站，$T$ 的符号给定，可能互异。记 $C_b$ 为沿 $D$ 实键的整图簇。交换这簇上的两份自旋将两边界互换。因而
$$
 \left\|\operatorname{Law}_+(\sigma_{B_t})
           -\operatorname{Law}_-(\sigma_{B_t})\right\|_{\rm TV}
       \le\Pr(C_b\cap B_t\ne\varnothing),\qquad
          \Delta m=2\Pr(o\in C_b).
 \tag{3}
$$

先用 $E_0$ 边界全部指定正号的参照律 $\Pr_0$。把这些外 $E_0$ 端接成同一个点，与外 $D$ 端分开。两种外点的符号可各自固定为正，和自由求和给出相同无号记录。由[分歧簇稿的分区单调性](../../20261211-tangent-uniqueness/box/sector.md)，按 $D$ 站及 $D$ 实键增加、$E_0$ 实键减少的序，$\Pr_0$ 有正关联。保留实键连接资料，判读边界之间的路径时不使用接线。

设 $\mathcal A$ 是没有一条 $E_0$ **实键**路径接通原指定符号互异的两个边界点。原给定任意符号下的无号记录律恰为 $\Pr_0(\cdot\mid\mathcal A)$。确实每个碰边的 $E_0$ 实簇在许可记录上仍有唯一选择的符号，所有内簇的符号数不变，实键闭合时权重与符号无关。事件 $\mathcal A$ 递增。这里没有声称给定 $\mathcal A$ 后仍有正关联。

令 $V$ 为全部碰边的 $E_0$ 实簇之并，$L_0$ 为分歧簇稿 (3) 的充分大常数。由该稿 (2) 的另一域上盖，先取 $c_0$ 充分小使
$$
            \Pr_0(V\cap B_{L_0t}=\varnothing)\ge1/2 .
$$
$V$ 避盒、$C_b$ 命中 $B_t$ 和 $\mathcal A$ 均为递增事件。于是参照律的正关联给
$$
   \Pr(C_b\cap B_t\ne\varnothing,\ V\cap B_{L_0t}=\varnothing)
                \ge \tfrac12\Pr(C_b\cap B_t\ne\varnothing).
 \tag{4}
$$

给出 $V$ 和其中全部实键，这已经确定 $\mathcal A$。余图与分歧簇稿的删 $E_0$ 簇后图相同。跨删域边在余端属 $E_0$ 时权 $e^{-2\beta_c}$，属 $D$ 时权一。把第二副本翻号得到一张零场双层铁磁图，$b$ 的两副本合为一点，固定其正号不改无号记录。若 $V$ 避 $B_{L_0 t}$，内盒中两层均完整且没有层间键。因此由该稿 (3) 后的双层比较，
$$
 \Pr(C_b\cap B_t\ne\varnothing\mid V,\text{所给键})
         \le C\,\Pr(o\in C_b\mid V,\text{所给键})/g_t .
$$
具体说，把 $B_t$ 两层全接为一枚 $D$ 点上盖命中率，再按 GHS 分成两层分别钉正的贡献。每层用该稿 (3) 和任意外图 Harnack。平均并用 (4)、(3) 就得 (2)。

## 由总变差得到有号首项

给定 $\partial B_t$ 后，内侧条件律在两个原边界下相同，也等于原零场给定此界面的内侧条件律。对界面每张图样 $\zeta$，有号投影给
$$
 \left|
  E[F\mid\zeta]-EF-\ell(F)E[\sigma_o\mid\zeta]
 \right|\le C\,\frac{g_t}{g_s}(s/t)^\gamma E|F|.
$$
拿这条一致上界乘以两个界面律的差的总变差。用 (2) 及 $t\asymp R$ 即得 (1)。小 $R$ 可增大前提常数避免。

## 按磁荷排序，允许其它插入任意有号

取 $A,B>0$ 只读 $B_s$。写 $c(A)=g_s \ell(A)/EA$，$c(B)$ 同理。若
$$
                     c(A)-c(B)> C(s/R)^\gamma ,
 \tag{5}
$$
则
$$
                   \zeta\longmapsto
             \frac{E[A\mid \sigma_{\partial B_R}=\zeta]}
                  {E[B\mid \sigma_{\partial B_R}=\zeta]}
 \tag{6}
$$
递增，翻转一枚边界点并且 $\Delta m>0$ 时严格递增。确实，两个归一条件均值分别为 $1+O(g_R/g_s)$，由[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)得到。$|c(A)|,|c(B)|\le C$。将 (1) 代入 (6) 的相邻差，约掉正的归一因子后，分子为
$$
     \frac{\Delta m}{g_s}
         \big[c(A)-c(B)+O((s/R)^\gamma+g_R/g_s)\big].
$$
减小 $\gamma$ 即得断言。可允许非负非零权，由极限传递。

若 $A,B$ 都为实线性磁场的指数权，可在 $\partial B_R$ 及其外加任意实磁场及任意外部铁磁键。以 $B$ 倾斜后的整图仍满足 FKG，$A$ 相对 $B$ 在外部的似然比正比于 (6)，所以 $A$ 对所有外部递增观测的期望都不小于 $B$。可先有限图再取极限。特别地，任意多枚同类替换，若每枚按 (5) 有同向严格余量且其它源均在其缓冲之外，则对全部缓冲外的递增观测，依次替换不花任何依赖插入数的误差。这里外部其它插入允许是任意实磁场，不能据此让外部其它插入成为破坏 FKG 的任意权。

(1) 至 (6) 是同一临界原格的结论，未假设任何两枚切线相同。不同缩放宽度下 $c(A)-c(B)$ 的符号仍需比较。
