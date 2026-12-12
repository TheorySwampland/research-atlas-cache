# 正窗余弦锥的多点插入

沿用[首根余弦稠密稿](span.md)的全部输入及 [09 端正窗内积](../../20261211-ising-c4-09/cosine/cone.md)。以下为候选推导。把数枚辅助正窗同时调到各自第一枚根附近，得到一组中心化磁多项式在闭非负锥内。应用见[归一响应](mixed.md)。无需尺度律。

## 锥内读数

$D$ 是有界开集，$X$ 是任意实际切线。$M(f)=E\exp(i X(f))$。记 $\mathcal P$ 为 $D$ 中所有使 $M(uf)>0$ 对 $0\le u\le1$ 成立的非负光滑紧支窗，包括零窗。记 $\mathcal C$ 为 $D$ 内非负窗首根上余弦读数的闭非负锥，取局部二次闭包。由[首根余弦稿](span.md)末节，$\mathcal C$ 也由 $\mathcal P$ 中的中心化余弦生成。写 $[W]_0=W-EW$。

取 $f\in\mathcal P$，取两两不交且避开 $f$ 支撑的紧集 $K_1,\ldots,K_m\Subset D$。$g_j$ 为各自支在 $K_j$ 的非负光滑概率窗。给正常数 $c_j$，要求对任意 $z_j\in K_j$ 和任意子集 $I\subseteq\{1,\ldots,m\}$ 有
$$
        P_I(z)=E\left[e^{iX(f)}
                      \prod_{j\in I}(c_j+iX(z_j))\right]\ge0 .      \tag{1}
$$
分离磁点取[首根分离稿 (2)](zero.md)中的外配对含义。翻号对称保证上式实。则
$$
        \boxed{\quad
       \left[\Re\left(e^{iX(f)}\prod_{j=1}^m
                           (c_j+iX(g_j))\right)\right]_0
                                         \in\mathcal C .\quad}     \tag{2}
$$
反过来，这些读数的闭非负锥就是 $\mathcal C$，允许 $m=0$ 时只需取 $e^{iX(f)}$ 的实部。对固定构形的分离紧集，只要各 $c_j$ 充分大，(1) 自动满足。式 (1) 不要求 $X(z_j)$ 逐点存在。

## 构造

先设 (1) 全严格。由分离点代表与紧性各式有一致正余量。取与[首根余弦稿](span.md)相同的非负小窗 $w$、宽度 $\ell\downarrow0$ 的子列和记号
$$
 b_\ell=g_X(\ell),\quad W_{\ell,z}=X(w_{\ell,z})/b_\ell,\quad
 m_\ell(t)=E e^{it W_{\ell,z}},\quad
 a_\ell(t)=\mathcal L_{Y_\ell}(\sin(t Y_\ell(w))).
$$
$Y_\ell$ 为小窗单位的切线，沿此列趋于 $Y$。令 $t_*$ 为 $E e^{itY(w)}$ 的第一正根，单纯且导数负。记 $a=\lim_\ell a_\ell(t_*)>0$，由[远端 Rayleigh](../zero/remote.md)。选择 $t_{\ell,j}\to t_*$ 满足
$$
                     m_\ell(t_{\ell,j})=a c_j/b_\ell.              \tag{3}
$$
由首根附近一致负导数及 $b_\ell\to\infty$ 可行。它们均在各自首根之前。

对任何 $z_j\in K_j$，合并窗
$$
                 v=f+\sum_j t_{\ell,j} w_{\ell,z_j}/b_\ell
$$
在充分小 $\ell$ 时属于 $\mathcal P$，且门槛一致。验证时可反设沿所取列存在 $M(u v)\le0$，$0\le u\le1$，允许 $u,z_j$ 都随列变化，取子列使它们各自收敛。

为此在每个辅助窗外取一圈与其它支撑及其它圈均有固定正距的开壳。给定各辅助小球共同外部，内部独立，条件均值只读各自外薄壳。由[首根分离稿 (2)](zero.md)的局部投影证明，条件到各自外部后，
$$
   e^{iu t_{\ell,j} W_{\ell,z_j}}
      \ \longmapsto\
       m_\ell(u t_{\ell,j})+
       \frac{i a_\ell(u t_{\ell,j})}{b_\ell}X(z_j)
                                       +o(b_\ell^{-1}) .           \tag{4}
$$
右边磁点指固定外壳代表。误差可取上确界，因为[有号投影](../../20261211-tangent-uniqueness/higher/signed.md)对外测试只付一次矩。等价地可先保留一枚半径 $\ell$ 的概率磁窗代替点，再于分离配对取极限。所有固定壳中相关代表有一致上盖，位置变化时取同一相对几何即可。

若 $(1-u)b_\ell\to\infty$，则每一枚 $b_\ell m_\ell(u t_{\ell,j})\to\infty$，由根前固定紧段的正下界及根附近的负导数。故各因子除以自身 $m_\ell$ 后趋一，剩下 $M(uf)$ 有统一正下界，矛盾。

若 $(1-u)b_\ell\to d<\infty$，把每一个因子乘以 $b_\ell/a$。由 (3)–(4)，合并特征函数乘 $(b_\ell/a)^m$ 后趋于
$$
       E\left[e^{iX(f)}\prod_j(c_j+d'+iX(z_j^*))\right]
                    =\sum_I (d')^{m-|I|} P_I(z^*)>0 ,
   \qquad  d'=-d\,t_* m_*'(t_*)/a\ge0 ,
$$
其中 $m_*(t)=E e^{itY(w)}$，$z^*$ 是位置极限。最后用分离配对连续性。仍得矛盾。这证明了合并后的整段正性。

## 将中心平均并取二次闭包

对每一槽分别用[首根余弦稿 (2)–(4)](span.md)。由 (3)，
$$
          \frac{b_\ell}{a}\int g_j(z)e^{i t_{\ell,j}W_{\ell,z}}\,dz
                          \longrightarrow c_j+iX(g_j)
                                             \quad\text{于 }L^2 .
$$
各槽支撑落在互离的固定开邻域内，故它们之积也在二次范数中收敛。具体地，用[端表比较](../../20261211-tangent-uniqueness/box/posterior.md)给各槽二次矩相乘的上界，再逐因子望远镜。固定形状需要时先用有限个小盒的覆盖作端表比较。也可在最初把各 $g_j$ 正分割到小盒，再按多线性合并。乘上 $e^{iX(f)}$ 不增加误差。左边乘积的实部中心化后是合并余弦中心化的非负积分，在锥中，有限和逼近按平移连续性即可。故有 (2)。

最后若 (1) 只给非负，令全部 $c_j$ 增加同一个 $\epsilon>0$。每项 $P_I$ 的展开含严格正的 $\epsilon^{|I|}M(f)$，其余非负。使用严格版再送 $\epsilon\downarrow0$ 即可。全篇没有在同一球内强取单枚点源的二次极限。
