# 原六次与六组含中心四次的穿源纵线

取原来隔开固定宏观距离的两枚正磁窗，$y$ 在上，$z$ 在下，$z_q<y_q$。令 $B_c$ 为六组含中心四次 Wick 项按各自原系数之和，$B_6$ 为原六次项，两者先取未加多极修正的局部算符。$\mathcal B_c^+,\mathcal B_6^+$ 是乘 $R/2$、在物理上半空间累加的读数。以下给出仅依原无限自由态的常数 $0<\rho<1,k>0$。置 $U=B_6+\rho B_c$，则
$$
   \mathcal C_R/40000\le \mathcal B_6^++\rho\mathcal B_c^+
              \le k\operatorname{sech}^{8}(\beta_c)\mathcal C_R .       \tag{1}
$$
本式不要求总 Ward 余项有界。相邻、相对两类含中心四次项保有原来的相对系数。逐对固定实际磁端，整个组合仅在穿过上端的那根完整 $q$ 线上有净贡献。该线去掉 $X=y$ 后恰贡献 $k\mathcal C_R$（已涂抹）；重合点的合计至多 $-k[1-\operatorname{sech}^{8}(\beta_c)]\mathcal C_R$。原六点与八点全连通、相应的所有磁分裂均已计入。

## 原星系数

沿用[六次项的星键公式 (2)–(6)](native-sextic-contact.md)及[含中心两类的局部乘子](centered-quartic-contact.md)。$t=\tanh\beta_c$, $d_0=t^{-1}-t$, $D=d_0^2$, $S=\sinh(2\beta_c)$, $C=\cosh(2\beta_c)$, $s_6=S^4/2=8/D^2$。令 $u=G(e_1)$，$a=2tu-t^2$，$g=2g_a+g_o$，$g_a,g_o$ 是相邻、相对横邻之间的原两点。真空奇边图中 $p$ 为指定星键为奇的概率，$p_a,p_o$ 为指定相邻或相对两条星键皆奇的概率，$p_3$ 为指定三个横邻星键皆奇的概率。此三元含一对相对方向。写 $s=2p_a+p_o$ 及 $\xi=p-s+2p_3$。上文给出 $g_j=a+Dp_j$，$0<\xi\le p$。

在高温表示中先去掉共同的两轴奇键差 $d_0m_X$。对四横键的占据集 $J$ 写 $l=|J|$。$s_6^{-1}B_6$ 的乘子为 $F$；它在 $l=1,3$ 间的斜率是 $\gamma_1-P$，其中
$$
     P=D(3a+g+Dp)/2,\qquad \gamma_1=2Dpg-D^2p_3 .
$$
$B_c/b_c$ 的同一斜率是 $D(1-2p)/4$，$b_c=4b_a+2b_o=S^2(3C^2+S^2g)$。相邻横邻在该平均中占 $\phi=4b_a/b_c=2(C^2+S^2 g_a)/(3C^2+S^2g)$。定义
$$
 x=p_3+\frac{p\xi}{1-2p},\qquad
 L=\frac{P-\gamma_1}{1-2p}=P+D^2x,\qquad
 \rho=\frac{4s_6 L}{D b_c}=\frac{8L}{D(3D+12+4g)} .                  \tag{2}
$$
因此 $U$ 的总乘子在两个奇数 $l$ 上为同一个数，记为 $-k$。将 $-k$ 扣去后，在四种偶数记录上的乘子 $K_J$ 如下。
$$
\begin{array}{c|c}
 J & K_J/8\\\hline
 \varnothing &x\\
 \text{两条相邻} &[p-x-(1-\rho)(p_a-p_o)]/3\\
 \text{两条相对} &[p-x+2(1-\rho)(p_a-p_o)]/3\\
 \text{四条} &x+1-2p
\end{array}                                                           \tag{3}
$$
例如在每个原乘子上先扣去通过 $l=1,3$ 的直线，两条直线在 (2) 的有权和中为常数。对 $F$，所得空集值是 $-P$，二元集较空集增 $2P-D(a+g_j)$，满集较空集增 $D^2(1-2p)$。对 $B_c/b_c$，空集值是 $D/4$，二元集较空集减少 $(2-\phi)D/4$ 或 $2\phi D/4$，满集仍取 $D/4$。代入 (2) 及 $g_j=a+Dp_j$ 便得表。

给出全表的同一正下界。在删去六条星键的图记斜邻二点为 $b\ge t^2$，原星全空概率为 $\pi$。删中心后的四邻与六邻矩上盖分别为 $2b,3b$。[星腔矩的比较](star-crossing-bound.md) 恢复星边后，恰好占据偶集 $V$ 的权是 $\pi t^{|V|}\langle\sigma_V\rangle_*$。对包含指定键的四个相邻二元集求和得 $p\ge4\pi t^2 b$。包含指定三元集的四元集有三个；包含指定相邻二元集的四元集有六个，因而
$$
 \frac{p_3}{p}\le(6t^2+3t^4)/4<1/10,\qquad
 \frac{p_a}{p}\le(1+12t^2+3t^4)/4<9/20.
$$
这里用 $1/5\le t<0.253$。[原系数界](native-sextic-contact.md)给 $p<0.071,\ a<0.176,\ D>13$，故 $0<x<p/5$。$\rho>0$，而 $1-\rho$ 在 (2) 的正分母下有分子 $3D+12-12a-4D(p+2x)>0$。又 $p_a-p_o=(g_a-g_o)/D\ge0$，所以 (3) 中两个二元值各至少是 $8(1-1/5-9/20)p/3$。空集值至少是 $8p\xi$。由[原六邻星腔的相邻二边与缺相邻二边](centered-quartic-contact.md)，$\xi\ge2\pi t^2 b(1-2t^2)$ 且 $\pi\ge(1+15t^2+15t^4+t^6)^{-1}>0.49$。取正因子端点即得 $1/40000<K_J\le8$。这些估计保留了原星的成对占据概率。

## 从完整星多项式到紧支的逐点恒等式

记 $p_0=\sigma_X,\ d=\sigma_{X-q}-\sigma_{X+q}$，$c_i$ 为四横邻自旋，$W=\sum c_i$，$c_J=\prod_{i\in J}c_i$，$c_\beta=\cosh\beta_c$。定义 $Y(c)=\sum_{J\text{ 偶}}t^{|J|}K_J c_J$，每一单项系数均正。将星键的多线性变换反过来，在占据插值多项式中代 $b_i=(p_0 c_i-t)/d_0$。对于偶数集 $J$，其精确记录的指标多项式 $\prod_{i\in J}b_i\prod_{i\notin J}(1-b_i)$ 此时代成 $c_\beta^4 t^{|J|}c_J e^{-\beta_c p_0W}$。因此逐个实际自旋配置有
$$
 U=-k d p_0+c_\beta^4 d[p_0-\tanh(\beta_c W)]\cosh(\beta_c W)Y(c).
                                                                          \tag{4}
$$
由于 $U$ 只由原态纯四、六阶 Wick 积组成，$d$ 后多项式中 $p_0$ 的多线性系数，其原真空均值为零。具体地，对带中心槽的 Wick 多项式取 $p_0$ 系数，只剩其余不同槽的 Wick 积，真空均值为零。从 (4) 遂得
$$
                k=c_\beta^4\langle\cosh(\beta_c W)Y(c)\rangle_G>0.
$$
确实 $\cosh(\beta_c W)$ 的偶单项系数非负，其常数为 $c_\beta^4$；$Y$ 的常数为 $K_\varnothing>0$。当 $d\ne0$ 时中心的条件均值等于 $\tanh(\beta_c W)$。故对每个非磁端锚，$U$ 的原两端读数恰等于 $-k\langle d p_0\sigma_y\sigma_z\rangle$。

在 $X=y$ 时，(4) 第二项所得 $d_y$ 偶极按两窗涂抹记为 $J_R$。同一项按[上磁端占据权](native-sextic-contact.md)正是 $J_R=\sum_{J\text{ 偶}} K_J H_R(J)$，$H_R(J)\ge0$ 的和为 $\mathcal C_R$，故下界如 (1)。上盖可严格优于 $k\mathcal C_R$。逐对固定 $y,z$，展开从 $y-q$ 到 $z$ 的反射差侧电流分量及其镜像，从原图中删去这两个分量，所得铁磁图 $H$ 保留固定面的所有站及键，并删除了 $y$ 的两枚轴邻。[原差侧分量公式 (3)](reflected-ursell-response.md) 在 $H$ 再删去中心 $y$ 得 $H_0$，加回中心即在横邻律中乘 $\cosh(\beta_c W)$。所以对每份非负差侧权，(4) 第二项支付的接触乘子是
$$
 c_\beta^4\frac{\langle Y\rangle_{H_0}}{\langle\cosh(\beta_c W)\rangle_{H_0}}
 \ \le\ \langle Y\rangle_G\ \le\ c_\beta^{-8} k .
$$
第一界用分母的正系数和常数 $c_\beta^4$，以及 $H_0\subset G$ 和 $Y$ 的非负系数。第二界将真空 $\cosh(\beta_c W)Y$ 展开，保留 $c_\beta^4Y$，其余单项的铁磁矩都非负。这证明 $J_R$ 的上界。由 (4)，在 $X=y$ 本身还须扣去 $k\mathcal C_R$，故重合项严格为负。

对于在两窗邻域分别取一、零的固定紧支位移 $h$，$R/2$ 加权的裸读数为
$$
    J_R-\frac{kR}{2}\sum_X [h((X+q)/R)-h(X/R)]
                  \operatorname{Cov}(E_{X,q}, F_f F_g),\qquad
    E_{X,q}=\sigma_X\sigma_{X+q}.                                    \tag{5}
$$
沿用标准多极修正时再加 $\sum_X D_q^c h(X/R)[-(\rho b_c/4)Q_X^{(4)}-(s_6/6)Q_X^{(6)}]$ 与 $F_fF_g$ 的协方差，其中差分与 Wick 积取[原约定 (2)](folded-bulk.md)。在完整半空间，这三项纵向格差都为零，故 (1) 成立。原 Ward 余项在整面亦可写成 $J_R+(1-\rho)\mathcal B_c^++\mathcal B_{4,\perp}^+$，其中 $\mathcal B_{4,\perp}^+$ 是原四个纯横三元的有权和。这仍须按原两窗校准到 $o(1)$。

## 分开穿过上端的两条半线

固定端点对。在上半空间逐条取完整 $q$ 线，(4) 的第一项在每根线上对应轴键差 $E_{X-q,q}-E_{X,q}$，扣除真空后每端的键协方差趋零。有源项只在穿 $y$ 的一根线上留下 $J_R$；该耗尽与[原平面读数](centered-quartic-contact.md)相容。设 $M_R=(R/2)\langle F_fF_g\rangle$。只取这根线上 $X=y+jq$，在 $j<0$ 和 $j>0$ 分开求和，再乘原两窗与 $R/2$，精确的单侧望远镜给
$$
 \mathcal U_{j<0}=k(1-u)M_R+k\mathcal C_R/2+O(R^{-1}),\qquad
 \mathcal U_{j>0}=-k(1-u)M_R+k\mathcal C_R/2+O(R^{-1}).              \tag{6}
$$
此处两半线都排除了重合锚。左线只留下 $+k\operatorname{Cov}(E_{y-q,q},\sigma_y\sigma_z)$，右线留下 $-k\operatorname{Cov}(E_{y,q},\sigma_y\sigma_z)$。前者除去 $k$ 是 $G(y-q-z)-uG(y-z)$，后者除去 $-k$ 是 $G(y+q-z)-uG(y-z)$。两个移位二点读数之差恰为 $\mathcal C_R$，其均值与 $M_R$ 的差至多 $O(R^{-1})$，因为二阶中心差可移到光滑磁窗，其绝对值由固定包络乘 $O(R^{-2})$ 上盖。两条半线之和精确为 $k\mathcal C_R$。在非零接触记录上，原磁核对两个窗的一致下界给 $M_R\asymp R$。[磁窗的有限倍率下界](wrong-diagonal-turn.md) 因而保留的正、负两条半线各自线性发散，二者相加后的有限份额和重合点的严格反号都在原 Ward 单位下得到。

## 源柱外两块相反的锥形区域

对每对实际磁端取横移 $s\perp q$，$r_0\le r=\|s\|_\infty\le\tau R$，$r_0\ge2$ 固定，$\tau>0$ 小于上窗对切口的法向缓冲。这些 $q$ 线全部在上半空间又都与两磁端不交。以 $x_s=y+s+rq$ 将每根线划成 $X_q\le(x_s)_q$、$X_q>(x_s)_q$ 两部分。两块的带符号读数精确为 $+V_R,-V_R$，其中 $V_R$ 是在切分键 $E_{x_s,q}$ 的实际两端协方差乘 $k$ 后，按全部 $s$ 及原端点权求和。式 (4) 沿线望远镜及 GKS 给 $V_R\ge0$。在正 Coulomb 分支令 $A_c=\lim_{r\to\infty}r G(rq)>0$，则
$$
       \liminf_{R\to\infty}\frac{V_R}{M_R\log R}
                     \ \ge\ \frac{4k A_c}{\sqrt3}.                    \tag{7}
$$
这些互消的区域避开了 (6) 的整根源柱。

事实上固定切分键 $x=x_s$，四点换色给真实能量协方差以下界
$$
 |G(x-y)G(x+q-z)-G(x+q-y)G(x-z)| .
$$
两个交叉配对扣去同一份并合质量后皆非负，其和即协方差。[两配对行列式的界](macroscopic-ray-balance.md) 记 $v=s+rq$。切分键到下窗距为 $\asymp R$；在正分支，一格磁差是 $O(R^{-2})$，所以 $G(x-z)=G(y-z)+O(r/R^2)$。$|G(v)|\le C/r$，$|G(v)-G(v+q)|\le C/r^2$。故方才的绝对值与 $[G(v)-G(v+q)]G(y-z)$ 相差至多 $C/(rR^2)$，这里横向固定时轴距离递增给 $G(v)\ge G(v+q)$。在第 $r$ 圈有 $8r$ 个格点，合完所有圈误差为 $O(R^{-1})$，乘回两磁窗权是 $O(R)$。由分离 Coulomb 二点极限以及二阶格差的一致上盖，锥面上有一致的 $G(v)-G(v+q)=A_c r/|v|^3+o(r^{-2})$；也可先取 $\varepsilon r$ 步差商，再由二阶格差让 $\varepsilon\downarrow0$。[原磁核与格导数](translation-current-estimate.md) 第 $r$ 个方形环的四条边共给
$$
 \sum_{\|s\|_\infty=r}[G(rq+s)-G(rq+s+q)]
  =\frac{4A_c}{r}\int_{-1}^1(2+u^2)^{-3/2}du+o(r^{-1})
  =\frac{4A_c}{\sqrt3\,r}+o(r^{-1}).
$$
角点的重复计数只影响 $O(r^{-2})$。求和后，真实协方差的交叉配对下界本身等于 $(4kA_c/\sqrt3+o(1))M_R\log R$。此处只对一个实际协方差的非负余部作了舍弃。整锥两侧各达 $R\log R$ 的幅度，却逐线严格互消；(1) 所留下的阶一项仍全在磁端纵线上。
