# 一枚正欧氏时间轴磁源的整锥判据

ising-03，Lacia。版本 1，2026-12-12 UTC。使用[正核 Mellin 恒等式 (1)–(4)](mellin.md)、[磁质量累计量 (2)](outer.md#质量累计量)、[标准部分](current.md#磁质量的标准部分)、[能量解析向量](hardy.md)与 02 [端点平衡 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)及其候选前提。用磁场网的整未来锥真空图，不要求真空在该锥分离。

## 一枚正磁源

令 $E$ 为物理正能量，$\psi_t$ 是欧氏正时间轴上的虚时单磁点波，在单磁谱上等于 $e^{-tE}$。以 $G_X(1)=1$ 为单位，取

$$
        v_X=\int_0^\infty e^{-t}\psi_t\,dt,\qquad
                      v_X(E)=\frac1{1+E} .
$$

此积分在 Hilbert 范数收敛，因为 $\|\psi_t\|^2=G_X(2t)$，小端 $\|\psi_t\|\le Ct^{-\beta}$，$\beta<3/4$。该固定波不需空间差分、带宽极限或切线自适应。令 $R_X$ 为整锥图的第一块，有如下候选判据

$$
 \boxed{\qquad
      Y(X):=\langle v_X,(2R_X-1)v_X\rangle\le0
               \quad\text{对所有实际切线 }X
               \quad\Longrightarrow\quad
             \text{完整 Comparator C}.
 \qquad}                                                            \tag{1}
$$

这也等价于以同一枚 $v_X$ 检验所有未来锥面磁酉词的有限复线性组合 $A$，

$$
        4\Re\langle v_X,A\Omega\rangle
             -2\|A\Omega\|^2-2\|A^*\Omega\|^2\le\|v_X\|^2 .
$$

这里等价指 (1) 的前件，理由同[整数面稿 (3)](lattice.md#从欧氏整数面到真实时间)。**尚未从实际 Ising 模型得到此上界。** 下面将比较化为一族常规正卷积的二阶导数条件。

## 中线表示

令 $S(E)=2\pi\rho_X([0,E])$，$Z$ 为 Mellin 稿的函数。则 $\|v_X\|^2=Z(0)$，且 $S$ 满足该稿的数据条件，指数为 $2\delta_-,2\delta_+$。标准部分的磁质量记为 $\rho_{\rm s}$，相同的累计量记为 $S_{\rm s}$。

若 $\rho_{\rm s}\ne0$，取能量稿的 $\eta$、$\mathfrak c$ 与 $a$，把该稿的速度比记为 $l(\eta)=E/m$。删去空间二阶导数权，使用无权的解析向量

$$
          V(z)(\eta)=l(\eta)^{-1/2}
                         a(\log z-\log l(\eta)),
                             \qquad 0<\arg z<\pi .
$$

标准部分上的 $v_X$ 由 $(1+E)^{-1}V(E)$ 表示。由[能量稿 (2)](hardy.md#上半平面解析延拓)的同一计算，

$$
 \begin{aligned}
   \|V(E)\|^2&=S_{\rm s}(E),\\
   \|V(Ee^{i\theta})\|^2
      &\le\exp\int P_\theta(u)\log S_{\rm s}(Ee^u)\,du
           \le\exp\int P_\theta(u)\log S(Ee^u)\,du .
 \end{aligned}                                                       \tag{2}
$$

在原证明中将 $e^{4x}(1-e^{-2t})^2$ 换为一。$\log S_{\rm s}(e^x)$ 的加权可积性仍由 $1<t<2$ 上的 Jensen 及标准质量的对数界得到。$S_{\rm s}$ 连续，因为标准部分的磁质量绝对连续，故正轴的向量边值仍有强连续代表。特别

$$
       b(E)=e^{i\pi/4}V(iE)
$$

是对 $\mathfrak c$ 实的向量。确实[质量条带稿](inner.md#解析向量和外函数)中的 $a$ 上下边满足 $a_\pi=-i\mathfrak c a_0$，故 $a(z)=-i\mathfrak c a(\bar z+i\pi)$。可先对该稿的有界内函数用同边值唯一性，外函数的模在两边相同且中线取正实，满足无 $-i$ 因子的反射。若 $\rho_{\rm s}=0$，全取 $V=b=0$，不用 $\log S_{\rm s}$。

在标准部分，用模生成元 $D$ 使 $R_X=(1+e^{-2\pi D})^{-1}$。在能量变量上模酉作用为 $f(E)\mapsto e^{t/2}f(e^t E)$。于是

$$
  2(1-R_X)= e^{-\pi D/2}\operatorname{sech}(\pi D)e^{-\pi D/2},
       \qquad e^{-\pi D/2}P v_X(E)=\frac{b(E)}{1+iE},
$$

$P$ 表标准投影。第一式按型计算。为核第二式，在 $0\le\theta\le\pi/2$ 使用 $e^{i\theta/2}V(Ee^{i\theta})/(1+Ee^{i\theta})$。其范数平方由 $C S(E)/(1+E^2)$ 控制，因 (2) 的末项按两侧磁幂和 $P_\theta$ 的统一一阶绝对矩至多 $C S(E)$。右边可积。对模谱有界截断作解析唯一性，然后用闭图得到所述中线值。这里不把正轴上的实时间极限当作普通可积函数。

在 $L^2(dE)$ 上，$\operatorname{sech}(\pi D)$ 的核为 $1/(\pi(E+F))$。确实在对数能量上它的核为 $1/(2\pi\cosh((x-y)/2))$。标准外部分的 $1-R_X$ 为零，故对全波有

$$
  2\langle v_X,(1-R_X)v_X\rangle
      =\iint K(E,F)\langle b(E),b(F)\rangle dE\,dF ,
                                                                    \tag{3}
$$

$K$ 正是 Mellin 稿的严格正核。取实部时用到了 $b$ 的共同实结构。取绝对值的可积性由同一 $\operatorname{sech}$ 核对标量范数的二次空间有界性保证。

## 纯幂比较及严格性

固定 $0<c<1/2$。用 Mellin 稿的 $p=P_{\pi/2}$ 与 $h_c$，依次使用 Cauchy、(2) 和概率的算术几何平均，有

$$
  \langle b(E),b(F)\rangle\le
       \frac{(EF)^c}{2}\int p(u)
            \big(h_c(\log E+u)+h_c(\log F+u)\big)du .
$$

因 $K$ 对称，(3) 至多 $J_c(0)$。若取等，则 $S_{\rm s}=S$ 几乎处处。确实任一非零标准外质量使两个累计量在某条尾段严格不等，$p$ 处处正。若标准磁质量为零，(3) 左端直接为零，$J_c(0)>0$。算术几何平均取等又给 $h_c$ 几乎处处常数，而 Cauchy 取等给 $b(E)=E^c b_0$ 于几乎处处 $E>0$，$b_0$ 为同一非零向量。由 (2) 的解析性，此时

$$
               V(z)=e^{-i\pi/4}(-iz)^c b_0 .
$$

所以全部单磁点波在标准部分，且 $e^{itD}\psi_r=e^{(1/2+c)t}\psi_{e^t r}$。按 02 [真空分离与场律还原](../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离)即得 $X$ 整场伸缩。于是对非固定 $X$ 若有 $Y(X)\le0$，则对每个 $c$ 都严格有

$$
                   Z(0)\le 2\langle v_X,(1-R_X)v_X\rangle<J_c(0) .
                                                                    \tag{4}
$$

只在比较项中用了磁二点。整个证明没有将某个真面标记的额外场引入探针。

## 严格的轨道读数

设 (1) 前件对所有实际切线成立。伸缩 $\sigma_t X$ 的 $S$ 是 $S(e^{-t}E)$ 乘同一正常数，故 (4) 应用于 $\sigma_{-s}X$ 后为 $e^{-2cs} Z(s)<J_c(s)$。由 Mellin 稿 (1)，

$$
       \frac{d^2}{ds^2}\big(e^{-2cs}U_c(s)\big)>0
                       \qquad(s\in\mathbb R,\ 0<c<1/2)
                                                                    \tag{5}
$$

对任一非固定 $X$ 成立。定义

$$
    p_c(X,s)=\frac{U'_c(s)}{U_c(s)},\qquad
    F(X)=\int_0^{1/2}\mathbf1_{\{p_c(X,0)>2c\}}dc .
$$

对每个 $s$，$p_c(X,s)-2c$ 是 $c$ 在闭区间邻域的实解析函数，在零端为正、右端为负，由 Mellin 稿 (2)。故只有限多零点。$F$ 连续有界。确实实际切线收敛时磁谱模糊收敛，由[磁导数探针稿](probe.md#定义与结论)的相同 Laplace 唯一性论证，累计量在极限的连续点收敛。严格滑动幂给 $Z$、$U_c$ 和各自导数的共同可积支配，故 $p_c$ 对每个 $c$ 连续，再用零点集零测及支配收敛。

(5) 使每个 $c$ 上 $p_c(X,s)-2c$ 的符号只可由负变正。因为与之同号的是严格递增的 $(e^{-2cs}U_c(s))'$。若 $s_1<s_2$，选 $s$ 在两者之间。由两个端点的异号性，有某个 $c$ 在该 $s$ 满足 $p_c(X,s)-2c=0$。故在 $s_1,s_2$ 对应的符号严格相反，在 $c$ 的一个邻域上仍然如此。因此 $F(\sigma_{-s}X)$ 对 $s$ 严格递增，沿通常正向轨道则严格递减。

最后取 $\int_0^1 F(\sigma_t X)dt$。它有界连续，沿轨导数为 $F(\sigma_1 X)-F(X)$，在每枚非固定切线上严格负。若有非固定切线，由 02 端点平衡的单侧版本，在非固定集上的一份非零回归测度下此导数可积且积分必须为零，矛盾。故所有实际切线固定。再按 07 [固定点集排慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[题面量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得完整 C。
