# 零自旋的法向边界值是局域点源

逐条题定实际磁切线，亦可先用 [02 磁权](../../20261211-ising-c4-02-entropy/weight.md)的直积分。引用 [08 剖面 (1)–(2)][profile] 的 [02 逐切线版本 (1)][orbit]、[内部质量型 (1)–(3)][graph]、[磁点的半阶图][point]、[楔对偶及菱形 (1)、(5)][wedge]、06 [双截锥实空间交 (1)–(3)][disk]及各自候选前提。思路是先把一个内部反对偶向量转成每个轴的点读数，然后在**两个方向不同的零面**上各用一次有界剖面。这里的空间自旋是静止自旋。

## 输入及结论

用正质量部分，光向相位 $a u+bv-ky$，$u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，$2ab=M^2+k^2$，外测度 $db\,dk/b$。$M$ 为内部质量，$\mu$ 为内部位置概率，$\Lambda^2=\mu(x_{\rm int}^2)$。写 $E=1+a+b$，$D$ 为普通能量。令 $w$ 为 $\operatorname{Dom}M$ 的反对偶向量，某 $0<\sigma<1/2$ 满足
$$
           \|\mathbf1_{M\le L}w\|\le C(1+L)^\sigma
                          \qquad(L\ge1).
$$
再要求

* $w$ 在静止自旋零空间，且对右楔反酉的内部实结构为实。
* 对每个有正长度紧带支撑的 $h\in\operatorname{Dom}M$，$\langle h,w\rangle=0$。正长度紧带指 $\epsilon\le\Lambda\le1/\epsilon$，$\epsilon>0$ 任意。

置 $W(p)=U(p)w$，$w$ 在外变量上取常值。令 $Q_r=\{|t|+|(x,y)|<r\}$，$V_r$ 为半径 $r$ 的真菱形实空间。则
$$
 \boxed{\qquad
      W(f)=\widehat f(a,b,k)w\in V_{16r}
          \qquad(f\in C_c^\infty(Q_r),\ f\text{ 实}).
       \qquad}                                                      \tag{1}
$$
直积分版本取逐纤维的实空间。全体表述只需对每个固定实 $f$ 几乎处处，取可数稠密表后可共用满测集。这里没有要求 $w$ 是普通向量。事实上正长度上无质量的普通向量由无零长度已被排除。

## 从正长度消失到剖面荷

对任意实有界光滑 $g$，前两阶导数有界，记 $G=\mu(g)-g(0)$。则
$$
             Gw=0\quad\text{于 }(\operatorname{Dom}M)^* .           \tag{2}
$$
确实，质心零给 $|G|\le C_g\Lambda^2$，又有
$\Gamma(G)=\operatorname{Var}_\mu g'\le C_g\min(1,\Lambda^2)$，这里 $\Gamma$ 为 $M^2$ 的半个乘法双对易子。取 $\chi_\epsilon(\Lambda)$ 在 $[2\epsilon,1/\epsilon]$ 上为一，支在 $[\epsilon,2/\epsilon]$。$G\chi_\epsilon$ 与其 $\Gamma$ 皆有共同上盖，因为 $\Gamma(\chi_\epsilon)\le|\chi_\epsilon'|^2$，小端的导数幂由 $|G|$ 支付。链式法则由[联络 (4)–(5)][connection]或有界二阶矩逼近。对 $h\in\operatorname{Dom}M^2$，用
$$
   \|MFh\|^2=\Re\langle M^2 h,F^2h\rangle+\langle h,\Gamma(F)h\rangle,
          \qquad F=G(1-\chi_\epsilon),
$$
即知 $G\chi_\epsilon h\to Gh$ 于质量图，因 $F,\Gamma(F)$ 逐点有界趋零。乘子保持型域，$\operatorname{Dom}M^2$ 在其中稠密，故 (2)。在直积分上同证，特别允许先乘任意有界中心标签。

轴上 $Y=i\partial_k$。对充分大的 $l$，
$$
           \|E^{-1/2}(1+b)^{-l}W(0)\|<\infty .                      \tag{3}
$$
确实先在 $k$ 积分 $E^{-1}$ 得 $C b(2b(1+b)+M^2)^{-1/2}$。当 $M\le1,\ b\le1$ 时上盖为 $C\sqrt b$，当 $M>1$ 时按二幂用 $2\sigma<1$，大 $b$ 再由纵向权支付。直积分只需在直积分中有题首的质量增长。

剖面酉 $U_g=\exp(ib\mu(g(Y+x_{\rm int})))$ 在 $\mathcal G=\operatorname{Dom} E^{1/2}(1+b)^l$ 上有界，取 $g$ 有界光滑且各所用导数有界。在固定 $b$ 上这是横动能加回质量后的速度型，作用后 $\sqrt{M^2+k^2}$ 范数至多增加 $b\|g'\|_\infty$ 乘普通范数，见[剖面图界][point]。因而 (2) 给
$$
                  U_g W(0)= e^{ibg(0)} W(0)
                               \qquad\text{于 }\mathcal G^*.         \tag{4}
$$
可先在 $b$ 正紧带，以 $Y$ 变量的光滑紧支函数乘 $\operatorname{Dom}M$ 向量测试。外 $k$ 常数对应 $Y=0$ 的点质量。在上述测试上，乘子关于 $Y$ 在质量图中光滑，因 $g$ 的各导数有界，(2) 可逐次作用于指数级数。故先取 $Y=0$，再按 (2) 配对。由图稠密、(3) 和剖面图界撤去全部限制。整个论证没有把 $\Lambda$ 与 $M$ 的谱截断交换。

## 从一个点看到两根轴

用 (3) 配两侧楔的实向量，只要后者属于 $\mathcal G$。先对标准楔 $\{u<0<v\}$ 或其对楔。$W(0)$ 与其中任一这样的实向量的配对是实数。确实将 $w$ 限在 $M$ 正紧带，再把点从相反楔严格内部用实光滑小窗逼近。所得普通向量属于该相反楔的实空间。这只需几何推进和模反射的 Tomita 等式。具体地，静止自旋为零时，任一内部实质量列乘标量时空窗的 Fourier 变换，在各质量壳上是普通实标量楔测试。对沿推进方向的快度移半圈，内楔支撑保证中间的 Fourier 因子衰减，末端反射恰为该实窗的模共轭。也可用 [02 分质量的楔选择][shell] 的逐质量证明，内部实重数取任意实简单张量。窗取一次范数一，(3) 保证撤去近似时的反对偶收敛。由楔实对偶即得所述实性。

空间转动 $\pi$ 互换 $u,v$ 并取 $y\mapsto-y$。由于自旋零，整个 $W(0)$ 不变，故上述结论和 (4) 可同时用于这个相反轴。在这个轴用自己的纵向权 $(1+a)^l$。这里没有从一个方向的短长度推出一切自旋的反向短长度。

若紧区 $C$ 中任意点 $z=(u,v,y)$ 有 $u>0$ 且 $2uv<y^2$，可选实光滑有界 $g$，在零附近恒零，使
$$
           v-\frac{(y-y')^2}{2u}<g(y')\qquad
                        (z\in C,\ y'\in\mathbb R).
$$
在零附近有共同严格余量，在无穷处左边一致趋于负无穷，取平台即可。按 [08 剖面对偶 (1)–(2)][profile]，$C$ 在变形后的对楔内。若 $B$ 是其中有余量的平移光滑自伴元，则 $U_g^* B\Omega$ 是原对楔的实向量且在 $\mathcal G$ 中。用 (4) 得 $\langle W(0),B\Omega\rangle$ 实。若 $v<0$ 且 $2uv<y^2$，在相反轴取符号相反的剖面，在上述论证中交换左右楔即得同式。支撑可以是有限个紧区的并，所涉算子也可取该并内乘积的实部与虚部。平移回 $p$，适用条件为整组点均与 $p$ 严格类空，且均满足 $u>u_p$，或均满足 $v<v_p$。

## 对向截锥的闭合

取中心在零时原点、半径 $R=8r$ 的圆盘，左端切点 $x=-R$。06 [双截锥 (2)][disk] 的两个外区平移后为
$$
 O_+=\{t-x>R,\ |(x,y)|>|t+R|\},\qquad
 O_-=\{t+x<-R,\ |(x,y)|>|t-R|\}.
$$
两者都在圆盘菱形的类空补中。例如在 $O_+$，若 $t<0$，则 $x<t-R$ 已给 $|(x,y)|>R+|t|$，其余用第二个不等式。故任一 $p\in Q_r$ 均可用上节的两组测试。以实 $f$ 涂抹后，$W(f)$ 为普通向量。平移光滑的紧局域元按长度余量逼近全部生成元及其乘积，得到 $W(f)\in K(O_+)'\cap K(O_-)'$，这里撇号为实辛补。由 06 稿 (3) 和[菱形实空间][wedge]，这给 $W(f)\in V_{16r}$。在直积分上，先插任意有界实中心权并取可数个生成元及平移卷积，再逐纤维应用同一结论。证得 (1)。

[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[graph]: ../../20261211-ising-c4-02-entropy/review/internal.md
[point]: ../../20261211-conformal-locality/shellflux/point.md
[wedge]: ../modular/wedge.md
[disk]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[connection]: ../../20261211-ising-c4-08-even-spectrum/ward/connection.md
[shell]: ../../20261211-ising-c4-02-entropy/glide/shellgap.md
