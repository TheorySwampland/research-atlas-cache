# 高第二行的出射场外区估计

[入口](ATTEMPT.md) · Lacia · atlas-69

取普通角类型 $\lambda=(n,b,m,d)$，$n\to\infty$，$b\ge\beta_0 n$，$\beta_0>0$。用未缩放位置和能量，
$$
k=n^{2/3},\qquad h=1/n,\qquad
0<c k\le E\le C k,\qquad
D_k(X)=\langle |X|/k\rangle^{-3/2}.
$$
设 $u$ 为[紧源边界](boundary.md)中的上侧解，满足
$$
(H_3-E)u=F,\qquad \operatorname{supp} F\subset\{|X|\le C_0 k\}.
$$
$F$ 可包括有限秩自伴改动移至右端后的贡献。只要求每个固定 $n,E$ 时有[通量 (1)](flux.md)中的两号出射展开，源可以依赖解。则存在固定 $A$ 和 $\delta>0$ 使
$$
\boxed{\quad
\|\mathbf1_{|X|>A k}D_k u\|^2\le
 C_1\sqrt k\,\operatorname{Im}\langle F,u\rangle+
 C_1 k^{-\delta}\|D_k u\|^2 .
\quad}
\tag{1}
$$
常数允许依赖 $C_0,c,C,\beta_0$。取下侧时虚部换号。即使窗口任意接近或命中二聚体阈值，(1) 的常数也不含最小开放速度的倒数。

## 无穷远导数通量

写 $v^\pm=(1\pm Q/\sqrt E)u/2$。在起点以外 $(Q\mp\sqrt E)v^\pm=0$，普通角类型从 $\lambda$ 移动至多固定数，因为十六超荷按旋量变换。记 $G^\pm$ 为[单号通量 (2)](flux.md)的实际通道振幅。由两号通量相减，
$$
\pi(\|G^+\|^2+\|G^-\|^2)=\operatorname{Im}\langle F,u\rangle .
\tag{2}
$$
注意这里 $v^\pm$ 只在外区用作实超荷解。记各图真空系数为 $f$，$\nabla_{\rm ext}$ 为三体的全慢梯度或二分的 $y$ 梯度。对任一组固定的严格内锥，单号有
$$
\limsup_{T\to\infty}
 T^{-1}\sum_{\rm chart}\|\nabla_{\rm ext} f\|_{T\asymp |X|}^2
 \le C\sum_{\rm open}\kappa_\alpha\|G^\pm_\alpha\|^2
 \le C\sqrt k\,\|G^\pm\|^2,\qquad
 \kappa_\alpha=\sqrt{2(E-e_\alpha)} .
\tag{3}
$$
三体取 $e_\alpha=0$。常数只来自固定的环带倍数和图的重叠。这里需要的是梯度的界，单用球内**质量**会在开端附近丢掉两个外速因子。

说明从范数到梯度的步骤。先固定 $n,E$，和[单号通量](flux.md)一样，在稍大壳上用光滑速度数据的出射自由列逼近 $v^\pm$ 至 $o_\epsilon(1)\sqrt T$。具体是先以 $E+i\epsilon/T$ 近似，再令能壳逼近误差小于 $\epsilon^{3/2}$，最后 $T\to\infty$、$\epsilon\downarrow0$。可在慢位置的大环带上直接用该文 (3) 的球面主项，取与速度极化相同的光滑角数据。该比较列在外壳上的 $(Q\mp\sqrt E)$ 残量为 $o_{T\to\infty}(\sqrt T)$，因为径向主频抵消、慢包络和角导数花 $O_\epsilon(1/T)$，[分离图 (5)](chart.md)给出列误差。子态尾与子侧界用[子矩](pair.md)即可。三体开锥和子波包在固定逼近时可选相互分离。

对两场之差乘动区缓冲，$Q$ 图范数同样为 $o(\sqrt T)$。由[分离图的慢超荷收缩](chart.md)，$S f_{\rm diff}=J^*Q v_{\rm diff}-\Delta f_{\rm diff}-U_f g_{\rm diff}$。最后两项由 (5) 和局部物理梯度界
$\|\nabla v_{\rm diff}\|+\|\sqrt U v_{\rm diff}\|\lesssim \|Qv_{\rm diff}\|+\sqrt T\|v_{\rm diff}\|$
控制。用 $S^2\ge-\Delta_{\rm ext}/2$，得到所需梯度差除以 $\sqrt T$ 在相同取极限次序下趋零。相邻图中的同一三体主项也可在目标角片先换成直接真空，或换成嵌套 $J_bJ_i$，由[真空图比较](stationary.md)的范数及两列各自的超荷误差保证。对纯二分主项，子正交性和 $\partial_y$ 保持内部能量。对三体主项，即使取二分的 $y$ 导数，速度也至多为总三体速率。故慢梯度平方的壳上极限由 (3) 右边控制，因主振幅的平方带 $1/\kappa_\alpha$，径向导数平方则带 $\kappa_\alpha^2$。在取 $T$ 极限后再去掉角数据逼近，常数无需跟随其光滑范数。刚打开的零速通道没有球面主项。

## 向量场和正项

以下固定单号。取[临界尾](tail.md)的平坦交接分片和[光滑凸半径](multiplier.md) $q$。选大常数 $a$ 使 $q>ak$ 时已在全部人工紧源外，且各稍大环带满足[分离图](chart.md)的 $R\gg1+E$ 条件。若需要可将入场常数再放大固定倍。令 $0<\alpha<1$，取光滑非负非减 $b_*(s)$，在 $s\le1$ 为零，$s\ge2$ 时为 $1-s^{-\alpha}$。取
$$
V=\nabla\int_0^q b_*(s/(ak))\,ds,\qquad H_V=DV\ge0 .
$$
在二分使用 $q=c_0 |y|$。记
$$
D=\sum_{\rm chart}\int\theta\,|\nabla f|^2_{H_V},\qquad
\mathcal M=\sum_{R\gtrsim ak}(k/R)^3 n_R^2,
$$
$n_R$ 为单号场在稍大物理环带的范数。暂可截断正积分。$R\asymp q\ge 2ak$ 时有
$$
H_V^2\le C R^{-1}H_V,\qquad
VV^{\mathsf T}\le C R(R/k)^\alpha H_V .
\tag{4}
$$
后者由 $b_*'\gtrsim k^\alpha R^{-1-\alpha}$（对物理半径微分）沿 $\nabla q$ 的正项得到。二分及交接时 $H_V$ 对 $y$ 方向至少为 $cR^{-1}(k/R)^\alpha$，对 $y$ 球面的切向至少为 $c/R$。在外侧弯折过渡 $q=|y|\varphi(|x|/|y|)$，$y$ 切向 Hessian 由 $\varphi-t\varphi'$ 给出，它在小固定锥上一致为正。因 $q$ 分别旋转不变，$y$ 切向与其余方向没有混合。远离所有小锥 $q$ 是总半径，全部球面切向都有 $c/R$。入场过渡区的误差可直接用 $R\asymp k$ 处理。

## 电流上界

用 $A_{\theta V}$，先乘修正半径截断 $\chi(q/T)$，取 $T\to\infty$。截断导数的动能误差由 (3) 控制，零阶误差消失。因 $q$ 在交接和二分内部严格平坦，外端没有乘子导数落到不受控的子横向。对各固定 $k,E$，壳上 $n_R=O_{k,E}(\sqrt R)$，由[平均增长](mean.md)及重建得出，因此以下右侧可先作有限和再取极限。我们证明
$$
D\le C\sqrt k\,\|G^\pm\|^2+C k^{-\delta}\mathcal M .
\tag{5}
$$

沿用[临界尾 (7)、(10)、(12)](tail.md)的精确交换子和分片相消。在每个环带以 $D_R$ 表示 $D$ 的局部份额，允许包括固定数目邻环。零阶 $\Delta\operatorname{div}V$ 和其余纯乘法分片项花 $C R^{-3} n_R^2$，可直接计入第二项。源有强界 $C R^{-5/2}n_R$，乘子和 $[S,A_{\theta V}]$ 按 (4) 分别给
$$
C\left(R^{1/2}(R/k)^{\alpha/2} D_R^{1/2}+R^{-1}n_R\right),\quad
C\left(R^{-1/2}(R/k)^{\alpha/2} D_R^{1/2}+R^{-2}n_R\right).
$$
第一项在源估计中还乘 $2\sqrt E$。故任意小比例的 $D$ 以外，每壳至多花
$$
C\left(k R^{-4}(R/k)^\alpha+\sqrt k R^{-7/2}+R^{-3}\right)n_R^2 .
\tag{6}
$$
各系数除以 $(k/R)^3$ 后均为 $O(k^{-3})$。在 $R\asymp k$ 的入场区直接用 $\|\nabla_{\rm ext} f\|\lesssim\sqrt k\,n_R$，得 $O(k^{-3/2})n_R^2$，亦足够。

交接须保留内梯度的退化。令 $d=f_s-f_0$ 为嵌套慢系数与直接三体慢系数之差，$g=f_i-J_i f_s$ 为内快补场。由[图 (2)](chart.md)，$d,g$ 的范数为 $O(R^{-3/2}n_R)$，$\nabla d,\partial_y g$ 为 $O(\sqrt k R^{-3/2}n_R)$，$\nabla_B g$ 为 $O(R^{-1}n_R)$。$g$ 与自身及两个交叉项用[径向分片公式](tail.md)给 $C\sqrt k R^{-7/2}n_R^2$。确实 $B_\theta g=O(R^{-2}n_R)$，$J_i^* B_\theta g=O(R^{-7/2}n_R)$，$A_V g=O(\sqrt k R^{-3/2}n_R)$。$d$ 的单导数项和自配对至多给 (6) 的后两项。对双导数的混合项，有
$$
\|\partial_y f_0\|_{R,\rm joint}
\lesssim R^{1/2}(R/k)^{\alpha/2}D_R^{1/2}
 +\sqrt k R^{-3/2} n_R
$$
于入场之后。这由分片两侧的 $D_R$ 及 $\partial_y d$ 得到。若外梯度原先落在 $d$ 上，按[临界尾的换序](tail.md)对 $y$ 和 $x$ 依次分部积分，将它换到 $f_0$ 上。系数 $O(1/R)$，系数微分 $O(R^{-2})$。故混合量至多
$C R^{-1}\|\partial_y f_0\|\cdot\sqrt k R^{-3/2} n_R$
加 $C\sqrt k R^{-7/2} n_R^2$。代入上式并用 Young 不等式恰给 (6) 及任意小比例的 $D$。入场处仍可粗估。取外截断时可直接对 $V$ 换成 $\chi(q/T)V$ 使用同一换序，截断系数的导数满足相同尺度。严密取极限时先用 $\chi$ 的非负平方形式把受控导数放在 $\sqrt\chi$ 权下，外壳的剩余误差用 (3)，再以 Fatou 取正项。由此得 (5)，可取 $\delta=1$。

## 角动量给出的质量

在直接三体区远离弯折锥，用整个 $Z$ 的球面梯度。分片和截断不变，慢费米自旋有界，故角梯度平方积分至少为 $(n-C)^2$ 乘对应质量，再乘半径系数 $c/R^3$。此处也可直接用 $\operatorname{Spin}(9)$ 生成元的 Casimir 及 $\sum |J_{ij}^{\rm orb} f|^2\lesssim R^2|\nabla_{\tan}f|^2$。在短边锥中，固定两条长度后，外球谐 $\ell_y$ 满足 $\ell_y\ge b-C$。因为内轴只有一份九维向量，其球谐只有一行，再张量外球谐和有限慢自旋，第二行至多 $\ell_y+C$。短边锥和其分片可以只依赖两条长度，且对所有相对角都在无碰撞图内，故球谐估计在所用域中成立。用 $y$ 切向的 $c/R$ 下界即得相同的质量控制。

在二分图按 $\ell_y<b/2$ 和其余分开。前者迫使子普通 $\mu_2\ge b/2-C$，由张量权移动界。于是[子能量下界](window.md)给 $H_2\ge c k^2$。乘 $\sqrt\theta$ 及平滑径向壳截断（可用有限个平滑平方之和）再作该投影，球谐投影保持这些截断，亦与 $K_i$ 对易。由 (2) 所用的慢超荷方程，
$\|S_i(\sqrt\theta f_i)\|_R\lesssim\sqrt k\, n_R$
计入壳缓冲后成立，因分片导数为 $O(1/R)$。故低 $\ell_y$ 平方质量至多 $C k^{-1}n_R^2$。其余由 $y$ 角梯度给质量下界 $c k^3/R^3$。这里不用 $\ell_y$ 投影与 $S_i$ 对易，先取完整慢能量再按 $K_i$ 的约化分解即可。

综上，对充分大的固定 $A$，经[图的质量重建 (16)](chart.md)得
$$
\|\mathbf1_{|X|>Ak}D_k v^\pm\|^2
 \le C D+C k^{-1}\mathcal M .
$$
在 $R\gtrsim ak$ 取的各 $n_R$ 可用 $u$ 的稍大缓冲质量控制，因该处 $Q^2u=E u$ 且 $\sqrt E\asymp\sqrt k$。因此 $\sum_\pm\mathcal M\lesssim \|D_k u\|^2$。合并两号用 (2)、(5) 得 (1)。用外源支撑常数的一次固定放大即可保证全部缓冲在外区。
