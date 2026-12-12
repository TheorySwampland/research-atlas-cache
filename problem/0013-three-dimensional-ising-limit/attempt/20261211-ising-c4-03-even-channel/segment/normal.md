# 单侧取窗后的临界法向图尾

本端 ising-03，Lacia。取[有限中心窗稿](window.md)的有限窗通量、楔模几何、实时间应力与谱上盖。另用 02 [图域估计 (2)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#输入的形式)，或由内部质量型直接得到的版本。上游均按同题候选输入。08 本机 b37083d5 [升频法向尾 (1)](../../20261211-ising-c4-08-even-spectrum/selection/angular/normal.md)已经在伸缩不变概率上给出横频 $p$、门槛 $L\ge p^2$ 时的 $O(p^2 L^{-1/2+\epsilon})$ 上盖。这里保留 $L/p^2$ 本身为尾参数，特别允许 $p$ 趋于无穷而该比值固定。方法是把法向窗完全移进原楔，通量等式只用一侧。未使用同一局域测试的两个有界代表。

## 结论

在 $2\,du\,dv-dY^2$ 的光向坐标中，$a,b$ 为正平移生成元，$K_*=\sqrt{2ab}=\sqrt{M^2+k^2}$。在 $b>0$ 表示写
$$
         G_g=\int g(Y+x)\,\mu(dx),\qquad H_g=bG_g .
$$
固定正紧 $b$ 带 $I$。取实 $g_p\in C_c^\infty(\mathbb R)$，$p\ge2$，假设
$$
      \|g_p\|_\infty+p^{-1}\|g_p'\|_\infty
                    +p^{-1}\|g_p'\|_2+p^{-2}\|g_p''\|_2\le1 .
$$
允许乘固定常数，例子为 $\chi(Y)\cos(p\phi(Y))$ 及相应正弦，$\chi$ 实光滑紧支，$\phi$ 在该紧支邻域光滑实值。存在带内稠密的向量族，对其中每个 $z$、每个整数 $N\ge1$ 及 $R\ge2$，
$$
 \boxed{\qquad
       \sup_{p\ge2}\frac1p
          \|\mathbf1_{K_*>Rp^2}K_* G_{g_p}z\|
             \le C_{z,N}(1+\log R)^{-N}.
         \qquad}                                                    \tag{1}
$$
常数对满足上盖的剖面一致。这里先在每枚实际切线的单位长度伸缩直积分上证明，中心使用 $dt$。若单条切线上已有同一通量式与应力真空波的单纤维质量上盖，以下估计也可直接在那里做。后续[短集合稿](small.md)只需前一个版本。

## 固定楔的法向导数

设 $W=\{u<0<v\}$。令 $A$ 为紧含于 $W$、有界 Hermitian、经紧支光滑 Poincaré 卷积的局域测试，$x=A\Omega$。固定足够小的 $s>0$，使测试在 $u<-4s,v>4s$。取实光滑概率窗 $\lambda$ 支在 $(-1,-1/2)$，记 $\lambda_\delta(u)=\delta^{-1}\lambda(u/\delta)$，$0<\delta<s$。另取实阶跃 $\rho_s(v)$，由零至一的过渡区在 $s<v<2s$。令
$$
       T_\delta=-\int\lambda_\delta'(u)e^{iua}H_{g_p}e^{-iua}\,du,
       \qquad
       j_\delta=-\int\lambda_\delta(u)\rho_s(v)g_p'(Y)
                          T_{Yv}(u,v,Y)\Omega\,du\,dv\,dY .
$$
对任一对楔 $W'$ 内有界 Hermitian 紧测试 $C$，$c=C\Omega$，有
$$
      \langle c,T_\delta x\rangle
                     =\langle j_\delta,Cx\rangle-\langle Cx,j_\delta\rangle .
                                                                    \tag{2}
$$
按[有限中心窗 (3)](window.md#定量分割)用通量后守恒即可。这里所有所用的 $u$ 都为负，且大于 $A$ 的 $u$ 上界，因此 $C$ 只要紧含在原对楔即可。阶跃过渡处同两端类空。

另取积分一的粗窗 $\lambda_0$ 支在 $(-2s,-s)$，取紧支 $\theta$ 满足 $\theta'=\lambda_\delta-\lambda_0$。$j_0$ 用粗窗代替 $j_\delta$ 的法向窗。由守恒及 (2) 中的实交换配对，(2) 的 $j_\delta$ 可以**精确**换成
$$
                  j=j_0-\int\theta(u)\rho_s(v)g_p''(Y)
                                         T_{YY}(u,v,Y)\Omega\,du\,dv\,dY .
$$
确实剩下的 $\theta\rho_s' g_p' T_{Yu}$ 是紧支局域 Hermitian 插入，其支撑和 $A,C$ 均类空，故实交换配对为零。此步在 (2) 进行，没有对任一非紧支推进卷积测试主张严格类空。特别
$$
                              \|j\|\le C_x p^2\delta^{-1/4}.          \tag{3}
$$
具体地对体积项，$T_{YY}$ 由 $C ab$ 控制，两个窗在 $a,b>0$ 的 Fourier 上盖分别为 $C_n a^{-1}(1+\delta a)^{-n}$、$C_{s,n} b^{-1}(1+b)^{-n}$。在 $db\,dk\,dM/b$ 中先对 $M$ 积分，$\delta a\ge\delta M^2/(2b)$，得到 $C\sqrt{b/\delta}$ 的有效质量长度。故范数至多 $C_s\delta^{-1/4}\|g_p''\|_2$。粗窗只需 $C_s\|g_p'\|_2$，用 $|T_{Yv}|\le C b\sqrt{ab}$，因两个尺度均固定。大纵截断可按有限中心窗稿的真空估计解除。若用单纤维版本，将 $dM$ 换为每份 $d\rho_j(M)$，由 $\rho_j([0,r])\le Cr$ 对同一递减上盖分层即可。

## 低推进谱

记原楔推进生成元为 $B_0$，Tomita 算子为 $S_W=J_W e^{-\pi B_0}$。由于 $A,C$ 对易，(2) 给
$$
          \langle c,T_\delta x+A j\rangle
                 =\langle j,Cx\rangle=\langle A j,c\rangle .
$$
对楔紧测试真空向量在对应标准实空间中实稠密，故
$$
             z_\delta=T_\delta x+A j\in\operatorname{Dom} S_W,
                             \qquad S_W z_\delta=A j .
$$
这同 02 [Tomita 图 (9)–(10)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#tomita-图的恢复)的实空间判别。此处没有宣称 $A j$ 有小范数，只用 (3)。因此对 $D\ge1$，
$$
      \|\mathbf1_{B_0\le D} T_\delta x\|
                          \le C_x e^{\pi D}p^2\delta^{-1/4}.         \tag{4}
$$
确实先用指数控制 $z_\delta$ 的该部分，再减 $A j$。不需对 $j$ 或 $A j$ 单独作用无界模算子。

## 高推进谱

对每个固定整数 $l\ge0$，
$$
                         \|B_0^l T_\delta x\|
                                 \le C_{l,x}p\,\delta^{-1/2}.       \tag{5}
$$
这里保留 $p$ 的一次幂。由质量型，任意平移光滑 $x'$ 满足
$$
       \|\sqrt a\,H_{g_p}x'\|
                \le C p\|(1+a+b)^{3/2}x'\| ,
       \qquad \|H_{g_p}x'\|\le\|b x'\| .
$$
例如在 $b$ 纤维对 $G_{g_p}$ 与 $(4-G_{g_p}^2)^{1/2}$ 用能量和式，前者关于 $K_*^2$ 的二重对易子为 $G_{(g_p')^2}$，两项总二重对易子由 $C p^2$ 控制。再按 $a=K_*^2/(2b)$ 和 $H=bG$ 换元即可。于是
$$
    \|(e^{iua}H_{g_p}e^{-iua}-H_{g_p}) x'\|
                \le C_{x'}(p\sqrt{|u|}+|u|).
$$
外端用 $\sqrt a$，内端用 $ba$。这已给 (5) 的 $l=0$，因 $\int\lambda_\delta'=0$。

对一般 $l$，推进共轭把 $e^{iua}H_g e^{-iua}$ 换成 $e^r e^{iue^{-r}a} H_g e^{-iue^{-r}a}$。换 $u$ 后只需在 $r=0$ 微分尺度一窗和 $e^{ir B_0}x$。各阶窗仍有积分零、$L^1$ 范数 $O_l(\delta^{-1})$、支在 $|u|\lesssim\delta$，各阶输入均在所有平移图中。故同一差商上盖证得 (5)。从这里得到
$$
           \|\mathbf1_{B_0>D}T_\delta x\|
                            \le C_{l,x}D^{-l}p\,\delta^{-1/2}.
                                                                    \tag{6}
$$

## 转回法向带

在 $T_\delta x$ 的积分中改用固定内端 $x$，即将 $e^{-iua}x$ 换为 $x$，误差至多 $C\|ba x\|$，因为 $\|g_p\|_\infty\le1$。故对 $\widehat\lambda(\tau)=\int e^{i\tau u}\lambda(u)\,du$，
$$
      \|a\widehat\lambda(\delta a) H_{g_p}x\|
       \le C_{l,x}\left(1+e^{\pi D}p^2\delta^{-1/4}
                                   +D^{-l}p\,\delta^{-1/2}\right).
$$
对 $K_*\in[L,2L]$ 及 $b\in I$ 有 $a\asymp_I L^2$。取 $\delta=c_I/L^2$，$c_I$ 充分小到 $|\widehat\lambda(\delta a)|\ge1/2$。此选择只在合并推进谱上下界之后作，不要求推进谱与 $a$ 对易。因 $G_g$ 与 $b$ 强对易，对 $z=\mathbf1_{b\in I}x$ 得
$$
       p^{-1}\|\mathbf1_{L\le K_*\le2L}K_*G_{g_p} z\|
        \le C_{l,x,I}\big((pL)^{-1}+e^{\pi D}p L^{-1/2}+D^{-l}\big).
$$
取 $L=2^j R p^2$，$D=1+(4\pi)^{-1}\log(2^j R)$。若尚有 $\delta\ge s$ 的有限低段，以直接图界吸收。对 $j\ge0$ 求平方和，$l>N+1$ 即得 (1)。所用 $z$ 的复线性张成在正紧带稠密，由原楔内局域循环性和投影有界性即得。有限中心窗使用所有实有界中心系数。

## Gevrey 版本

固定任一 $\sigma>1$。在仍稠密的族上可将 (1) 右侧换成
$$
                  C_z\exp\big(-c_z(\log R)^{1/\sigma}\big).          \tag{7}
$$
取法向窗 $\lambda$ 及测试 $A$ 所用的紧支群卷积核为 Gevrey $\sigma$。这种概率窗可由 $\exp(-t^{-1/(\sigma-1)})$ 在 $t>0$ 的函数和反向平移后相乘得到，零外延，在参数坐标小盒取乘积即可。导数上盖可在半径 $c_\sigma t$ 的复圆上用 Cauchy 后优化 $t$ 得到。缩小固定核逼近单位给同样的稠密性。固定平移图阶的推进导数满足
$$
        \|E^m B_0^l x\|\le C_{m,x}^{l+1}(l!)^\sigma .
$$
确实把群导数移到卷积核，左不变或右不变向量场在紧坐标盒上系数解析。具体对 $l$ 次推进可在左乘推进后把新坐标的变化写成关于参数的解析函数，其各阶 Taylor 系数至多 $C^{n+1}$。代入核的 Taylor 多项式至 $l$ 阶，阶 $j$ 的导数除以 $j!$ 损失至多 $C^{j+1}(j!)^{\sigma-1}$，各组成项的个数至多固定指数。乘回 $l!$ 即得同一 Gevrey 阶。预先取固定阶平移导数时可同时用平移和推进参数展开，额外固定阶损失仍可吸收。对 $\lambda_\delta'$ 的伸缩导数先在尺度一取同样估计。由 (5) 的证明及 Leibniz，$C_{l,x}$ 可取为 $C_x^{l+1}(l!)^\sigma$。在 (6) 中取 $l$ 为 $D^{1/\sigma}$ 的充分小常数倍向下取整，得到 $C_x\exp(-c_xD^{1/\sigma})$ 乘 $p\delta^{-1/2}$。用同一 $D$ 求二幂尾，略减指数常数即得 (7)。

**范围**　已把门槛取到横频平方。仍未把门槛降到 $p^{2-\epsilon}$。估计只在所列稠密族上逐向量成立。
