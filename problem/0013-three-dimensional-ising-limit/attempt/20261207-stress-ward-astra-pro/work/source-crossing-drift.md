# 切面穿过磁源时的四次漂移与严格接触差额

取精确临界三维最近邻 Ising 无限自由态。固定 $q=e_1$ 为平移方向，$n=e_3$ 为切口法向。用[已有的两枚非负光滑磁窗](flat-flux-calibration.md)，下源 $F_f$ 在左，上源 $F_g$ 在右，两窗的法向投影与切向投影各有固定正间隔。取固定紧支光滑 $h$，在下窗邻域为零、上窗邻域为一，速度场为 $h e_q$。其精确接触为
$$
 \mathcal C_R=\frac{R}{2A_R^2}\sum_{y,z}
 g(ay)f(az)\langle d_y\sigma_z\rangle,\qquad
 d_y=\sigma_{y-e_q}-\sigma_{y+e_q},\quad a=R^{-1}.
$$
每个端点对均给非负项，而且在已选无穷多个尺度上 $\mathcal C_R\ge c_0>0$。以下证明，切面穿过上窗时留下的显式磁接触只支付该数值的一部分。完成原 Ward 恒等式将要求一个明确的带符号体项补足至少 $c_\beta\mathcal C_R$；$c_\beta>0$ 有只依赖临界耦合的解析下界。证明不使用 $\chi_R/R^2\to0$。

## 在磁源所在切片作交换

写 $\beta=\beta_c$，$C=\cosh(2\beta)$，$\gamma=\sinh(2\beta)/4$，$k=1-\operatorname{sech}(4\beta)$。在点 $x$ 记 $p=\sigma_x$，以 $L,R'$、$U,D$、$\eta,\tau$ 分别表示沿 $q,e_2,n$ 负向与正向的邻点自旋。置
$$
 d=L-R',\quad b=U+D,\quad V=L+R'+b,\quad
 \omega=\frac{\cosh[\beta(\eta-\tau)]}{\cosh[\beta(V+\eta+\tau)]}.
$$
在整数高度 $s$ 与 $s+1$ 的切口，令 $j_s(w)=\gamma\sum_{x_n=s} w_x P_{x,s}$，其中 $P_{x,s}=\sigma_x\sigma_{x+q+n}-\sigma_{x+q}\sigma_{x+n}$，$q,n$ 在格点下标中表示对应单位向量。配对记为 $[O]=\operatorname{Cov}(O,F_fF_g)$。对 $w_x=h(ax)$ 写 $\delta_q w_x=w_{x-q}-w_x$, $\Delta_n w_x=w_{x+n}-w_x$，$d_x^w=w_x d+\delta_q w_x L$。按切口求和并沿 $q$ 换元，精确有
$$
 N_R=R\sum_s[j_s(w_{s+1}-w_s)]
     =-R\gamma\sum_x[d_x^w(\eta+\tau)].
$$
下方切口减去上方切口时，在磁源所在切片也能求出完整差。结果是
$$
 N_R=\mathcal H_R+R\sum_x
           [\tfrac12 d_x^w\sinh(\beta V)\,\omega],\qquad
 \mathcal H_R=\frac{R}{2A_R^2}\sum_{y,z}g(ay)f(az)
  \langle d_y\, C\operatorname{sech}^2[\beta(b_y+\eta_y+\tau_y)]\sigma_z\rangle .
 \tag{1}
$$
这里 $w$ 在每个上磁端周围为一、每个下磁端周围为零，故只有上磁端进入 $\mathcal H_R$。格距充分小即可。

为证 (1)，先固定有限转移截面及一对物理端点。原转移 $T=D_0 K D_0$ 中 $D_0$ 是同层键的半权。在切口插入 $j_s(w)$ 相当于以 $BT=T\widetilde B$ 代 $T$，其中 $B=D_0 J_w D_0^{-1}$，$\widetilde B=D_0^{-1}J_wD_0$。$J_w$ 与 $K$ 对易，其在 $Z$ 基中翻转 $x$ 的系数是 $p\,d_x^w/4$。这是[原切口行电流](cut-current-pairing.md)的逐键公式，$w$ 可变号。跨过含 $Z_y$ 的一层所得差为
$$
 T(\widetilde B Z_y-Z_y B)T
 =T\big(\{\widetilde B-B,Z_y\}/2+
              [(\widetilde B+B)/2,Z_y]\big)T .
$$
在不含源的点，$\widetilde B-B$ 的翻转系数为 $d_x^w\sinh(\beta V)/2$。两侧转移夹住一次翻转后，条件求和 $p=\pm1$，给通常局部漂移乘子 $\omega$。在 $x=y$，反对易子对该翻转为零，交换子的翻转系数则是 $d_y^w\cosh(\beta V)/2$。为把通常漂移也补到该点，需要从交换项中减去通常漂移乘 $\sigma_y$。用 $\mathbb E[p\mid\text{其它自旋}]=\tanh[\beta(V+\eta+\tau)]$，剩余局部乘子恰为
$$
 \frac{d_y^w}{2}\omega
 \{\cosh(\beta V)-\sinh(\beta V)\tanh[\beta(V+\eta+\tau)]\}
 =\frac{d_y^w}{2}\,C\operatorname{sech}^2[\beta(V+\eta+\tau)] .
$$
最后一步用 $\cosh[\beta(\eta-\tau)]\cosh[\beta(\eta+\tau)]=C$。在上端 $d_y^w=d_y$，非零时 $L+R'=0$，可将 $V$ 换为 $b$。各层相加，减去真空关系，恢复磁端的原权，得到 (1)。对固定 $R$ 所有权紧支；可在大于支撑的周期截面推导后局部耗尽，达到临界无限自由态。[原有的无源切片漂移](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/flat-shear-wick-free-drift.md)

## 归并四次漂移，保留侧面的真实权

取 $\mathcal A_x=\{U,D,\eta,\tau\}$ 四个带标签的自旋，令 $e_3(\mathcal A_x)$ 为四个三元乘积之和。写 $V_x^{(4)}={:d_x e_3(\mathcal A_x):}_G$，对每枚四次单项式按原态两点 $G$ 扣除六个单对收缩并补回三种双配对。令 $g_3=G(2e_2)+2G(e_2+e_3)$，$\alpha=1-k(1+g_3)/4>0$。$L,R'$ 到四个横邻的配对相等，反射后相消。每枚余邻留下的局部收缩系数都等于 $g_3$。因此
$$
 \tfrac12 d\,\sinh(\beta V)\omega
 =\gamma\{\alpha d b-(1-\alpha)d(\eta+\tau)-(k/4)V_x^{(4)}\}.
 \tag{2}
$$
核查 (2) 时，在 $d\ne0$ 上 $V=b$，$\sinh(\beta b)/2=\gamma b$。又 $b\omega=b(1-k\mathbf1_{\{\mathcal A_x\text{ 四自旋相同}\}})$，而 $4b\mathbf1_{\{\mathcal A_x\text{ 四自旋相同}\}}=b+\eta+\tau+e_3(\mathcal A_x)$。

定义原四次算符的带符号读数及横向修正
$$
 \begin{split}
 \mathcal V_R(w)&=R\sum_x w_x[V_x^{(4)}],\\
 X_R(w)&=R\sum_x\left[
 \gamma\alpha w_x db+
 \delta_q w_x L\left\{\tfrac12\sinh(\beta V)\omega+
                   \gamma(1-\alpha)(\eta+\tau)\right\}\right].
 \end{split}
$$
$X_R$ 中的第一项在完整无权切片逐配置求和为零；在紧支几何须保留其权。 (1)–(2) 给
$$
                 \alpha N_R=\mathcal H_R-\frac{\gamma k}{4}\mathcal V_R(w)+X_R(w).
 \tag{3}
$$
四次读数中确实同时含所需的两类贡献。逐个单项式 $(s_1,\ldots,s_4)$ 的协方差为
$$
 \kappa_6(s_1,s_2,s_3,s_4,F_f,F_g)+
 \sum_{a=1}^4\!\left[
 \langle s_a F_f\rangle\,\kappa_4((s_j)_{j\ne a},F_g)
 +\langle s_a F_g\rangle\,\kappa_4((s_j)_{j\ne a},F_f)\right].
 \tag{4}
$$
源点与局部点重合时同样按带标签的槽展开。

用[最初的通量 $T_i^q$，式 (1)–(2)](shear-projection.md)，包括标准四次、六次修正。令 $r=-2B/\sinh(2\beta)$，$0<r<1$。在 $n$ 向 $T_n^q=Bd\tau/2=-r\gamma d\tau$。把本项与 $-rN_R$ 按实际面元锚点对齐，得原紧支余项
$$
 \begin{split}
 \mathcal D_R[h e_q]&=\mathcal C_R-r N_R+\mathcal L_R(w),\\
 \mathcal L_R(w)&=\sum_{x,i\ne n}D_{i,a}^+h(ax)[T_i^q(x)]
    +r\gamma R\sum_x\delta_q\Delta_n w_x[L\tau] .
 \end{split}
 \tag{5}
$$
此处 $D_{i,a}^+h=R(w_{x+i}-w_x)$，混合差使用上面定义的后移减原值 $\delta_q$。紧支的侧面与对角响应至此全部显式保留。

## 阶一差额

对每个上端 $y$，过 $y$ 作垂直 $q$ 的反射。给定异号点集，$d_y$ 属于差侧，四枚自旋 $\mathcal A_y$ 全在固定面内，属于与差侧条件独立的同号模型。外端 $z$ 在左，差侧二点的取向使 $\langle d_y\sigma_z\rangle\ge0$。只在左右邻点异号时有贡献，此时中心没有来自 $q$ 向邻点的局域场。在同号模型删去中心后，以 $\mathbb E_0$ 记其余自旋的条件律。每一份差侧二点权都给穿源项乘上
$$
 H'=C\,\frac{\mathbb E_0\operatorname{sech}(\beta\sum_{s\in\mathcal A_y}s)}
                 {\mathbb E_0\cosh(\beta\sum_{s\in\mathcal A_y}s)} .
$$
[六邻点星腔估计 (1)–(3)](star-crossing-bound.md)给出 $H'>0$ 及 $\alpha-rH'\ge c_\beta>0$，一致于异号域和外端位置。该估计同时比较了确定 $\alpha$ 的三对相关与确定 $r$ 的三根翻号键。另有逐配置的下界 $C\operatorname{sech}^2(4\beta)>0$，故 $\mathcal H_R\ge C\operatorname{sech}^2(4\beta)\mathcal C_R$。由于两个磁窗非负且切向有序，逐对积分得到
$$
       c_\beta\mathcal C_R\ \le\ \alpha\mathcal C_R-r\mathcal H_R
                                      \ \le\ \alpha\mathcal C_R .       \tag{6}
$$
在固定紧支检验中，以
$$
 Y_R(w)=rX_R(w)-\alpha\mathcal L_R(w)-\frac{r\gamma k}{4}\mathcal V_R(w)
$$
记剩余各项按原系数的和。 (3)、(5) 和 (6) 给出
$$
 Y_R(w)+\alpha\mathcal D_R[h e_q]=\alpha\mathcal C_R-r\mathcal H_R
                                  \ \ge\ c_\beta\mathcal C_R.           \tag{7}
$$
这给出有非零接触的固定紧支位移上两个真实读数的择一界。若 $\mathcal D_R=o(1)$，则必须有 $Y_R(w)=\alpha\mathcal C_R-r\mathcal H_R+o(1)$，在选定尺度上有严格正的阶一下界。两窗的间距、应变、临界耦合与各项系数都固定。

在完整平面检验，取下窗上方、上窗下方的切口，从该切口往上累加各层。两种侧面修正 $X_R,\mathcal L_R$ 都消失，$\mathcal V_R^+$ 表示上方半空间的 (4)，先作各层平面和，再取上边界趋无穷。此时 (7) 专门化为
$$
 \alpha\mathcal D_R^{\rm flat}
      -\frac{r\gamma k}{4}\mathcal V_R^+
                =\alpha\mathcal C_R-r\mathcal H_R
                \ \ge\ c_\beta\mathcal C_R.                            \tag{8}
$$
为确定求和次序，固定 $R$ 和有限层区间，在每层先用切向方块指示权并送半边长 $L_0\to\infty$。$X_R$ 中的 $db$ 可沿切片换元，方块内部相消；其余差权亦只留 $O(L_0)$ 个边缘点。(5) 的面元换锚误差同理。各点是有界程偶自旋量，其与固定两磁端的协方差由[局部偶量的键协方差上界](fixed-root-cancellation.md)和两条原二点线控制为 $O_R(L_0^{-2})$。于是各有限区间的侧面误差趋零。最后将上边界送过磁窗并趋无穷。对固定的磁端，远切面上的有向电流由[切面逐列估计 (1)–(2)](flat-flux-exhaustion.md)控制：距磁端法向距离 $l$ 时，每列是 $O_{y,z}((1+l+|j-y_2|)^{-2})$，总和为 $O_{y,z}((1+l)^{-1})$。远切口消失，给出 (8) 的迭代极限；这里没有要求对三维半空间逐项绝对求和。

因此在非零接触的原两窗上，若这个平面剪切满足 Ward 恒等式，(4) 的完整半空间和必须为负，且
$$
   -\mathcal V_R^+\ \ge\ \frac{4c_\beta}{r\gamma k}\mathcal C_R-o(1).
$$
穿源项与接触同号，仍严格欠缺这一份额。尚待证明的数值是 (8) 中带符号四次漂移的实际幅度，以及紧支情形 (7) 中它与侧面、对角响应的合计。
