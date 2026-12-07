# 恢复整条平移轴后的四、六次体项

沿用[有限删图磁化率](deleted-graph-susceptibility.md)的原两磁窗 $g,f$、物理切面 $X_n>c_R$、奇分量权 $w_{X,z}$ 及根图律 $\nu_R$。$q$ 为平移轴，$s\perp q$，记 $v=s+jq$。保留真实奇电流分量，令其删图为 $H$。普通磁腿现在使用
$$
 \mathsf C_b=\{s+jq:|s|_\infty\le b,\ j\in\mathbb Z\},\qquad
 H_b=H\cap\mathsf C_b
$$
的自由态，坐标以锚点为原点。柱内任意远处的轴向键均按原耦合恢复。用原 Wick 生成式逐放置代入 $H_b$，记得到的半空间四次、六次读数为 $B^{\rm cyl}_{4,R},B^{\rm cyl}_{6,R}$，采用 $R/A_R^2$ 单位。四次含六点全连通与全部 $(3+1)(1+1)$，六次含八点全连通及分裂。

## 所有实际删图上的柱长估计

写 $\chi_b=\sum_{|w|_\infty\le b}G(w)$。在任意最近邻子图 $J\subset\mathsf C_b$ 的自由态中，有
$$
 \sum_{v}G_J(0,v)\le C\chi_b d_b,\qquad
 \sum_{v}j^2 G_J(0,v)\le C\chi_b^3,\qquad
 d_b=1+\log(2+\chi_b/b).                                             \tag{1}
$$
缺站置零。若 $m\ge C_0\chi_b$，还有
$$
          \sum_{|j|\ge m,s}G_J(0,s+jq)
                  \le C\chi_b\exp(-c m/\chi_b).                       \tag{2}
$$
在长柱内任取起点 $u$。经过距离 $\ell=\lceil D\chi_b\rceil$ 的垂直截面才能到达远端，每个截面上至多 $(2b+1)^2$ 条前向键。起点至切边内端的二点由 $G((\ell-1)q)\le C\chi_b/(b^2\ell)$ 上盖，这是[滑动红外估计](flat-flux-exhaustion.md)和轴向单调性。$\ell\gg b$ 由 $\chi_b\gtrsim b^{4/3}$ 保证，有限小 $b$ 可增大 $D$。取固定 $D$ 使这批切边在 Simon–Lieb 不等式中的首段权之和至多 $1/2$。逐次在起点向前距离 $\ell$ 处截开，每次对新的切面起点使用相同上界。在最后留下至少一个 $\ell$ 的轴向距离，普通腿至多 $C/b^2$。从而 $|j|\ge 2\ell$ 时，逐点上盖为 $C b^{-2}e^{-c|j|/\ell}$。反向截面同理。此证明先在有限柱用自由内图不等式，再耗尽轴向长度。[Simon–Lieb 不等式，引理 2.7](https://arxiv.org/abs/1502.03050)

$|j|\le Cb$ 的质量至多 $C\chi_b$，二阶矩至多 $Cb^2\chi_b$。在 $Cb<|j|\le2\ell$，滑动红外界将每层质量压到 $C\chi_b/|j|$。其余用指数尾。三段相加给 (1)、(2)。常数独立于奇电流、两个磁端和柱的截断长度。

## 原窗系数与柱外需要补回的量

写 $h_J(0,v)=A G_J(0,v)-b_0\sum_{i\perp q,|i|=1}G_J(i,v)-\mathbf1_{v=0}$，这里 $b_0=r\sinh(2\beta_c)/2$ 与柱宽 $b$ 无关。中心固定面四键在 $H_b$ 内均保留，故逐份图上 $cG_{H_b}(0,v)\le h_{H_b}(0,v)\le C G_{H_b}(0,v)$，完整六次与负的完整四次也各与同一二点可比，系数和重合槽采用[有限删图公式 (6)](deleted-graph-susceptibility.md)。定义
$$
 U^{\rm cyl}_{R,b}=\mathbb E_{\nu_R}\sum_{v\in\mathsf C_b} h_{H_b}(0,v).
$$
在非零接触尺度，对任意 $b\to\infty$、$b=o(R)$ 有 $U^{\rm cyl}_{R,b}\to\infty$。由 GKS 收缩到任意固定盒，应用[盒磁化率下界 (1)](deleted-graph-susceptibility.md)再去掉固定盒即可。对 $b\le c_*R$，其中 $c_*$ 小于原上、下窗各自的法向缓冲，保留两端磁窗的真实柱读数满足
$$
 -(B^{\rm cyl}_{4,R}+B^{\rm cyl}_{6,R})
   =2\mathcal C_R U^{\rm cyl}_{R,b}
    +O\left(\frac{b\chi_b d_b}{R}+\frac{\chi_b^3}{R^2}\right).        \tag{3}
$$

事实上普通腿不可能到达物理下端 $z$，故只有 $z$ 接奇腿。若 $z_q$ 在锚点右方，则用反射后的奇臂，权 $D_X(z)=G(z-X+q)-G(z-X-q)$ 带负号；若在固定面其权为零。原半空间读数为 $R/A_R^2$ 乘 $f(z/R)D_X(z)\,\mathbb E_{w_{X,z}}\sum_{s,j}g((X+s+jq)/R)h_{H_b}(0,s+jq)$ 对 $X,z$ 的和。取负号的约定见 (3)。每份图先删去奇分量及其镜像，故关于 $q$ 镜严格对称，四条横键的系数也对称。$h_{H_b}(0,s+jq)=h_{H_b}(0,s-jq)$，整条纵线的测试精确换成两侧平均。先将平均换为 $g((X+s)/R)$，再移回 $g(X/R)$。逐位移的测试差上界为 $C[\min(1,j^2/R^2)+b/R]$。当 $|j|\le R$，测试及差商只需同一固定扩大窗。当 $|j|>R$，原窗、平移窗的并有 $O(R^3)$ 个锚点，对所有 $j$ 一致。所有非零测试下锚点法向都与下端隔开 $cR$，从而 $|D_X(z)|\le C\chi_R/R^4$，由[二点一阶差](translation-current-estimate.md)与滑动界；该界也适用于奇磁端已经翻侧的配置。将每个值以上述决定性柱上盖（在短段用原 $G$，在长段用指数尾）求和，$R/A_R^2$、$O(R^6)$ 对磁端与锚的计数和这个偶极上盖合为常数。剩余测试误差由 (1) 给出 (3)。主项的 $g(X/R)$ 使 $z_q<X_q$ 且 $X$ 自动在上半空间，其权即 $2\mathcal C_R\nu_R$。证明不需要远端 IIC 的收敛速率。

例如对每个 $0<\alpha<1/3$ 取 $b=\lfloor R^\alpha\rfloor$，用 $\chi_b\le Cb^2$，(3) 在原 Ward 单位给绝对 $o(1)$ 误差。若完整余项为 $o(1)$，恢复远离平移轴的耦合所产生的带符号差便须是 $+2\mathcal C_R U^{\rm cyl}_{R,b}+o(1)$。即使只要求发散，允许的柱宽还可增加。对每一列 $b\to\infty$、$\chi_b\log(2+R)=o(R)$，
$$
 B^{\rm cyl}_{4,R}+B^{\rm cyl}_{6,R}\to-\infty,\qquad
 -B^{\rm cyl}_{4,R},\ B^{\rm cyl}_{6,R}\to+\infty.                   \tag{4}
$$
因为反号的 $X_q<z_q$ 只发生于 $|j|\ge cR$，由 (2) 及上述磁端计数，每一笔反号总量至多 $C\chi_b e^{-cR/\chi_b}=o(1)$。同号部分的下界只保留任意固定的普通腿盒，照 (3) 前的 GKS 比较及固定平移测试得到下极限，再将盒送至无穷。(4) 例如覆盖所有 $b=\lfloor R^\alpha\rfloor$、$0<\alpha<1/2$。

对预定 $b=\lfloor R^\alpha\rfloor$、$0<\alpha<1/2$，还可把 (4) 中合计的补偿量算到绝对 $o(1)$，代价是多保留有限个原窗导数。在每个 $H_b$ 定义矩
$$
 m_{\gamma,j}(H_b)=\sum_{s,k}s^\gamma k^{2j}h_{H_b}(0,s+kq),\qquad
 \gamma=(\gamma_2,\gamma_3)\in\mathbb N_0^2 .
$$
固定整数 $N\ge0$。将 (3) 的主项推广为
$$
 P_{N,R,b}=\frac{R}{A_R^2}\sum_{X,z} f(z/R)D_X(z)
  \sum_{|\gamma|+2j\le N}
  \frac{(\partial_\perp^\gamma\partial_q^{2j}g)(X/R)}
       {\gamma!(2j)!R^{|\gamma|+2j}}\,
      \mathbb E_{w_{X,z}}m_{\gamma,j}(H_b).                             \tag{4a}
$$
导数支撑上 $X$ 处于物理上半空间且 $z_q<X_q$；$P_{0,R,b}=2\mathcal C_R U^{\rm cyl}_{R,b}$。原有向读数满足
$$
 \big|-(B^{\rm cyl}_{4,R}+B^{\rm cyl}_{6,R})-P_{N,R,b}\big|
 \le \frac{C_N}{R^{N+1}}
       \left[b^{N+1}\chi_b d_b+\chi_b^{N+2}\right].                   \tag{4b}
$$
在 $|k|\le R$ 对两侧平均的上窗作 $N$ 阶 Taylor 展开，余项至多 $C_N(b^{N+1}+|k|^{N+1})/R^{N+1}$；奇次纵矩精确消去。在 $|k|>R$ 用包括原窗和各中心导数的同一多项式上盖，磁端计数如前。用 (2) 并在 $Cb<|k|\le2\ell$ 求 $C\chi_b |k|^{N}$，得到任意 $N\ge0$ 下的矩界 $\sum |k|^{N+1}G_{H_b}\le C_N\chi_b^{N+2}$。因此 (4b) 成立。取 $N+1>2\alpha/(1-2\alpha)$，右边为绝对 $o(1)$。这就把任意上述固定指数的柱外恢复目标写成 $P_{N,R,b}+o(1)$，只用固定个数的删图矩和既定上窗的导数。$P_{N,R,b}$ 的求和没有任何转到磁窗外的锚点。

## 增长柱宽上的系数下界

采用[固定近根避让率](fixed-root-cancellation.md) $\epsilon(m)\to0$ 后，对 $\nu_R$ 的每个局部弱聚点 $\nu$ 有
$$
 \frac{\mathbb E_\nu\Xi_{4B}(H)}{B^{1/6}}\longrightarrow\infty ,
 \qquad \Xi_{4B}(H)=\sum_{v\in\Lambda_{4B}}G_{H\cap\Lambda_{4B}}(0,v). \tag{5}
$$
取 $a_B=\min\{[\epsilon(\lfloor c\sqrt B\rfloor)+B^{-1/2}]^{-1/4},B^{1/12}\}$、$K=\lfloor B/a_B^2\rfloor$、$J=\lfloor\eta\sqrt B\,a_B\rfloor$。令 $L=\lceil M J\rceil$，$M$ 为足够大的常数，随后选 $\eta$ 足够小。对每个 $|s|_\infty\le J$，[成对格层 (6a)](paired-source-layer.md)证明中的三角和从下盖住 $G(s)-G(s-Lq)-L[F_{K+1}(s)-G(q)]$。$F$ 是在原轴键和固定近磁端插入后取的单磁电流系数。由该笔记 (6b) 的相邻根 switching，$F_{K+1}(s)-G(q)\le C\epsilon(\lfloor cK\rfloor)\chi_J/(J^2 K)$。盘内前一个扣除项的和至多 $C\chi_J/L$，后一个至多 $C\epsilon(\lfloor cK\rfloor)L\chi_J/K$。除以 $T_J=\sum_{|s|_\infty\le J}G(s)\ge\chi_J/(2J+1)$，总费用至多 $C/M+CM\epsilon(\lfloor cK\rfloor)J^2/K\le C/M+C'M\eta^2$。两项可同时吸收。因此宽 $J$、长 $2K+1$ 的纵柱在[删图柱比较 (4)](deleted-graph-susceptibility.md)中贡献至少 $cT_J$。该柱位于 $\Lambda_B$，站数 $O(KJ^2)=O(B^2)$。对每份图使用同篇 (1) 证明中的有限盒 Simon–Lieb 比较，在 $2B\le m<4B$ 平均，便有 $\mathbb E_\nu\Xi_{4B}(H)\ge cT_J\gtrsim B^{1/6} a_B^{1/3}$，得到 (5)。特别是 $\mathbb E_\nu\sum_v h_{H\cap\mathsf C_{4B}}(0,v)$ 也有该下界。这里先固定盒宽取根图的局部极限；(3)、(4) 则直接在原有限尺度磁窗中成立。完整 Ward 的阶一匹配仍需控制柱外耦合的恢复量。

## 只限制普通磁腿的法向深度

还可以同时恢复与物理切面平行的两个无穷方向。令 $\mathsf S_b=\{v:|v_n|\le b\}$，仅将普通腿换到 $H\cap\mathsf S_b$，奇臂和两磁窗均用原律。固定 $b$ 时，
$$
 M_b=\sum_{v\in\mathsf S_b}(1+|v|_1)G_{\mathsf S_b,\beta_c}(0,v)<\infty.   \tag{6}
$$
为证，在整个 $\mathbb Z^3$ 中，把 $n$ 坐标为 $b+(2b+1)j$ 与 $b+1+(2b+1)j$ 的相邻层之间的键耦合减半，其余保持原值。周期图的所有耦合仍严格正。用周期最近邻边类和 FK 的簇权 $2$，每根被削弱的键均为 essential，两端沿相反方向各有可取不交的无穷路径。因此 Grimmett 的周期相互作用严格单调性给这套正耦合的临界逆温严格大于原均匀临界逆温。有限宽层本身没有减半的内键，其自由态由这套三维周期模型从上控制。在原 $\beta_c$，周期模型已处于严格亚临界区。加权准传递图上的锐性给指数衰减，故 (6) 对每一固定 $b$ 成立，衰减常数允许依赖 $b$。[Grimmett，定理 3(b)，周期边类与 essential 的条件](https://www.statslab.cam.ac.uk/~grg1000/papers/USpotts2.pdf) · [Duminil-Copin–Raoufi–Tassion，定理 1.2 及其准传递推广](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n1-p02-s.pdf)

置 $U^{\rm slab}_{R,b}=\mathbb E_{\nu_R}\sum_v h_{H\cap\mathsf S_b}(0,v)$。再记 $U^{\rm slab}_{6,R,b}$ 为相同测度下把 $h$ 换为[删图式 (6)](deleted-graph-susceptibility.md)的正六次核所得的系数。两者均与 $\mathbb E_{\nu_R}\sum_v G_{H\cap\mathsf S_b}(0,v)$ 在固定正因子内可比。对于 $b\le c_*R$ 有
$$
 \begin{split}
 -(B^{\rm slab}_{4,R}+B^{\rm slab}_{6,R})&=2\mathcal C_R U^{\rm slab}_{R,b}+O(M_b/R),\\
 B^{\rm slab}_{6,R}&=2\mathcal C_R U^{\rm slab}_{6,R,b}+O(M_b/R).        \tag{7}
 \end{split}
$$
普通腿仍只能接上端。对每个位移 $v$，移回上窗花 $C\min(1,|v|_1/R)$，原窗及平移窗的锚点共 $O(R^3)$ 个且都保留法向缓冲。乘 $f(z/R)|D_X(z)|$ 后的 Ward 计数仍一致有界。以 GKS 将所有实际图的正核上盖为 $C G_{\mathsf S_b}(0,v)$，求和便得 (7)，包括翻侧的奇臂。

举例可取满足 $b\le\sqrt R$、$M_b\le\sqrt R$ 的最大整数 $b=b_R$，在充分大 $R$ 上有定义且由 (6) 知 $b_R\to\infty$。于是 (7) 的两项误差均为 $O(R^{-1/2})$。两系数均趋于正无穷，证明和柱中相同，先从两向无界层内收缩到任意固定自由盒再用 (5) 或原盒下界。因而在原非零接触尺度，完整四、六次合计的层外恢复量须等于 $+2\mathcal C_R U^{\rm slab}_{R,b_R}+o(1)$ 才能达到 Ward。与柱的预定幂宽相比，这里恢复了所有切向耦合，但只给法向层厚的上述选择，尚未得到 $M_b$ 关于 $b$ 的定量上界。
