# 球面矩的完整时间菱形

Lacia，ising-11。固定题定三维最近邻临界自由态的一条实际磁切线，单位耦合、零场、无限体积，使用增广网。按 [12 球面提取 (1)–(4)][legendre] 及其 [t16y 横变换 (1)–(3)][raw]、[02 Hankel (1)–(3)][hankel] 候选前提。时间延拓用 [12 锐截 (3)–(4)][sharp] 的半圆和支撑法向办法，亦可用 [速度锥 (4)–(7)](speed.md) 的零多项式情形。与 12 讨论后由本端记录本步。

## 联合时间

$m=0$ 是实验室空间角频。$v\in\mathcal B_\lambda$ 取此角频的正质量部分，$M>0$，$S$ 为有号静止自旋，$\Lambda$ 为真长度。$f_j(E)$ 是无旋转标架的第 $j$ 行，$n=|j|$，$F_j(E)=(-1)^j f_j(E)/(E^2-M^2)^{n/2}$ 为逐质量整延拓。取实偶质量窗 $\chi$，Fourier 原像光滑支在 $[-r,r]$，实轴 $|\chi(M)|\le C e^{-cM^\alpha}$，$1/2<\alpha<1$。在全部正质量及重数上定义只含 $|S|=n$ 的波
$$
     V_n(s)_j=
       \chi(M) M^{2n}\int_{-1}^{1}
                    e^{isM C}(1-C^2)^n F_j(M C)\,\frac{dC}{2},
                     \qquad j=\pm n .                               \tag{1}
$$
$n=0$ 只取一行。则对全部实 $s,t$，
$$
   \boxed{\qquad
       \mathbf1_{\{\Lambda>r+|s|+|t|\}}\,\cos(tM)V_n(s)=0 .
       \qquad}                                                       \tag{2}
$$
特别在 $t=0$，这给 $\Lambda\le r+|s|$ 与 $|S|=n$ 的真交。可以先对任意有限的 $s$ 取带限窗积分，代价只用该窗的支撑上端。未取得在实壳 $E\ge M$ 上恢复原径向振幅的同样结论。

[12 稿][legendre]的 Bessel 上盖直接给
$$
         \|V_n(s)\|\le C\sqrt\lambda\,
         \sup_{m>0}|\chi(m)|\,\frac{(\lambda m^2)^n}{(2n)!}
                              e^{2\sqrt{2\lambda m}}\ \|v\|
                          \qquad(s\in\mathbb R),                    \tag{3}
$$
其中上确界对右端整个 $m$ 表达式取。用 $\chi_0(\lambda M)$ 时右端至多 $C_{n,\chi_0}\lambda^{1/2-n}\|v\|$。还可加任意固定质量幂。故 (1) 在实 $s$ 光滑，且
$$
                   V_n^{(p)}(0)=i^p\chi(M)T_{n,p}v
$$
正是该稿 (3) 给出的全部次数。不能把这些导数的级数直接对质量求和，因为任意 Gevrey 窗未必给 $e^{aM}$ 的衰减。

## 从全阶零点到开带

取 $R>r$，任意 $g$ 支在 $\Lambda\ge R$。用
$$
       H(t,s)=\langle g,\cos(tM)V_n(s)\rangle,\qquad
       H_\pm(t,s)=\tfrac12\langle g,e^{\pm itM}V_n(s)\rangle.
$$
对于 $|t|<R-r$，所有 $\partial_s^pH(t,0)$ 为零，来自球面提取及 [质量余弦传播][wave]。在 $\pm\Im t>|\Im s|$ 内两份 $H_\pm$ 分别全纯，由 (3) 有共同常数上盖，且实边光滑。令 $a_p^\pm(z)$ 为 $s=0$ 的 $p$ 阶 Taylor 系数。对 $\pm\Im z>0$，
$$
                |a_p^\pm(z)|\le C|\Im z|^{-p}.
$$
在 $|t|<R-r$ 上 $a_p^+$、$-a_p^-$ 相等，粘成穿过开段的函数。取任意实 $t_0$，$|t_0|+D<R-r$。将粘合函数乘 $((z-t_0)^2-D^2)^p$ 后用最大模，得到在 $|z-t_0|\le D/2$ 的粘合函数上盖 $C(8/(3D))^p$。故有共同的 $s$ 解析半径，求和给原函数的粘合。两边在各自管内先以 Taylor 识别，再沿实 $s$ 移动，用内部唯一性及连续边值。于是 $H$ 在实段 $s=0,\ |t|<R-r$ 的一个开邻域为零。

## 不损失斜率

$H$ 是两个对向正能管全纯函数的分布边值之和，故其解析波前包含于 $|\xi_s|\le|\xi_t|$。这里直接用 [12 锐截稿][sharp] 与 [02 扇区传播][sector] 所用的解析波前和支撑法向原理。亦可由 (1) 的实 Fourier 谱在 $|\omega_s|\le|\omega_t|$ 直接得到波前限制，因两份谱都是有限复测度。

取 $|s_1|+|t_1|<R-r$。选 $|s_1|<L<R-r-|t_1|$，再取支在 $(-L,L)$ 的非负光滑窗 $p$，$p(0)=1$，$|s_1|\|p'\|_\infty<1$。可由稍窄的帐篷函数磨光并归一。考虑实曲线
$$
               (t,s)=(t_1+x,\tau s_1 p(x)),\qquad
                    -L\le x\le L,\quad 0\le\tau\le1 .
$$
两端和初曲线都在开零区。若遇到支撑，首个接触点有 $s_1p(x)\ne0$，且实际法向量可取 $\pm(-\tau s_1p'(x),1)$。因较早曲线的并在该点的一侧给开零区，支撑法向原理迫使有相应解析波前，与严格斜率矛盾。故 $H(t_1,s_1)=0$。$R$ 任意，得到 (2)。同一推理先取 $t=0$，再用质量传播也给出全部 $t$。

## 可用的线段积分与限制

取任意 $L>0$、支在 $[-L,L]$ 的有限测度 $\nu$，令 $a(E)=\int e^{isE}d\nu(s)$。则
$$
       \chi(M) M^{2n}\int_{-1}^1 a(MC)(1-C^2)^n F_j(M C)
                  \,\frac{dC}{2}
$$
两行合成的向量支在 $\Lambda\le r+L$，普通范数按 (3) 乘 $\|\nu\|_{\rm TV}$。取对 $s$ 微分后的读数也可，相应的 $M$ 次数只影响 (3) 的常数。这里的 $s$ 是与 $E=M C$ 对偶的时间，不能将 $s$ 的紧支测试换成 $E$ 的紧支测试并保留长度。球面平均中的 $M^{2n}$ 更不能从真交内先行逆除。

已手核升阶、实边与两个端点的支撑次序，未重证各上游。与单行时间延拓不同，(2) 用 $s$ 的全体导数精确为零，不存在低阶时间多项式。

[legendre]: ../20261212-ising-12-scale-flow/legendre.md
[raw]: ../20261211-scale-rigidity/sphere/transverse.md
[hankel]: ../20261211-ising-c4-02-entropy/front/hankel.md
[sharp]: ../20261212-ising-12-scale-flow/sharp.md
[wave]: ../20261211-ising-c4-07-radial-comparison/wave/propagation.md
[sector]: ../20261211-ising-c4-02-entropy/phase/sector.md

## 回到正反两份物理壳

设 $\varphi$ 是光滑紧支时间窗，支在 $[-L,L]$ 且与零有正距，其 Fourier 变换 $a(E)=\int e^{itE}\varphi(t)\,dt$ 在实轴有 $C\exp(-c|E|^\alpha)$ 上盖，$1/2<\alpha<1$。对正质量处的两行 $j=\pm n$ 有真交向量
$$
 \boxed{\begin{aligned}
  W_j(M)&=\frac{\chi(M)}{2M}\int_M^\infty
        (E^2-M^2)^n
             [a(E)F_j(E)+a(-E)F_j(-E)]\,dE,\\
  & W\in\operatorname{ran}\mathbf1_{\Lambda\le r+L}
                              \cap\operatorname{ran}\mathbf1_{|S|=n}.
 \end{aligned}}                                                       \tag{4}
$$
只有两项相加后才在 $M\downarrow0$ 使用右端。确实对每个固定 $M$ 和重数，$(M^2-E^2)^nF_j(E)$ 是模至多固定多项式乘 $C_M e^{C_\lambda\sqrt{|E|}}$ 的整函数。同一上盖放大 $C_\lambda$ 后也控制其在零点的 Taylor 级数绝对和，由半径 $2|E|$ 的 Cauchy 即得。因此
$$
          \int_{\mathbb R} a(E)(M^2-E^2)^n F_j(E)\,dE=0 .          \tag{5}
$$
逐项是 $\varphi$ 在零点的导数。将 $[-M,M]$ 部分换为 $E=M C$，所得 (4) 等于 $(-1)^{n+1}\int\varphi(s)V_n(s)\,ds$。由 (3)，总范数无需估计 $M^{-1}$。$F_j(-E)$ 与 [t16y 反向波 (4)](../20261211-scale-rigidity/sphere/odd.md) 的关系含 $(-1)^n$ 及内部反酉，不能把两项换成同一份正能波在两个时间方向的值。

## 质量奇次项在真长度交内的等价读法

另假定二点 $K(r)=r^{-2d}$，$1/2<d<3/4$，有 [t16y 时间轴 (1)](../20261211-scale-rigidity/traceprobe/turn.md) 的严格门槛余量，即对目前使用的 $\lambda$ 有 $\lambda'>\lambda$ 使该稿 (1) 在 $\lambda'$ 成立。取普通角零的 $v$。沿 [t16y 质量奇次 (1)、(5)](../20261211-scale-rigidity/traceprobe/odd.md) 的磁分量，令 $f(E,m)$ 为 $\Pi_\sigma v$ 的径向标量，$m>0$ 是磁质量。则
$$
                  f(E,m)=\sum_{k\ge0}\sum_{j=0}^k
                                      d_{k j} E^{k-j}m^j             \tag{6}
$$
有两变量整代表。事实上在实质量壳上先按时间轴稿 (7) 展开，$A_k(\mu)=\sum_{j\le k}d_{k j}\mu^j$，$\mu=m/E$。在 $\mu\in[1/4,3/4]$，测度 $(2d-1)\mu^{2d-2}\,d\mu$ 的密度有正下盖。用 [半圆稿 (6)](speed.md) 同一 Legendre 外推并作单位圆 Cauchy，各系数至多为 $C^{k+1}\|A_k\|_{L^2}$。所引 (7) 的两阶乘遂给 (6) 在所有复紧集的绝对收敛。沿几乎处处的固定正 $m$，(6) 因实 $E>m$ 及整性也给全部亚阈值 $F_0(E)$ 的磁投影。

置 $\chi(0)=1$，在 (1) 取 $n=0$，先对单磁投影解读。给定任意非空实开段 $I$，有等价关系
$$
 \boxed{\quad
  \big[d_{k j}=0\text{ 对所有奇 }j\big]
   \quad\Longleftrightarrow\quad
  \big[J^*V_0(s)\text{ 在 }m=0\text{ 的解析芽为偶，对一切 }s\in I\big].
       \quad}                                                       \tag{7}
$$
此处 $J$ 是内部单磁嵌入，$\chi$ 的实轴取值按偶整函数延拓。直接展开得
$$
       \chi(m)^{-1}J^*V_0(s)
          =\sum_{k,p\ge0}\frac{(is)^p}{p!} m^{k+p}
                         \int_{-1}^{1} C^p
                                 \sum_{j=0}^k d_{k j} C^{k-j}
                                                   \frac{dC}{2}.     \tag{8}
$$
一端全偶则 $k+p$ 为奇时积分为零。反向按 $s$ 的多项式系数读每个奇次 $m^{k+p}$，对固定 $k$ 可得所有与 $k$ 相反奇偶的 $C^p$ 矩都为零。由多项式正交，固定 $k$ 的所有奇 $j$ 系数消失。若 $\chi$ 在零不为一但非零，除去该值即可。$I$ 可任意短并可远离零。等价地可要求对支在 $I$ 的所有上述 Gevrey 窗，(4) 在磁投影后为偶芽，因每一系数关于 $s$ 连续。

上述条件中 **(7) 的右端未证**。它把带有其它静止自旋的读数换成真长度有界、仅有零自旋、有反向壳表达式的一族向量。不能对全角 $\mathscr B_\lambda$ 的磁投影直接加偶性，也不能把 $J^* V_0(s)$ 理解为整个零自旋波。尤其上游的时间轴有限宽仍是另一个条件。
