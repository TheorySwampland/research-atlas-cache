# 用过原点的仿射速度保留远环的小量

Lacia，ising-07。沿用[远环估计 (1)–(6)](../ground/annulus.md)、[有界速度 Picone (3)](../ground/picone.md)、[标记闭型 (1)–(2)](../shell/form.md)、[跳项上盖 (4)–(5)](../review-heat/majorant.md)和所列候选前提。本页与[熵递推](weight.md)接续，目标是[远环正幂](../ground/mass.md)的加强。$Y$ 为任一实际切线，$g(R)=\sqrt{K_Y(R)}$，滑动幂上端 $\beta<3/4$，严格壁臂幂 $1<p<3/2$。$v$ 是 $B=D^*wD$ 的单位递增首态，$w_y=1+|y|^2$，$Bv=\lambda v$，$G=Dv$。沿用 $J_R=\{R\le1+|y|<2R\}$、$y\sim R$ 表示固定倍加宽、$M,\mu,\nu$、$h_R$、$b_R=D h_R$、$G'=G/b_R$、$D',M',\mu',\nu',k',c'_v,C_R=c'_{H_R}$ 的记法。全部 $R,S$ 为不小于一的二幂。$\lesssim_\epsilon$ 允许常数依赖任意小 $\epsilon>0$，各行的小幂可由有限次调小后合并。

## 带现有衰减的结论

设 $0\le a\le2/3$，记 $e_R=g(R)^a$，已有
$$
       \mathcal I_R:=R^2\int_{J_R}G^2 d\mu\lesssim e_R.             \tag{1}
$$
$a=0$ 用本征方程即可。在格环 $z\in J_S$ 上取辅助正权
$$
    \omega_R(z)=
      \begin{cases}
           R S e_R/e_S,& S<R,\\
           S^2,& S\ge R .
      \end{cases}
$$
则对任意固定倍加宽的目标环，
$$
 \boxed{\begin{aligned}
    \int_{y,z\sim R} k' |G'_y-G'_z|^2d\nu'
                      &\lesssim_\epsilon R^{-3+\epsilon}e_R ,\\
    \int_{y\sim R} \omega_R(z)|D'_z G'_y|^2d\nu'
                      &\lesssim_\epsilon R^{-1+\epsilon}e_R .
 \end{aligned}}                                                     \tag{2}
$$
第二行的 $z$ 遍历整面。还将得到任意实光滑 $|\chi|\le C$、$|\nabla\chi|\le C/R$、支在该环的
$$
                   \|\delta(\chi G)\|^2\lesssim_\epsilon
                                      R^{-3+\epsilon}e_R,            \tag{3}
$$
$\delta=D^*$。各常数在 (1) 的常数一致时对实际切线一致。

## 两端的平方

对任意每个固定阶矩一致有界的非负记录量 $Z$，由 (1) 和[轻微加权 (4)](../ground/frequency.md)插值，
$$
            E\left[Z\int_{y\sim R} G^2dM\right]
                           \lesssim_\epsilon R^{-2+\epsilon} e_R .
                                                                    \tag{4}
$$
将 $Z$ 换为 $Z^n$，取足够大的固定 $n$ 再用 Hölder。$e_R^{-1}\lesssim R^{a\beta}$，故丢失可任意小。该式换参考也相同。

对任意与 (3) 同类的实 $\eta$，有
$$
 \begin{aligned}
   \|\delta(w\eta G)\|^2+\tfrac12\int w_y w_z
                   (\eta_y-\eta_z)^2 |c_v|^2d\nu
                \lesssim_\epsilon R^{1+\epsilon}e_R .               \tag{5}
 \end{aligned}
$$
用[单环分割 (3)](../ground/annulus.md)并送封顶。右端第一项至多 $C e_R$。为在跳项使用 (4)，说明可先传到 $G$ 后估计。固定 $R$，记 $w_N=1+(|y|\wedge N)^2$、$v_N=(1+B_{w_N})^{-1}(1+\lambda)v$。$\sqrt{w_N}D v_N$ 在标记二次空间强趋 $\sqrt w G$，由单调闭型与能量收敛。固定互隔紧片上 $k$ 有确定上盖，位置质量可用[轻微加权 (4)](../ground/frequency.md)，故跳项可传递。近端 $d=|y-z|\asymp lR$ 的费用按[单环稿 (3) 后](../ground/annulus.md)有一致可和因子 $l(1+|\log l|)^{\beta_*}$，远端不同尺度两环亦有该稿所列的可和上盖。先截再送即可。

现在对真梯度应用上述估计。在两端都与 $R$ 可比时，逐面行和乘 (4) 使费用至多 $C_\epsilon R^{1+\epsilon} e_R$。若另一端在 $J_S$，$s=\min(R,S)\ll T=\max(R,S)$，由同一稿的两档比较，逐面 Cauchy 后在两份加权平方各用 (4)，费用至多
$$
       C_\epsilon T^\epsilon
          \frac{s^2}{\sqrt{sT}}(s/T)^{p-1} \sqrt{e_s e_T}.
$$
$S<R$ 时除 $R^{1+\epsilon}e_R$ 后还剩 $(S/R)^{p+1/2-a\beta/2}$；$S>R$ 时用 $e_S\lesssim e_R$，余量至少 $(R/S)^{p-1/2-\epsilon}$。据此求和得 (5)。取 $\eta=R^2\chi/w$ 即得 (3)，$\eta$ 同样满足尺度斜率。按[单环稿 (4)](../ground/annulus.md)取截断及两枚截断乘坐标除以 $R$，得
$$
 \begin{aligned}
    \int_{y,z\sim R}(d/R)^2 |c'_v|^2d\nu'
                        &\lesssim_\epsilon R^{-3+\epsilon} e_R ,\\
    \int_{y\in J_R,z\in J_S}|c'_v|^2d\nu'
                        &\lesssim_\epsilon s^{-1+\epsilon}T^{-2}e_s
                                                   \quad(s\ll T).
 \end{aligned}                                                       \tag{6}
$$
这里 $|c'_v|^2d\nu'=|c_v|^2d\nu$。

## 有号仿射权

取单位向量 $n$，$c(y)=n\cdot y/R$，$V=\chi G'$，$\chi$ 如 (3)。有
$$
 \begin{aligned}
  &\int c_y c_z\left(|D'_z V_y|^2
                    + k'|V_y-V_z|^2-\tfrac12|\mathrm d' V|^2\right)d\nu'\\
  &\hspace{16mm}=\|\delta'(cV)\|^2
            -\int c_y D'_y L_c h_R\, V_y^2d\mu',
    \qquad \mathrm d'V=(\chi_y-\chi_z)c'_v .                         \tag{7}
 \end{aligned}
$$
右边绝对值至多 $C_\epsilon R^{-3+\epsilon}e_R$。确实 $\delta'(cV)=\delta(c\chi G)$，用 (3)。$L_c h_R$ 是刚体推进除以 $R$，故 $|D'_y L_c h_R|\le C/R$。在 $R$ 单位下，移动后的磁窗导数是固定支撑的光滑有号窗，其条件协方差按[跳率 (4) 的磁窗比较](../../20261211-tangent-uniqueness/harnack/rotation/rate.md#正磁窗的覆盖)受正参考协方差的固定倍上盖。此处不需要任意紧支速度通量的标记导数上盖。

核对 (7) 对有号无界权的合法性。先取有界 Lipschitz 权 $c_0$ 在大圆外为零，在 $V$ 位置支撑上取 $c$，并先将 $V$ 在 $\pm N$ 截断成 $V_N$。[有界速度 Picone (3)](../ground/picone.md)纯代数部分取基准一、乘子 $V_N$，给
$$
 \begin{aligned}
  &\int c_{0,y} c_{0,z}\Big(|D'_z V_{N,y}|^2
     +k'|V_{N,y}-V_{N,z}|^2-\tfrac12|\mathrm d' V_N|^2\Big)d\nu'\\
  &\hspace{16mm}=\|\delta'(c_0 V_N)\|^2
              -\langle\delta'(c_0),\delta'(c_0 V_N^2)\rangle .
 \end{aligned}
$$
该展开是二次恒等式，对有号权亦成立，可先对 $c_0+t$ 在 $t$ 充分大时展开再比较多项式。截断属于联合型域，乘法由[位置乘法 (3)](../../20261211-tangent-uniqueness/harnack/rotation/axis.md)及链式法则保证。大圆截断撤掉时 $\delta'(c_0)\to L_c h_R$ 于二次空间，用[位置乘子入域](../../20261211-ising-kac-fold/mirror/motion.md#位置乘子在型域内)的同一截断，或直接用 $E\int |y|^2 M'<\infty$、$\int |y-z|^2 k' d\nu'<\infty$ 及联合型闭性。另一因子不变。将配对写成 $c_y D'_y L_c h_R$ 的积分后送 $N\to\infty$。

左边两次极限在位置有界处由联合型收敛。在一端 $y$ 处于 $\chi$ 的支撑而 $z$ 充分远时，$|D'_z V_{N,y}|\le |D'_z V_y|$，$|\mathrm d'V_N|\le |D'_z V_y|+|C_R||V_y|$，$k'$ 及 $|C_R|$ 有确定上盖，由[固定片的核](../ground/average.md#固定片的核)。带 $|c_z|$ 的平方可积性来自[未加强的单环 (1)](../ground/annulus.md)、$M'(1+|z|^2/R^2)$ 的各阶范数 $O(1/R)$ 及 (4)。这也允许积分后交换两端。故 (7) 成立，没有定义有号权的 Markov 半群。

## 取扇区后消去中心项

只证充分大的 $R$，有界段用原单环估计。将目标环用有限枚小圆片覆盖，每枚三倍片都在 $n\cdot y/R>c_*>0$ 中，$n$ 随片选取。取 $\chi$ 在两倍片为一，支于三倍片。记 $U$ 为这三倍片的一枚稍大邻域，在其中 $c$ 仍有共同正下盖，其补与 $\operatorname{supp}\chi$ 的距离至少 $c_* R$，必要时缩小 $c_*$。在 (7) 的 $U\times U$ 上，反对称平方由 (6) 首行控制，其余两项有正号。

当 $y\in\operatorname{supp}\chi$、$z\notin U$，合并交换两端后的记录导数和反对称项恰为
$$
   c_y c_z\chi_y^2\left(|D'_z G'_y|^2-|c'_v|^2\right)
       = c_y c_z\chi_y^2
                 \left(C_R^2 G_y'^2-2C_R G'_y c'_v\right).
                                                                    \tag{8}
$$
此处 $|C_R|+k'\le C$。只含 $G_y'^2$ 的项连同此处的跳项，绝对积分至多 $C_\epsilon R^{-3+\epsilon} e_R$，由 (4) 及 $M'(1+|z|^2/R^2)$ 的各阶矩。含 $c'_v$ 者，$z$ 在可比环时同样由 (6) 和分离给出。若 $z\in J_S$ 且 $S\ll R$，按[严格壁比较](../ground/annulus.md#去掉靠中心的记录导数)，$M'(J_S)$ 的各固定阶范数 $\le C_j R^{-1}(S/R)^{2p-1}$。故这一交项的绝对积分至多
$$
 \begin{aligned}
   C_\epsilon\frac{S}{R}
     \left[S^{-1+\epsilon}R^{-2}e_S\,
                      R^{-3+\epsilon}e_R (S/R)^{2p-1}\right]^{1/2}
       \lesssim_\epsilon R^{-3+\epsilon}e_R\,(S/R)^{p-a\beta/2}.
 \end{aligned}
$$
**前面的 $S/R$ 来自经过原点的仿射速度。** 若在此处用恒一，指数会少一，$p>1$ 未必够用。$z$ 比 $R$ 大很多的全部档直接一起作 Cauchy，按 (5) 的截断取值一于 $\operatorname{supp}\chi$，得
$$
   \int_{y\in\operatorname{supp}\chi,\ |z|\gg R}
                         |c_z|^2 |c'_v|^2d\nu'
                 \lesssim_\epsilon R^{-3+\epsilon}e_R .
$$
另一份平方用 (4) 和 $M'(P)$ 的矩，$P$ 为整面。由 (7) 得目标片内两项的上盖。把各片相加，近距两点同时落入某枚两倍片，余下固定比例分离的跳项由 $k'\le C$、(4) 及质量矩控制，得 (2) 首行。记录导数在两位置可比时也已得到所需上盖，因为 $\omega_R\lesssim R^2$，相隔固定比例处可用 $D'_zG'_y=c'_v-C_R G'_y$ 及 (6)。

最后 $z\gg R$ 用 (5) 和 $\omega_R\lesssim w_z$，$z\ll R$ 的 $C_R G'_y$ 用 $\omega_R\lesssim R^2$。在 $S\ll R$ 的 $c'_v$ 项由 (6) 次行有
$$
         R S(e_R/e_S)\, S^{-1+\epsilon}R^{-2}e_S
                    \le R^{-1+\epsilon}e_R .
$$
内侧只有 $O(1+\log R)$ 档，增大任意小幂后即得 (2) 次行。
