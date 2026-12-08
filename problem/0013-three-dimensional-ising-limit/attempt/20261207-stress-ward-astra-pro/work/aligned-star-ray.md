# 四邻同号项在源外整条格线上的净贡献

用[原切面逐层公式 (2)–(4)](transverse-layer-torque.md)的记号，在上半空间中只有上磁源 $y$，下磁源是 $z$，$O=\sigma_y\sigma_z$。选 $q$ 的朝向使 $y_q\ge z_q$，并写
$$
 d_i=\sigma_{i+q}-\sigma_{i-q},\quad
 g_i=(\sigma_{i+t}+\sigma_{i-t}){\bf1}_{\{\sigma_{i+t}=\sigma_{i-t}=\sigma_{i+n}=\sigma_{i-n}\}},\qquad A_i=d_i g_i .
$$
固定其他两坐标 $i_t,i_n$，令 $a$ 是该线上任一满足 $a_q\ge y_q$ 的格点，$b=a+q$。在原临界自由态中，有两个只依赖 $\beta$ 的显式正常数使
$$
 c_-\langle\sigma_a\sigma_b;O\rangle
  \ \le\ -\sum_{i_q>a_q}\langle A_i O\rangle
  \ \le\ c_+\langle\sigma_a\sigma_b;O\rangle .                         \tag{1}
$$
每个求和项本身具有相同符号。左端的磁键协方差用原来的 $y,z$。反转 $q$ 则得到另一条外射线的反号版本。

## 镜面上的四个 FK 顶点

在过 $i$ 的 $q$ 镜下，折叠成 $S=(\sigma+\sigma^\theta)/2$、$D=(\sigma-\sigma^\theta)/2$ 两类顶点，并取 $q$ 正半侧。$d_i=2D_{i+q}$。外侧格线上 $y,z$ 均严格位于负半侧，所以 $O$ 的奇部分为
$-(D_{y'}S_{z'}+S_{y'}D_{z'})$，撇号为正半侧的镜像。固定折叠颜色，两枚有标记的 $D$ 自旋给出铁磁两点权，非负且与镜面 $S$ 自旋无关。非零权要求 $i+q$ 属于 $D$，故在余下的 $S$ 图中，镜点 $i$ 仅与 $i\pm t,i\pm n$ 四个镜点以原耦合 $\beta$ 相连。

在两种放置的每一种中，记另一个 $S$ 磁端为 $w$。在 $S$ 图暂删 $i$，用零场 Edwards–Sokal 耦合对剩余图采样。给定 FK 簇后，四个镜邻点分占 $k$ 个簇，簇的占数为 $m_j\ge1,\ \sum_{j=1}^k m_j=4$。求回中心自旋给予外部簇符号 $\eta_j$ 权 $2\cosh(\beta\sum m_j\eta_j)$。若 $w$ 不在这 $k$ 个簇中，$g_i\sigma_w$ 及 $\sigma_i\sigma_w$ 的符号平均均为零。若 $w$ 属于第 $c$ 簇，两个星腔分子（略去共同因子二）分别为
$$
    2^{2-k}\cosh(4\beta),\qquad
    \sinh(\beta m_c)\prod_{j\ne c}\cosh(\beta m_j).
$$
前式中，四邻同号时 $g_i=2\eta_c$；后式先对中心自旋条件平均。取两式之比在所有带标记整数分拆上的最小值 $c_-$ 与最大值 $c_+$。恢复 FK 图、折叠颜色和两种磁端放置，所有这些步骤中的共同权均非负。因此逐点有
$$
 c_-[-\langle d_i\sigma_i O\rangle]\le-\langle A_i O\rangle
           \le c_+[-\langle d_i\sigma_i O\rangle].
$$
最后 $d_i\sigma_i$ 是相邻两条 $q$ 键的真差。望远镜远端键的中心化协方差由 Lebowitz 的两条跨线配对上盖趋零，于是得 (1)，并给出每条射线的绝对可和性。计算可先在关于 $i$ 对称的自由有限盒折叠，再取无限自由态。

## 删去增长的源旁缓冲

取穿过 $y$ 的 $q$ 格线，令 $a=y+mq$，$b=a+q$。$m=0$ 时
$$
 \langle\sigma_y\sigma_{y+q};O\rangle
       =G(y+q,z)-G(q)G(y,z)
       =[1-G(q)+O(R^{-1})]G(y,z).                                    \tag{2}
$$
这里使用原非零接触记录中 $G(y,z)\asymp a_R$ 及两点一步差界。对 $m\ge1$ 还有直接的有限能量下界
$$
       \langle\sigma_a\sigma_b;O\rangle
             \ge e^{-C_\beta(m+1)}G(y,z).                             \tag{3}
$$
事实上，原 FK 测度下，该协方差由两对各自接通的事件协方差与两种互不接通的交叉配对概率相加得到。第一项由 FKG 非负。保留 $a\leftrightarrow y,\ b\leftrightarrow z,\ a\not\leftrightarrow b$。取包住轴段 $[y,a]$ 且四周及两端均有两格余量的长方管。$z$ 在管外，因为两源法向距离为 $\asymp R$。原有 $y\leftrightarrow z$ 时，从最后一次离管位置起，必有一个外邻点沿完全管外的边接到 $z$，记此管外事件为 $H$。故 $\mathbb P(H)\ge G(y,z)$。给定全部管外边，将轴段打开，关闭从轴段到其补集的所有边，打开管内其余边及出管边。管内除轴段外仍连通，包含 $b$ 和全部外出口的内端。因此在 $H$ 上指定这份图必得所需配对。指定边至多 $C(m+1)$ 条，FK 的每条边在任意其余边条件下开、闭的概率各自至少为 $\min(\tanh\beta,e^{-2\beta})>0$，证明 (3)。

取固定点对的原归一化 $R/(2G(y,z))$。由 (1)–(3)，穿源格线上远于 $m$ 的这条外射线在四邻同号和中贡献至多 $-c R e^{-C_\beta m}$。也可在原上半空间保留所有 $i_q>y_q+m$、$|i_t-y_t|\le R$、$p_0<i_n\le y_n+R$ 的真实锚点。它是有限多条同号外射线的并，含上述穿源格线，故同一上界成立。任意 $0<\eta<1$ 均可取 $m=\lfloor\eta\log R/C_\beta\rfloor$，缓冲外的负幅度仍至少为 $cR^{1-\eta}$。切面公式中的系数 $1-\operatorname{sech}(4\beta)$ 是固定正数。

令 $M_R$ 为按原逐层顺序求和的全部上半空间四邻同号读数，已乘 $R/(2G(y,z))$。穿源修正为 $O(1)$，[原固定点对整切面估计](fixed-pair-local-avoidance.md)给 $M_R=o(R\delta_R)+O(1)$。因而在 $m=0$ 时，扣去上述有限横截面的外侧区域，余下部分无条件贡献至少 $cR-o(R)$。更一般地可选 $m_R\to\infty$ 足够慢，使余区仍至少贡献 $cR e^{-C_\beta m_R}$（缩小 $c$）。在 $\delta_R\to0$ 的分支取显式 $m_R=\lfloor\log(1/\delta_R)/(2C_\beta)\rfloor$ 就得到 $c R\sqrt{\delta_R}$；利用记录尺度 $\delta_R\gtrsim R^{-2/3}$，此量趋于无穷。若完整 Ward 匹配，则 $M_R=O(1)$，对前述显式 $\log R$ 缓冲也须由余区给出相反的发散量。整面匹配仍要求两者的和达到[穿源公式 (4)](transverse-layer-torque.md)指定的阶一系数。

## 整条格线上的零项与四种剩余分拆

对每个完整 $q$ 格线加上 $-c_0 d_i\sigma_i$，$c_0=2\coth(4\beta)$。这项乘 $O$ 后仍由键差望远镜求和为零；平层按正方形耗尽时，远边键协方差由两条跨接配对控制，全部边界费用也趋零。故在**整个原半空间**的四邻同号读数中可用 $d_i(g_i-c_0\sigma_i)$。在一般位置，折叠的外磁根可处于不同的两侧；两种 $D,S$ 放置各自保留 $D$ 磁根所在侧的原符号。以下逐放置的分类与该符号独立。

令 $h_\beta=\sinh(2\beta)\coth(4\beta)>0$。在上面的删心星腔中，当 $S$ 磁端 $w\ne i$ 属于第 $c$ 个邻点簇时，共同分母之前的带符号分子等于
$$
 2^{2-k}\cosh(4\beta)
       - c_0\sinh(\beta m_c)\prod_{j\ne c}\cosh(\beta m_j)
          = h_\beta\,b(m,c).                                         \tag{4}
$$
此处共用的中心配分因子、删心 FK 律及 $D$ 两点权与 (1) 的证明完全相同。记分拆按邻点数排列，其全部非零系数为
$$
 \begin{array}{c|c|c}
 (m_j)&m_c&b(m,c)\\ \hline
 (3,1)&1& 1\\
 (3,1)&3&-1\\
 (2,1,1)&2&-1\\
 (1,1,1,1)&1&-1/2
 \end{array}
$$
全连通、$(2,2)$、$(2,1,1)$ 中标记落在单点簇的读数都严格为零；$w$ 不接任何邻点簇也为零。核算 (4) 时，只要从 $2^{1-k}\sinh(4\beta)$ 中减去 $\sinh(\beta m_c)\prod_{j\ne c}\cosh(\beta m_j)$。例如 $(3,1)$ 的两种标记依次给 $\pm\sinh(2\beta)/2$。这一步对现有星腔权未作任何独立性替代。

若 $S$ 磁端恰为中心 $i$，同一带符号分子应读为 $2^{2-k}\sinh(4\beta)-c_0\prod_j\cosh(\beta m_j)$；中心的真实穿源修正仍按[原式 (2)](transverse-layer-torque.md)另计。因此除了那一次重合，在每种磁端放置的真实正权下，唯一正系数来自 $(3,1)$ 中标记连到单点簇。把这项、三个负系数以及两种放置的方向符号按原权累加到阶一，仍是所需的半空间估计。
