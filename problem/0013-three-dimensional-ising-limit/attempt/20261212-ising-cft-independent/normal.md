# 临界局部代数上的正规性

采用[撤去小片温变 (1)–(2)](gap.md)及其输入。另用 t13v [实时间网与零面代数 (5)](../20261211-ising-kac-fold/modular/wedge.md)和[片迹纤维 (3)](../20261211-ising-kac-fold/modular/split.md)的候选结论。取正时间有限分段热表 $b$，$|b|\le B$，空间和时间支撑可随表变大；每份表本身紧支。以 $\omega_b^{\rm vec}$ 表示[小片稿](gap.md)的正单位向量 $\Psi_b$ 所给的态。则对任一固定有界临界局部代数 $\mathcal B_r$，
$$
  \boxed{\quad
   0\le A_i\le1,\quad A_i\downarrow0\text{ 于 }\mathcal B_r
       \quad\Longrightarrow\quad
                \sup_b\omega_b^{\rm vec}(A_i)\longrightarrow0 .
           \quad}
 \tag{1}
$$
特别是所有弱星聚点的限制均正规。这里局部代数包含不与平面磁乘法对易的算子。平面概率律本身的绝对连续性还不足以给 (1)。

## 纤维与条件资料

在时间零平面取同心开正方形 $U\Subset V$，$U$ 内可容下半径略大于 $r$ 的圆盘。记 $u,e,c$ 为 $U,V\setminus\bar U,V^c$ 中的全部磁迹资料，零测边线可忽略。使用可数生成的标准 Borel 版本。写
$$
           \nu_e(du)=\pi(du\mid e),\qquad
           p(u,e,c)=d\pi(du\mid e,c)/d\nu_e .
$$
由[片迹稿的条件比较](../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)，$p$ 与倒数有界。把平面向量乘以 $\sqrt p$ 后，$\mathcal H$ 成为 $\int^\oplus L^2(\nu_e)\,\pi(de,dc)$，且 $\mathcal B_r$ 中的算子逐纤维作用为 $A_e$，**不读 $c$**。这是所引楔稿及片迹纤维计算的单内区版本。具体地，临界菱形代数包含于略大圆盘内的磁乘法和重采样投影生成代数。重采样时，给定块外后条件密度中的 $p$ 恰被这次平方根变换约掉，剩下的是由 $\nu_e$ 计算的投影。因而可在更大的正规表示代数 $\int^\oplus\mathcal L(L^2(\nu_e))\,\pi(de)$ 中证明 (1)。

由[小片 (1)](gap.md)，只须对每个固定 $\eta>0$ 处理在 $D\times(0,\eta)$ 完全撤去温变的表，其中 $D$ 取为严格包含 $\bar V$ 的较大正方形。最后 $\eta\downarrow0$，态的范数差至多两倍向量差。由该稿 (2) 又只需处理平面上的非负单位向量 $\xi$，使 $\mu=\xi^2\pi$ 是原欧氏临界律乘某份**任意有界正密度**后的平面边际，密度只读离 $\bar V\times\{0\}$ 及下述辅助表面有固定正距的外区。密度本身的上界不用一致，归一化包含在密度内。

在厚度 $<\eta$ 的零面邻域取一枚闭长方体，正方形底面严格介于 $U,V$ 之间，时间零在其中部。记 $Y$ 为其整个表面上的磁迹。以下条件资料均在原临界律 $\mathbb P$ 中定义。给定 $Y$ 后，内外条件独立。此处使用[锐面分隔 (1)](../20261211-tangent-uniqueness/fk/sharp.md)的坐标长方体版本，延伸见 t13v [长方体分隔](../20261211-ising-kac-fold/single.md#分隔和密度)。所有比例只在固定 $\eta$ 下使用。各片迹可从相应一侧逼近。将 $e$ 沿长方体的截线分为内外两部后再给定它们，条件独立仍成立。因此对上述外部倾斜，$u$ 给定 $(e,c,Y)$ 的律与原来给定 $(e,Y)$ 的律相同。这里 $\mu$ 亦指相应全场倾斜律。

还有两项关键事实，常数可依赖 $\eta$。
$$
    \frac{d\mu(e,Y)}{d\mathbb P(e,Y)}\le C_\eta,\qquad
       k(u,e,Y)=\frac{d\mathbb P(du\mid e,Y)}{d\nu_e}
                            \ \le C_\eta .
 \tag{2}
$$
前者是固定正距下的相对密度比较，将紧区切成有限片，对外部正密度积分。后者是给出平面片迹 $e$ 后，$u$ 与正距表面 $Y$ 的条件密度上盖。两者可用[条件分片估计](../20261211-ising-kac-fold/modular/split.md)及 t16v [片迹比较](../20261211-tangent-uniqueness/fk/subplane.md)；$Y$ 先按附近体窗逼近，与 $e$ 的交线无面面积，不额外条件化。逼近用一切正乘积柱函数再作单调类扩张。此处比较代价可在 $\eta\downarrow0$ 时很大，故必须按上述次序取极限。

## 有限维逼近

在纤维中写 $h_{e,c}=\sqrt{d\mu(du\mid e,c)/d\nu_e}$。$\xi$ 非负，故变换后实际向量是 $h_{e,c}$ 乘 $\sqrt{d\mu(e,c)/d\pi(e,c)}$。于是
$$
   \langle\xi,A\xi\rangle=
        \int\mu(de,dc)\langle h_{e,c},A_e h_{e,c}\rangle,\quad
    h_{e,c}^2=\int k(u,e,Y)\,\mu(dY\mid e,c),\quad
    \|h_{e,c}\|_2=1 .
 \tag{3}
$$
取一列固定的递增有限分划 $\mathcal P_m$ 生成 $u$ 的资料。记 $P_m^e$ 为 $L^2(\nu_e)$ 中在该分划上作条件期望的投影。把 $k$ 在 $u$ 变量替换为 $P_m^e k$，依 $\mathbb P(de,dY)\nu_e(du)$ 的一次误差 $\delta_m\to0$，由鞅收敛。由 (2)–(3) 和 $\lvert\sqrt v-\sqrt w\rvert^2\le|v-w|$，
$$
       \int\|(1-P_m^e)h_{e,c}\|_2^2\,\mu(de,dc)
                            \le C_\eta\delta_m .
$$
事实上用 $\sqrt{P_m^e h_{e,c}^2}$ 作近似即可。故对 $0\le A\le1$，
$$
       \langle\xi,A\xi\rangle
          \le 2\sqrt{C_\eta\delta_m}
           + C_\eta\int\operatorname{Tr}(P_m^e A_e P_m^e)\,\pi(de).
$$
末项为固定有限的正规泛函，因每片纤维秩至多为分划数。先对任意递降网用此项，再令 $m$ 增大，最后恢复所撤薄层。得 (1)。同一论证适用于半径略大的临界菱形，故也可用于[有限传播 (1)](causal.md)中的右极限代数。
