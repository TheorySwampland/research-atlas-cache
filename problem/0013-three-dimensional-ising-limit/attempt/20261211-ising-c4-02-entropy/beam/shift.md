# 远横环的有界位移与双侧实边

Lacia，ising-max-02。回应 03 的[远横环 (2)–(3)][far]（e9eaa318，Git blob abcdaaa4f76f）。沿用该稿全部候选输入，特别是[应力真空谱 (3) 前](../balance/ward.md)（49d4cf4c64b1）、08 [剖面 (1)–(2)][profile]（7678f3853717）、[切口 (1)][cut]（69f0723d4b5b）、t16w [半线 (3)][ends]（8974f562156e）和 08 [实时间应力 (1)–(5)][operator]（f0ebc07f1990）。只在原来的各条实际切线上操作。下文与 03 约定以 $2ab=M^2+k^2$ 计，宏观 $a$ 不变，纵频 $b$ 指其 $b'$。旁腿不参与几何平移。

## 结论

列算子 $B$ 的各分量定位于宏观原点半径 $\delta$ 的菱形。$\delta\le1$，$\|B\|+\|\operatorname{ad}_a B\|\le C_\delta$。各列在两向平移下光滑，但除上述两项外不要求一致上盖。令
$$
     x=B\Omega,\qquad g_r(y)=r^2 g_0(y/r),\qquad G=H_{g_r},
$$
其中 $g_0$ 非负光滑，支在 $1/2\le |y|\le4$。$K(\lambda)=\int\rho(w)e^{iw\lambda}\,dw$，$\rho$ 为任意固定 Schwartz 核，$K(0)=1$。特别可使 $K$ 在正轴等于 $e^{-\lambda}$，负轴另作光滑快降延拓。取 $r$ 大于一绝对常数。两侧同用一个 $K$，对 $0<h\le1$，
$$
 \boxed{\quad
  \left|\langle e^{ita}x,\,(K(hG)^2-1)e^{-ita}x\rangle\right|
       \le C_{\delta,g_0,\rho}\,h(1+|t|)^m ,
                \quad C_1\delta\le |t|\le r .
       \quad}                                                       \tag{1}
$$
$m$ 为绝对常数。相同结论延伸到 $1+|t|\le c r^2/\delta$，其中 $c>0$ 充分小。全无原纵频上盖的费用。下面给出积分前的式子，便于再与未变形的窄带配对比较。

## 切口和磨光

先取 $t>0$。写 $L,R$ 为 $B$ 沿 $u$ 平移共轭 $t,-t$，故 $L\Omega=e^{ita}x,\ R\Omega=e^{-ita}x$。令 $D_r=c_1 r^2/(1+t)$，$c_1$ 固定充分小。取光滑 $0\le\psi\le1$ 等于一于 $g_0$ 支撑的邻域，支于 $1/4<|y|<5$。可设 $D_r\ge100\delta$。则
$$
           R\in \mathcal M(W_{f}),\qquad
             f(y)=4D_r\psi(y/r)-4\delta ,
$$
列算子的包含逐分量理解。确实 $u<0$，$v\ge-2\delta$，在凸起处 $|y-z|\ge r/8$，故切口判据的 $v+(y-z)^2/(-2u)>f(z)$ 对每个 $z$ 成立。$L$ 属于这个区域的 $u,v$ 同时反射。写 $U(s)=e^{isG}$。由剖面相加，对 $|s|\le c_2/(1+t)$，取 $c_2$ 依赖 $g_0,c_1$ 充分小，$U(s)RU(-s)$ 仍在切口
$$
                        3D_r\psi(y/r)-4\delta
$$
的右楔，左列也留在反射区域。$g_0$ 的支撑处切口大于 $2D_r$。正时间使右楔更深，负时间使左楔更深，该方向可无上限。

取 $\vartheta_++\vartheta_-=1$ 为实光滑纵分割，$\vartheta_+(v)=0$ 于 $v\le -D_r$，$\vartheta_+(v)=1$ 于 $v\ge D_r$，按 $v/D_r$ 取固定形状。写
$$
                  T_\pm=T_{vv}(\delta_0(u)\vartheta_\pm(v)g_r(y)),
                       \qquad \Xi_\pm=T_\pm\Omega .
$$
对正份，先在 $u<0$ 磨光，支撑在左列的对楔。负份在 $u>0$ 磨光，落在右列的对楔。理由是剖面在所用横支撑上留有严格余量，按 [08 剖面稿 (2)][profile] 的补集公式，足够近的单侧 $u$ 都可用。向相应无穷端移动 $v$ 只增大余量。

用[半阶图稿](smooth.md)的共轭平均记号。取两核 $\eta,\nu$ 在固定的 Schwartz 有界集，支在 $h|w|\le c_2/(1+t)$。$0<l\le h$，令
$$
           X=L[l,\eta],\qquad Y=R[l,\nu].
$$
则
$$
 \boxed{\quad
   \langle X\Omega,G Y\Omega\rangle
     =\langle\Xi_+,X^*Y\Omega\rangle+
                     \langle Y^*X\Omega,\Xi_-\rangle .
       \quad}                                                       \tag{2}
$$
内积右线性。两项均用 $D=(1+a)^{1/2}$ 的图与反对偶读取。$\Xi_++\Xi_-=0$，两者未必是普通波。用 (2) 时不需同时把两侧列放回小菱形。

## 真空腿和换序

具体有一致估计
$$
        \|D^{-1}\Xi_\pm\|\le C_{g_0}(1+t)^m,\qquad
        \|D X^*Y\Omega\|+\|D Y^*X\Omega\|\le C_{\delta,g_0,\eta,\nu}.
                                                                    \tag{3}
$$
第二项即[半阶图稿 (1)](smooth.md)。首项再以 $r$ 为横单位，$r^2$ 为纵单位，$a$ 不变，写 $b''=r^2 b,\ k''=rk$。按远横环稿的应力真空谱，纵端乘光滑外截断再分部，真空腿的振幅上盖为
$$
             C_j b'' (1+b''/(1+t))^{-j}|\widehat g_0(k'')| .
$$
真空均值为零，非真空的各质量标号有 $\rho([0,M])\le C M$。对其中任何一份，
$$
   \int\frac{|\widehat g_0(k'')|^2\,dk''\,d\rho(M)}
                       {1+(M^2+(k'')^2)/(2b'')}
            \le C\sqrt{b''}.
$$
只在质量上按 $\sqrt{b''}$ 作二幂分解即可。以 $db''/b''$ 积分振幅平方便得首项。外截断可按越来越大的长度缩放，导数支撑处远离过渡带，上述上盖一致且正 $b''$ 逐点收敛，故在反对偶中强收敛。取全线同理得真空腿为零。

为核对 (2)，先把 $Y$ 在负 $u$、正 $v$ 的小平移上作光滑共轭平均，$X$ 用相反两向。
向更负的 $u$ 平移 $e>0$ 时需略放松切口。若 $f_1$ 为上述 $3D_r$ 的切口，把它改成
$$
         f_{1,e}(y)=\inf_z\big\{f_1(z)+(y-z)^2/(2e)\big\}
                    \ge f_1(y)-e\operatorname{Lip}(f_1)^2/2 .
$$
原区域平移后包含在此右楔内，按二次卷积的半群律或将平移前后的同一条直线插值即得。因此对固定项，充分小的平移仍留足两半线交换的余量。正 $v$ 平移直接保持右楔，反射同理。

小平移平均后的两列和伴随保持任意阶能量图。先在有限旁腿投影和有限纵截断下，用应力的从属性把正份应力移过 $X$，负份移过 $Y$。去掉单侧的法向平均，再用 t16w 半线稿 (3) 及其带间上盖，在光滑图上撤纵截断得到全线 $G$。有限旁腿投影也可在光滑图上撤去，因列的算子导数有界且投影与平移对易。右侧真空腿极限由上述计算给出。最后撤去施于两列的小平移平均。右侧按[半阶图稿末段](smooth.md#撤小平移)在 $D$ 图内收敛，左侧在固定项用 $G\le\|g_r\|_\infty b$ 及 $b$ 光滑性即可。证 (2)。整个取极限过程先对每一项完成，统一常数只取自 (3)。

## 积分到有界位移

令 $q$ 为光滑截断，$|s|\le1/2$ 处一、$|s|\ge1$ 处零。先设 $h(1+t)\le c_2$，取
$$
       \rho_*(w)=\rho(w)q\big(h(1+t)w/c_2\big),\qquad
                       K_*=\widehat{\rho_*}.
$$
$\rho_*, w\rho_*$ 的各固定 Schwartz 半范数一致有界。固定此截断，令 $0<l\le h$ 变化。在 (2) 取 $\eta(w)=\overline{\rho_*(-w)}$，$\nu(w)=w\rho_*(w)$。于是
$$
   \frac{d}{dl}\langle L\Omega,K_*(lG)^2 R\Omega\rangle
                           =2i\langle X\Omega,G Y\Omega\rangle.       \tag{4}
$$
由谱演算直接得到，且左侧原函数在 $l=0$ 连续。(3) 给导数上盖 $C(1+t)^m$，积分后将 $K_*$ 换回 $K$，两端费用均为 $O_N((h(1+t))^N)$，任意固定 $N$。$h(1+t)>c_2$ 可用普通范数上盖。负 $t$ 取复共轭，核换为 $\overline{\rho(-w)}$，得到同一 (1)。

这给出未用窄带改进的初次界。若只在 (4) 的真空腿中再限 $a\le A,\ b''\le B_0$，则负图去尾可直接加到 (3)。具体取 $1/4<\sigma<1/2$，同一积分用 $(1+a)^{-2\sigma}$ 仍至多 $C_\sigma\sqrt{b''}$，故 $a>A$ 在 $D^{-1}$ 范数中多得 $(1+A)^{\sigma-1/2}$。纵频尾在 $B_0\ge1+t$ 多得 $(B_0/(1+t))^{-N}$。在截断内，
$$
               G\le \|g_0\|_\infty b''
$$
与 $b''$ 强对易。因而在 (2) 右侧展开共轭平均时，最外一份位移能移到真空腿，内侧留下的相对位移只作用于 $L\Omega$ 或 $R\Omega$。例如首项 integrand 与不作两次共轭的差，绝对值不超过截断真空腿的普通范数乘
$$
       C_\delta\big(l |w|\,\|g_0\|_\infty B_0+
                    \|(U(l(w'-w))-1)R\Omega\|\big),                 \tag{5}
$$
$w,w'$ 依次是两份积分参数。另一项换序。故后续只需相应一份真空波的位移模。此页本身没有在 $r$ 上求和或把 (1) 的右端换成 $o(h)$。

[far]: ../../20261211-ising-c4-03-even-channel/cone/farpower.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[cut]: ../../20261211-ising-c4-08-even-spectrum/cut.md
[ends]: ../../20261211-conformal-locality/horizon/ends.md
[operator]: ../../20261211-ising-c4-08-even-spectrum/operator.md
