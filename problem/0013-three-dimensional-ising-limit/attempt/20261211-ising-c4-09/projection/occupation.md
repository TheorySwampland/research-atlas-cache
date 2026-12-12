# 穿根数相同的对数区间只能承担有界磁荷增益

Lacia，ising-max-09。候选。用 01 [截顶传递 (3)–(5)](../../20261211-c4-01-dilation-order/covariance/cap.md)（4bd22e4e）、[补窗 (3)](../../20261211-c4-01-dilation-order/audit/angle.md)（545845c2）。后者 (1) 在任意多近排名后留一条空隙。以下允许完全没有空隙，并只数两场**是否**有计数差。穿根数不分支撑位置，不能将本页的对数长度看成空间尺度长度。

## 截顶与区间

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。取两枚实际磁切线的正倍数 $X,Y$，二点根全尺度双向可比。对非负非零光滑紧支体窗及全部正排名写
$$
 M(c)=\sup_{f,j:F_Y(f)\le c\lambda_{j,Y}(f)}
                        \lambda_{j,X}(f)/\lambda_{j,Y}(f).
$$
取单位使 $M(1)=1$，假设 $b=\sup_f F_Y(f)/F_X(f)>1$。任选 $1<c<\infty$，按 01 截顶稿取 $X/M(c),Y$ 的任一共同短距对 $Z,W$，可用共同正单位、共同伸缩和非零闭包。**$Z$ 已含 $M(c)$ 的调整**。取非负有界紧支体窗 $f$，$F_W(f)=1$，记
$$
 S_U(z)=J_U(f/(1+z)),\qquad
 N_U(s)=\#\{j:1-\lambda_{j,U}(f)<s\}\qquad (U=Z,W).
$$
$S_U$ 在根后按实亚纯延拓。令 $0<u<v\le(c-1)/(c+1)$ 及
$$
                 D=\int_u^v \mathbf1_{N_Z(s)<N_W(s)}\frac{ds}{s}.
$$
则
$$
     \boxed{\quad \log\frac{S_W(u)}{S_W(v)}\le C_b(1+D) .\quad}     \tag{1}
$$
常数只读 $b$ 的离一下界，不依赖 $c$、排名总数、宿主、物理单位及磁谱权。若在整段上穿根数一致，磁荷在这段根前退步中只长固定倍。即使两场各穿过许多根，同一结论仍适用。

由补窗 (3) 及截顶传递，对 $0<s\le v$ 有
$$
 \begin{aligned}
 &N_Z(s)\le N_W(s),\qquad S_Z(s)\le S_W(s),\\
 & N_Z(s)=N_W(s),\quad -S_W(-s)>S_W(v)
            \quad\Longrightarrow\quad
           -S_Z(-s)\ge b\,[-S_W(-s)] .                             \tag{2}
 \end{aligned}
$$
略去离散的根、零点。确实 $1-s>1/c$，$c(1-s)-1\ge v$ 给退步读数至多 $S_W(v)$，用反向宏观全部首根，调整单位后的反向比 $b M(c)\ge b$。正半轴的磁荷序也可对全体 $s>0$ 用。由光滑窗到体窗取有界密度、共同紧支逼近，保持严格非根及计数。上游所需的实点读数用单腿正分式或分子分母分别传递。

## 磁荷对数

由 01 [单腿谱的记号](../../20261211-c4-01-dilation-order/audit/angle.md)，$S_U$ 是正测度 $\pi_U$ 的 Stieltjes 变换
$$
        S_U(z)=\int_{[0,2]}\frac{d\pi_U(r)}{z+r}.
$$
对这种函数 $S$ 也允许加非负常数。置 $\xi(r)=\mathbf1_{S(-r)<0}$，略去零点、极点和唯一可能的谱聚点 $r=1$。则
$$
 \begin{aligned}
 \log S(x)-\log S(y)
    &=\int_0^\infty\left(\frac1{x+r}-\frac1{y+r}\right)\xi(r)\,dr
                                                &&(x,y>0),\\
 \log|S(-s)|-\log S(s)
    &=\operatorname{pv}\int_0^\infty
              \left(\frac1{r-s}-\frac1{r+s}\right)\xi(r)\,dr .       \tag{3}
 \end{aligned}
$$
有限谱由极零交错逐段积分，末段可以延至无穷。一般情形把聚点附近的谱集中到聚点，其余保留，$\xi$ 几乎处处收敛，第一式由支配收敛。第二式在 $0<s<1$ 的每个非零非极点附近可用固定区间，符号恒定且截断时最终相同，故可传主值。

取 $S=S_W$，$B=S_W(v)$，则低于阈值的负值段只付常数，
$$
 \int_0^v \mathbf1_{-B\le S_W(-s)<0}\frac{ds}s
   \le 2\int_0^\infty
     \left(\frac1s-\frac1{s+v}\right)(\xi_W-\xi_{W+B})(s)\,ds
       \le 2\log 2 .                                                \tag{4}
$$
$\xi_{W+B}$ 对应 $S_W+B$。用 (3) 首行取 $x\downarrow0,y=v$，被积差非负。这个步骤避免对外侧根群或退步分母另收费。

## 用一份有界原函数支付相位差

改写为 $t=\log s$，$I=[\log u,\log v]$，并记
$$
  A(t)=\log(S_W(e^t)/S_Z(e^t))\ge0,\qquad
  h(t)=\xi_W(e^t)-\xi_Z(e^t),\qquad
  k(t)=\frac{e^t}{(1+e^t)^2}.
$$
$h=h_+-h_-$ 取值 $0,\pm1$。由 (2)、(4)，
$$
       \int_I h_+\le D+2\log 2 .
$$
由 (3) 首行，$A'=-k*h$，$k$ 偶，质量一，故 $|A'|\le1$。取 $w=(1+A)^{-2}$，有
$$
       \int_I w|h|\le C(1+D).                                      \tag{5}
$$
确实，卷积 $k*h_+$ 在 $I$ 的积分至多 $\int_I h_++C$，区间外按指数尾积分。又 $\int_I w A'$ 是 $A/(1+A)$ 的端点差。于是 $\int_I w(k*h_-)\le C(1+D)$。去掉 $I$ 两端各一单位，在任一剩余点的一单位邻域，$w$ 双向可比，$k$ 在单位内有正下盖，换序得 (5)。

记 $K h(t)=\operatorname{pv}\int h(t+z)\,dz/\sinh z$。由 (3) 次行，
$$
       \log\left|\frac{S_W(-s)}{S_Z(-s)}\right|= A(t)+K h(t) .
$$
这里有局部加权估计
$$
          \int_I w|K h|^2\le C\left(1+\int_I w|h|\right).           \tag{6}
$$
给出细节。$|z|\le1$ 部分对整轴 $L^2$ 有界，因减去 $1/z$ 后可积，截断的 $1/z$ 乘子由正弦积分一致有界（在一以前直估，以后分部积分）。把 $I$ 按单位区间分割，在每个区间只看扩一单位的输入，$w$ 在扩大区间可比，$|h|^2=|h|$，求和用有界重叠。外于 $I$ 仅付端点固定宽度。$|z|>1$ 部分先用 Cauchy 不等式把平方移入带 $C e^{-|z|}$ 的积分。两点均在 $I$ 时 $w(t)/w(t+z)\le(1+|z|)^2$，输入在 $I$ 外时直接用 $w,|h|\le1$ 按至边界距离积分，得 (6)。

凡 $s\in[u,v]$，$\xi_W(s)=1$，除去 (4) 和计数不同的段，(2) 迫使 $|K h(t)|\ge A(t)+\log b$。故由 (5)–(6)
$$
             \int_I \xi_W(e^t)\,dt\le C_b(1+D).
$$
最后 (3) 首行给 $\log(S_W(u)/S_W(v))=\int_I(k*\xi_W(e^\cdot))(t)dt$，外侧仍只付常数，得 (1)。证明中没有假定 $S_Z(v)$ 与 $S_W(v)$ 双向可比。
