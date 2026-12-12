# 周期长柱上两条长磁腿在扩散时间内相碰

用[单粒子热核](heat.md)的条件与记号，$a,M=b/a\to\infty$，短周沿旋转不变的实际磁切线。令 $u,v$ 为两枚起点，时间都在 $[-a(\log M)^B,0]$，长轴相距至多 $a(\log M)^B$，$B$ 任意固定。令 $w,d$ 为两枚终点，时间在 $[c_0a M^2,C_0a M^2]$，空间位置任意。取 $U=-\kappa_4/2$。对任意固定 $N$ 有
$$
  0\le 1-\frac{U(u,w,v,d)}{G(u,w)G(v,d)}
                                     \le C_{N,B}(\log M)^{-N}.       \tag{1}
$$
把 $w,d$ 对调也成立，故 $\operatorname{Cov}(\sigma_u\sigma_v,\sigma_w\sigma_d)$ 比两条长腿之积至少再小任意给定的对数幂。起点重合或终点重合时分离率本为零。

用[近端融合](../higher/fusion.md)的 (3)–(6)。那里证明的有限图恒等式和上界在周期柱上按纵向自由耗尽使用，每次只需有限时段的站点。以下涉及完整分量的期望都可如此取极限。关键差异有两处。以整张横截面上的时间条替代径向多壳，二访误差可降为时间倒数。另将早端删簇后的平均磁腿在未来作一次谱投影，使扣除量在固定宽的扩散区内仍有固定比例。

## 全横截面的访问量

记 $J=Aa^2q$，$W(i,j)=e^{m(t_j-t_i)}G(i,j)/J$，删域时仍用同一归一，记 $W_T$。对任意四点写
$$
 \mathcal U_T(i,j;k,l)=e^{m(t_j+t_l-t_i-t_k)} U_T(i,j,k,l)/J^2,\qquad
 \mathcal F(i,j;k,l)=W(i,j)W(k,l)-\mathcal U(i,j;k,l).
$$
$\mathcal U_T$ 的指数由两起点和两终点决定。对固定终点时间 $t_w,t_d$ 定义
$$
                  P(t_w,t_d)=\sum_{w,d}\mathcal F(u,w;v,d).
$$
这里与以下未特别指定的端点求和只在该张时间层上进行。$0\le P\le C$。交换起点及相应终点时，允许把两起点的名字互换。

在磁腿 $i\to j$ 上使用[近端融合 (3)](../higher/fusion.md)的有源加真空完整根 $K\sim Q_{ij}$，让 $j$ 在时间 $t_j$ 的整层上以 $W(i,j)$ 加权，暂不归一。对 $I_s=[as,2as]\cap\mathbb Z$ 写
$$
                O_s(K)=\frac{1}{J|I_s|}
                     \sum_{t_x\in I_s}\sum_x \mathbf1_{\{x\in K\}} .
$$
当 $t_i\le0,\ t_j\ge3as$ 时，
$$
             \sum_j W(i,j) E_{Q_{ij}}(O_s-1)^2\le C/s.             \tag{2}
$$
由单访公式和[热核的行和](heat.md)，总质量和一次矩都是 $1+O(e^{-cs})$。二访上盖在顺序 $i\to x\to y\to j$ 时是 $W(i,x)W(x,y)W(y,j)$，全层求和后至多 $1+O(e^{-cs}+e^{-c|t_x-t_y|/a})$。逆序用反向行和，只余指数小项。同一时间的两项均有常数上盖，故时间平均给 (2)。二访若重合，保留中间零距的 $G(x,x)=1$ 即可。

## 三段时间条

写 $n=\min(t_w,t_d)/a\le C_0 M^2$，只在 $n\ge(\log M)^{K_0}$ 时做下一步，$K_0$ 依 $B$ 取足够大。取任意固定 $0<\eta<1/4$，令
$$
               X=n^{1-\eta},\qquad Y=n^{1-2\eta/3},\qquad
               Z=n^{1-\eta/3}.
$$
用 $\mathbb A_x,\mathbb A_y,\mathbb A_z$ 分别表示在 $I_X,I_Y,I_Z$ 上的时间平均。记 $K$ 为 $uw$ 根，$L$ 为 $vd$ 根。对两根分离的记录，用 $O_X(L)O_Y(L)\ge1-(1-O_X)_+-(1-O_Y)_+$，分离边际由完整 $Q_{vd}$ 上盖，故 (2) 使误差为 $O(X^{-1/2})$。先固定 $K$，在删域对 $L$ 用二访上盖，把中段换回原图。逆序总量为 $O(e^{-cY})$。得到
$$
 P(t_w,t_d)\le
 \mathbb A_x\mathbb A_y\sum_{x,y,w,d}W(u,w)W(v,x)W(x,y)W(y,d)
      E_K[L_K(v,x)L_K(y,d)]+O(X^{-1/2}),
$$
$L_K(i,j)=G_{H-K}(i,j)/G(i,j)$。用[近端融合 (5)](../higher/fusion.md)把 $vx$ 根 $R\sim Q_{vx}$ 先揭，记 $T=H-R$。错配的两项分别用 $W(v,y)W(x,d)$、$W(v,d)W(x,y)$ 替换 $W(v,x)W(y,d)$，均还带 $e^{-2m(t_y-t_x)}$。其余两腿保留，按行和求和。重边的平方和用行和乘最大项后至多多出 $C M$，由 $Y\gg\log M$ 吸收，误差至多 $C e^{-cY}$。留下
$$
 \begin{split}
   P(t_w,t_d)&\le D_0-
     \mathbb A_x\mathbb A_y\sum_{x,y} W(v,x)W(x,y)
        E_R\!\left[\sum_{w,d}\mathcal U_T(u,w;y,d)\right]
                                             +O(X^{-1/2}),\\
        D_0&=\mathbb A_x P(t_w,t_x)
          =\mathbb A_x\sum_x W(v,x)E_R\sum_w W_T(u,w).
 \end{split}                                                       \tag{3}
$$
第一项连同 $O(e^{-cY})$ 用的是 $W_T(y,d)\le W(y,d)$，再对 $d,y$ 依次求和。这里没有把两次同一根的期望拆成乘积。

## 余图中的共同访问

以 $u$ 的长坐标为零。取
$$
      \mathcal Z=\{z:t_z\in I_Z,\ d_b(y_z,0)\le a\sqrt Z\},\qquad
       h=(a^2\sqrt Z)^{-1},\qquad V=|\mathcal Z|\asymp a^3 Z^{3/2}.
$$
$y_z$ 是站 $z$ 的长坐标。先限 $d_b(y_y,0)\le a\sqrt Z$，称为好 $y$。由[热核 (4)](heat.md)，在权 $W(v,x)W(x,y)$ 下坏 $y$ 的总量至多 $C Y/Z$，用长坐标三角不等式及起点的约束。对好 $y$，
$W(u,z),W(y,z)\asymp h$，两条出腿的全层行和接近一。设
$$
 \begin{split}
   F_R&=\frac1{V h}\sum_{z\in\mathcal Z} W_T(u,z),\\
   E_R'&=\frac1V\sum_{z\in\mathcal Z}
      \left[\frac{W(y,z)-W_T(y,z)}h+
             \sum_{i=w,d}\sum_{\text{第 }i\text{ 层的 }l}
                                  (W(z,l)-W_T(z,l))\right].
 \end{split}
$$
$i=w,d$ 表两个目标层，即使重合也计两次。对[定端反泡 (6)](../higher/fusion.md)取 $\mathcal Z$ 的指标，在 $w,d$ 上以 Cauchy 求和，得到
$$
            \sum_{w,d}\mathcal U_T(u,w;y,d)
                            \ge c F_R-C E'_R .                     \tag{4}
$$
具体地，先将共同站和 $A$ 乘 $e^{m(t_w+t_d-t_u-t_y)}/J^4$，其求和为
$$
 \sum_{z\in\mathcal Z} W_T(u,z)W_T(y,z)
               \left(\sum_w W_T(z,w)\right)\left(\sum_d W_T(z,d)\right)
                       \ge c V h^2(F_R-C E'_R)_+ .
$$
反泡分母的每个二访和相应乘 $e^{m(t_w+t_d-t_u-t_y)}/J^6$。保留唯一来自 $u$ 的腿，来自 $y$ 的腿用 $C h$，出腿求和用常数。两条中间腿在任意方向至多用 $e^{2m|t_z-t_{z'}|} G(z,z')^2/J^2$，所以[热核 (5)](heat.md)给分母总和至多 $C V h^2 F_R\sqrt Z/a$。$V h^2\asymp\sqrt Z/a$，平方相除得 (4)，$F_R=0$ 时直接成立。

$E'_R$ 的平均至多 $C e^{-cY}$。例如
$$
 W(v,x)E_R[W(y,z)-W_T(y,z)]
     \le e^{-2m(t_y-t_x)} W(v,y)W(x,z)
$$
由删根和交叉配对。乘 $W(x,y)$ 后先求 $x$，用 $W(x,z)\lesssim h$ 和反看横向的行和，再求 $y$。对 $z\to l$ 改用
$e^{-2m(t_z-t_x)}W(v,z)W(x,l)$，先求 $l,y$ 再求 $x$。最后这一步对 $x$ 只用格点数 $ab$，与 $W(v,z)\lesssim h$ 合计至多多出 $CM$，已由 $Y\gg\log M$ 吸收。$F_R$ 有常数上界。故 (3) 中扣除量至少
$$
          c\,\mathbb A_x\sum_x W(v,x) E_R F_R -C Y/Z .              \tag{5}
$$

## 把全层质量送进固定宽的扩散区

固定 $t_x$。对 $t>t_x$ 及该层上的 $z$ 作
$$
       f_t(z)=\sum_x \mathcal F(u,z;v,x)
                  =\sum_x W(v,x) E_R W_T(u,z).
$$
它非负且 $\le C W(u,z)$。若 $t_*= \lceil4aX\rceil$，则对长向 Fourier 变换（短向直接求和），$t\in I_Z$ 或 $t=t_w$ 时
$$
 \widehat f_t(k)=
   e^{-(t-t_*)[E_{a,b}(k/a)-m]}\widehat f_{t_*}(k)+O(M^2 e^{-c t/a})
                                                 \quad(|k|\le\epsilon). \tag{6}
$$
其余频率只有误差项，此处不对全部频率作无权误差求和。

为验证 (6)，在[两份独立自旋](../box/sector.md)中取 $S=(\sigma-\tau)/2$、$T'=(\sigma+\tau)/2$。未加权的分离量正是 $4 E[S_u T'_v T'_x S_z]$。最后一段沿单副本奇空间传播，因为 $S_z$ 是两副本单自旋之差。投影到低动量带以外，在 $t_*$ 以后有额外 $e^{-c(t-t_*)/a}$。在起点至 $t_x$ 之间留出长度 $a$ 的平滑区。设两起点时差为 $\ell$，较晚在零时或更早。两枚不同副本的起点各自经 $a$ 步后有二范数 $O(g)$，同副本的部分在两副本作差时去掉常数。其二范数平方至多 $C q^2$，因为它等于两个镜像时空对的协方差，由两条长度至少 $2a$ 的腿乘积上盖。故平滑起点的二范数为 $O(q)$。中间 $T'_x$ 的两侧各留 $a$ 步，用[夹层估计](analytic.md)的 $O(g)$ 算子范数，末点平滑给 $O(g)$。因而每个 $x,z$ 项的误差在除 $J^2$ 后至多 $C a^{-4}e^{C X-c(t-t_*)/a}$。$Z/X\to\infty$，求两层总和即为 (6)。相同证明对低带投影外余项可在空间核上逐点使用，无须对高频数目付费。具体地对每个长坐标，把末点的短坐标及 $x$ 求和，误差至多 $C M a^{-1}e^{-ct/a}$。

由 (4) 所用的热核二阶矩，
$$
       |\widehat f_{t_*}(k)-\widehat f_{t_*}(0)|\le C |k|\sqrt X.
$$
又 $\widehat f_{t_*}(0)=P(t_w,t_x)+O(M^2 e^{-c n})$，用 (6) 在 $t_w$ 的零频。将 (6) 逆变换，仅对低带求和，按[热核 (3)](heat.md)相同的高斯比较，在 $t\in I_Z$ 有
$$
 \sum_{\text{短坐标}} f_t(z)
  =\frac{P(t_w,t_x)}{b}
        H_{D_a(t-t_*)/(aM^2)}(y_z/b)
       +O\left(\frac{\sqrt{X/Z}+Z^{-1}}{a\sqrt Z}\right).
$$
主核在所取长坐标区间的总量有固定正下界。求和再用 $V h\asymp a Z$ 得
$$
     \mathbb A_x\sum_x W(v,x) E_R F_R
                        \ge c D_0-C(\sqrt{X/Z}+Z^{-1}).
$$
这一步只对删根平均后的传播作谱分解，从未假定每张删图的扩散常数相同。

## 迭代与固定末点

由 (3)–(5)，有不随 $\eta$ 改变的 $\rho<1$ 及某个 $\delta(\eta)>0$，使
$$
             P(t_w,t_d)\le \rho\mathbb A_x P(t_w,t_x)+C n^{-\delta(\eta)}.
                                                                    \tag{7}
$$
取 $\eta$ 足够小，再取 $K_0$ 足够大。在 $n\asymp M^2$ 出发，迭代至 $n<(\log M)^{K_0}$。每次 $n$ 至少仍为前一步的 $n^{1-\eta}$，所以步数至少为
$(\log\log M-\log\log\log M-O_{K_0}(1))/|\log(1-\eta)|$。尾项乘 $\rho$ 的该次幂，能小于任意指定的 $(\log M)^{-N}$。全部迭代误差至多 $C(\log M)^{-\delta K_0}/(1-\rho)$，同样可行。

最后在时间 $t_j\asymp a M^2$、**固定**末点 $j$ 的一条腿上，取 $O$ 为 (2) 的时间条改至 $[t_j/3,2t_j/3]$ 的版本。仍有 $E_{Q_{ij}}(O-1)^2\le C/M^2$。具体地，一访的行卷积 $(W_{t_x-t_i}*W_{t_j-t_x})(j-i)$ 除以端点核，与一相差 $O(M^{-2})$。因为 (2) 所用[低带式](heat.md)在每个低频多出 $A_{a,b}(k/a)/A=1+O(k^2+e^{-cM})$，两外段均有 $cM^2$ 的缩放时间，逆变换用 $e^{-cM^2 k^2}$ 求和。分母由[热核 (3)](heat.md)至少为 $c/(ab)$。二访顺序同理，中段的 Fourier 乘子若间隔为 $l$，误差多出 $C e^{-cl/a}$，短间距只用行和上盖。两外段的高带误差可先对其中一条用逐点界，其余用行和，或在谱上对非负权用总质量界。逆序同样用 $e^{-cl/a}$。时间平均证明所称方差。

在分离事件上于 $uw$ 腿插入 $O$，误差至多 $C/M$。先揭 $vd$ 根，在余图中用单访公式，上盖从访问点至 $w$ 的腿以 $C/(ab)$，除以 $W(u,w)\gtrsim1/(ab)$。因此固定端点的分离率至多
$$
         \frac{C}{M}
           +\frac{C}{W(v,d)}
                \mathbb A_{x'}\sum_{x'}\mathcal F(u,x';v,d).
$$
对后项逐个 $x'$ 在 $vd$ 腿重复，额外误差求和只用 $\sum_{x'} W(u,x')\le C$。留下 $C$ 乘两层均已求和的 $P$ 在可比扩散时间的平均。由 (7) 后的结论得到 (1)。
