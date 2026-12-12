# 近平片上的局部最优性

**条件证明，ising-c4-05。** 用[周期值](period.md)、[平片传递 (1)–(4)](flat.md)与[体积惩罚 (1)](penalty.md)。这里允许 $\lambda=1$。令 $\delta=1-\lambda$，对有限非负整数模板 $v$ 写
$$
  V(v)=c_0\sum v_i,\quad C_a(v)=a^{-3} C(v^{(a)};0),\quad
  F_t(v)=B_a(v)-t B_b(v)-(1-t)V(v) .
$$
在 $0<\lambda\le1$ 下，给定一个周期 $P$ 的深度图 $h$，假设变动后目标 $\mathcal F$ 的增益不超过 $\mathcal E\ge0$。只需在下面所用的局部替换中有此上界。若 $\lambda=1$，可有无穷深列，按[周期稿](period.md)取极限。

设 $P\ge 4r$，$D_r(i)$ 中惩罚权恒为 $w$，有整数 $h_*$ 使
$$
                     |h_j-h_*|\le e\quad (j\in D_r(i)).
$$
把该片和所有周期副本改为 $h_*$ 得 $\widehat h$。对两种倍率，在对应中心定义
$$
 A_a=A_{ai}(-\widehat h^{(a)}),\qquad
 A_b=A_{bi}(-\widehat h^{(b)}),\qquad L=A_a+\lambda A_b+\delta w .
$$
右边记号来自[平片稿](flat.md)，其自变量是向上高度。固定足够小 $c>0$，取 $1\le s\le cr$。对任意支撑在 $D_s(i)$、$0\le v\le s$ 的模板，
$$
 \begin{split}
  A_a B_a(v)-\lambda A_b B_b(v)-\delta w V(v)&\le CLs^3\zeta,\\
  A_a C_a(v)-\lambda A_b C_b(v)-\delta w V(v)&\ge-CLs^3\zeta,\\
 \zeta&=(s/r)^\beta+\frac{e r^2}{s^3}+\frac{\mathcal E}{L s^3}.
 \end{split}                                                       \tag{1}
$$
$\beta>0$ 为[平片 (2)](flat.md)中的指数。下文只考虑 $\zeta$ 充分小，其余情形可直接用单盒上盖。

## 整平费用

取固定小 $\eta>0$，先只将 $D_{\lfloor\eta r\rfloor}(i)$ 及其副本改成 $h_*$，记为 $h^0$。则
$$
           |b_{P,a}(h)-b_{P,a}(h^0)|\le C A_a e r^2.                \tag{2}
$$
确实，片内用向上高度的下、上常数 $-h_*-e,-h_*+e$ 夹住两个图，片外仍保留原值。按次模，升高片内 $2e$ 的增量，至多为从 $-\widehat h-e$ 作同一增量的成本，因为此后者片外更低。后者已在半宽 $r$ 平片内。应用[平片 (3)](flat.md)，初始标定精确为 $A_a$。宽 $O(ar)$、高 $2ae$ 的平壁薄片容量至多 $C a^3 e r^2$，可直接用[柱并 (2)](../hull.md)。同理控制 $b$ 项。体积项的差至多 $C\delta w e r^2$。

在 $h^0$ 上插入 $+v$ 或 $-v$，均为周期重复。其标定和 $A_a$ 的相对差至多 $C(e/r)^\beta$，用[平片 (2)](flat.md)。再应用[平片 (3)](flat.md)，把两个插入放进极值不等式并使用 (2)，就得 (1)。模板扩成格胞后半宽至多 $a(s+1)$，可缩小 $c$ 以留出余量。

更一般地，若已知存在一张在 $D_{\eta r}$ 恰平的 $h^0$ 使
$$
          \mathcal F(h)-\mathcal F(h^0)\le \mathcal E_0 ,
$$
就可直接从 $h^0$ 插入。此时 $A_a,A_b$ 改用 $h^0$ 的标定，(1) 中删去 $e$ 项，$\mathcal E$ 换成 $\mathcal E+\mathcal E_0$。因此只需在目标差额中近于平整，无须原图逐点平整。

## 两向的薄片测试

令 $v=m\mathbf1_{D_s(i)}$，$1\le m\le s$。有一致估计
$$
 \left|\frac{B_a(v)}{V(v)}-1\right|
 +\left|\frac{C_a(v)}{V(v)}-1\right|
       \le C (m/s)\log(2+s/m).                                     \tag{3}
$$
第一项用[周期稿 (1)](period.md)取 $n=1$，方片重排正好填满平面。第二项用同一证明，改为补正钉而非撤正钉，交叉项变为非正，绝对值上盖不变。

把正负两向都用于 (1)，除以 $V(v)\asymp m s^2$。取 $m=\lceil s\sqrt{\zeta}\rceil$，得到
$$
      |A_a-\lambda A_b-\delta w|\le C L\,\xi^{1/3},\qquad
                  \xi=\zeta+s^{-1}.                                \tag{4}
$$
所以 $\xi$ 足够小时 $A_a\asymp L$。定义 $t_*=\lambda A_b/A_a$，则
$$
 \boxed{\quad
 \begin{aligned}
   t_*&=1-\delta w/A_a+O(\xi^{1/3}),\\
   F_{t_*}(v)&\le C s^3\xi^{1/3},\\
   C_a(v)-t_* C_b(v)-(1-t_*)V(v)&\ge -C s^3\xi^{1/3}.
 \end{aligned}
 \quad}                                                            \tag{5}
$$
后两式重新适用于 (1) 中所有模板。若 $\lambda=1$，$t_*$ 趋于一。若 $w=1$ 且 $h_*$ 是全图最浅深度，GHS 给 $A_a\ge1$。这时 $t_*\ge\lambda-O(\xi^{1/3})$，由 $V(v)\ge B_b(v)$ 得 $F_\lambda(v)\le C s^3\xi^{1/3}$。所以任何在这档尺度能保持 $F_\lambda(v)\ge c s^3$ 的模板都排除这种近平片。

若 $h_*$ 是**最深**深度，反向只有 $A_a\le1$，故 $t_*$ 可以低于 $\lambda$。此时 (5) 不能直接排除 $F_\lambda(v)>0$。另外，(5) 检验的是相同倍率 $a,b$ 下、能够放进这档尺度的模板。宏观模板在任意更小尺度是否仍有正差额尚需证明。
