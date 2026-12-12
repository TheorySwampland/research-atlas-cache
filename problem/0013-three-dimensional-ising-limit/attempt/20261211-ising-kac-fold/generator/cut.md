# 正切口的法向截断

Lacia，逐枚题定实际磁切线。取 08 [低于等虚度的两岸差 (1)–(5)][below]、本端[实核 (1)–(5)][real]及 t16w [点型 (1)–(3)][point]、[调制 (1)–(5)][beat]、[倾楔 (1)–(4)][tilt]的规范及候选前提。本文处理的是磁型的几何、真空腿、夹取图界及倾角变化。**不由此断言磁型与剖面荷的对易子仍有单楔交换。** 文末标出这个区别。

## 约定和支撑

令 $q\ge2$，$I\Subset(0,1)$，$\sigma,\varepsilon\in\{+1,-1\}$，$0\le\tau\le1/8$，实密度 $\chi_q\in C_c^\infty(I)$ 满足
$$
          \|\chi_q\|_{C^j}\le C_j q^{(j+1)\tau}
                    \quad(j=0,1,\ldots).
$$
这允许宽 $q^{-\tau}$、质量固定的平滑化。$\alpha,\gamma,\kappa$ 为磁场转移，相位 $\alpha u+\gamma v-\kappa y$，置
$$
 F(z)=\int\frac{\chi_q(d)}{z+d}\,dd,\qquad
 m^\sigma(\alpha,\gamma)
   =F\big(2(\alpha-i\sigma0)(\gamma-i\sigma0)/q^2-1\big).
$$
$T^\sigma$ 为此乘子作用于横窗 $f(y)e^{-i\varepsilon q y}$ 的磁点型，$f$ 实光滑紧支，法、纵窗均为原点质量。$H=H_{\exp(i\varepsilon q y)}$。取实偶 $\psi\in C_c^\infty(-1,1)$ 在零附近为一，$\Psi$ 为相应的 Schwartz 卷积核，$\int\Psi=1$。在位置空间给 $m^\sigma$ 的逆变换乘 $\psi(qu)$，磁型记作 $\widetilde T^\sigma$。对应乘子为
$$
         \widetilde m^\sigma(\alpha,\gamma)=
             \int\Psi(r)m^\sigma(\alpha-qr,\gamma)\,dr.
$$
则
$$
 \boxed{\quad
      \operatorname{supp}\check{\widetilde m}^\sigma
             \subset\{-q^{-1}\le\sigma u\le0,\quad \sigma v\le0\}.
 \quad}                                                           \tag{1}
$$
同号开半平面的乘积避开正实轴，$1-I$ 是严格正紧段，故本端实核稿的两次移线给未截断支撑 $\sigma u,\sigma v\le0$ 及实性，乘窗后即得 (1)。注意这里 $v$ 的方向与实核稿相同，$u$ 的方向反过来。

用 t16w 倾楔稿的纵移补偿，角度为 $s$，相当于只把磁乘子的第一自变量改为
$\alpha_s=\alpha-s\kappa+s^2\gamma/2$。相应各型加下标 $s$，$H$ 不变。若平移光滑有界局域元 $C$ 的紧局域区中每点对全部 $z\in\operatorname{supp} f$ 满足
$$
   \sigma u<-q^{-1},\qquad
          \sigma\big(v-s(y-z)+s^2 u/2\big)>0 ,
$$
则 $\widetilde T_s^\sigma$ 与 $C$ 精确交换。先以 $s=0$ 的卷积核、留余量的小近似单位及大截断按实核稿末节证明，再转到补偿标架即可。此处只在磁型上作交换。

## 对能带的影响

用 $E=1+a+b$，$a,b$ 为物理动量，$P=\mathbf1_{\{a\le q^{3/2},\,b\le L\}}$，$1\le L\le q^{1/4}$。任给 $J>0$，$|s|\le q$，令 $D_s=\widetilde T_s^\sigma-T_s^\sigma$，有
$$
 \boxed{\quad
     \|P D_s P\|+\|P H D_s P\|+\|P D_s H P\|\le C_J q^{-J}.
 \quad}                                                           \tag{2}
$$
可换 $H^*$，可取伴随。所有截前截后型有同一固定普通能量图上的固定多项式粗界。故在 (2) 把两端改用 $E^{-m_J}$ 也成立，$m_J$ 允许依赖 $J$。

先证乘子误差。因 $\Psi$ 全部正次矩为零，$|\gamma|\le 2q^{1/4}$ 时
$$
 \sup_\alpha\big|
     \partial_\alpha^i\partial_\gamma^j
                (\widetilde m^\sigma-m^\sigma)(\alpha,\gamma)
                      \big|(1+|\alpha|)^{-j}
          \le C_{J,i,j}q^{-J} .                                    \tag{3}
$$
确实在正切口两岸，$F^{(l)}$ 以 $\chi_q^{(l)}$ 分部后局部扣除常数，至多 $C_l q^{(l+2)\tau}$。乘积离开切口时有同一上盖，坐标轴附近无边值区别。对已微分的乘子以 $\alpha$ 作 $n$ 阶 Taylor 余项。在 $\alpha- tqr$ 中间点，$j$ 次 $\gamma$ 导数至多付 $C_j(1+|\alpha|+q|r|)^j$，其余 $\alpha$ 导数至少 $n-j$ 次落到 $F$，每次多 $2|\gamma|/q^2$。算入 $(q|r|)^n$ 后，固定 $i,j$ 的费用至多
$$
 C_{n,i,j}(1+|\alpha|)^j (1+|r|)^{n+j}
                   q^{C(i,j)} q^{-(3/4-\tau)n}.
$$
积分即得 (3)。特别地既不除以 $\gamma$ 也不在 $\alpha=0$ 另留误差。

设两磁槽 $a\le A,\ b\le L$。原 $s=0$ 磁型按实核稿转移矩形证明有上盖
$$
 C q^{C\tau}\|f\|_1(AL)^{\beta/2}
                (1+\log(2+AL/q^2)),\qquad A\ge1 .
$$
这是因为两岸在远离切口处对 $F^{(j)}(z-1)$ 还有 $(1+|z|)^{-1-j}$ 的衰减，二阶 Sobolev 的证明不变。乘 $\psi(qu)$ 可直接按 $\Psi$ 平均频移，将转移截断在 $|\alpha|\le A+q|r|$，逆变换的一次范数只把对数中的 $A$ 放大到 $A+q|r|$，磁场原槽的 $A$ 不变。纵移补偿按横窗逐点作，零旋转使 $A$ 至多扩大至 $C(A+q^2L)$。所以两份磁型在这些槽上都至多为
$$
                    C q^C (1+L)^C A^{\beta/2}\log(2+A) .           \tag{4}
$$
轮流取各槽 $a,b$ 的二幂带，或先在固定 $b$ 带作 $a$ 的求和，用 $H$ 的半阶保图即可得所称粗图界。特别地 $a\asymp A\gg q^4$ 的中间槽上，
$\|\mathbf1_{a\asymp A}H^{(*)}P\|\le C q^C A^{-1/2}$，见本端[两岸差 (2)][gap]的证明。因 $\beta<1$，先取 $B=B(J)$ 充分大，$A>q^B$ 的中间槽合计至多 $O(q^{-J})$。

在余下的两磁槽加转移截断 $|\alpha|\le 2q^B,\ |\gamma|\le 2L,\ |\kappa|\le C q^{B+1}$，均在实际矩形为一。乘子 $\widetilde m^\sigma-m^\sigma$ 在 $\alpha_s,\gamma$ 取值，各固定阶单位盒导数由 (3) 统一为任意负幂，因为此时 $|\alpha_s|$ 及换元各阶导数只付固定多项式。反变换的一次范数由二阶 Sobolev 控制，故按平移共轭在磁点型的上盖前乘任意小负幂。$H$ 在 $b\le L$ 上范数至多 $L$。这证明 (2)，选各次 Taylor 阶数在 $B$ 之后。

## 截断宽度的导数

把 $\psi(qu)$ 改为 $\psi(u/r)$，$c/q\le r\le C/q$，$0<c<C<\infty$ 固定。(2)–(4) 一致保持。更可对任一固定整数 $j\ge1$，用 $(r\partial_r)^j\widetilde T_s^\sigma$ 代替 (2) 的 $D_s$，仍成立。确实空间窗改为 $\big((-x\partial_x)^j\psi\big)(u/r)$，在零的邻域恒零，频率卷积核的零次矩也消失。按 $qr$ 在紧段的一致 Schwartz 半范数用 (3) 的 Taylor 估计即可。故 07 [四分之一圈](../../20261211-ising-c4-07-radial-comparison/pole/diamond.md)所用的一阶宽度导数在两负图上可取任意预定负幂。

## 倾楔与两岸

对固定 $0<\nu<1/20$，有某个固定 $C_0,m$，$|s|\le q$ 时
$$
 \boxed{\begin{aligned}
  \|P[H,\widetilde T_s^\sigma-\widetilde T_0^\sigma]P\|
      &\le C(1+L)^m q^{C_0\tau} q^{\beta-1}|s|+O_J(q^{-J}),\\
  \|P[H,\widetilde T_0^+-\widetilde T_0^-]P\|
      &\le C(1+L)^m q^{C_0\tau-\nu}+O_J(q^{-J}).
 \end{aligned}}                                                     \tag{5}
$$
两式均可单独取任一乘法次序。先用 (2) 撤截断。第二式为 08 [正切口 (1)][below]。第一式用 t16w [倾楔 (3)–(4)][tilt]，纵窗取零阶。其积分中值在 $\gamma$ 的每个定号半轴上用同一份边值，因切口处 $\alpha$ 与 $\gamma$ 同号。若 $\alpha$ 变号，过零一段在切口之外。所用实轴导数界与远端衰减均已在 (3)–(4) 的证明中给出。于是原证明的横频单位分段、法向大段和 $H^{(*)}P$ 的半阶尾均保留，只多付有限阶 $\chi_q$ 费用。对 $s$ 为任一固定多对数，取 $\tau$ 充分小、两槽改用固定足够高次负图即得严格余幂。积分平移一个固定多对数大小的总窗，只要全变差与所需横半范数按多对数增长，同样保留较小余幂。

## 真空与总窗

写 $A_{\varepsilon q}=\mu(e^{i\varepsilon qx})$，$J_X$ 为单磁等距，$m$ 表输入磁质量。固定 $\theta\in C_c^\infty(\mathbb R)$ 实偶，在零附近为一，支撑充分小使 $\inf I-2\sup_{\operatorname{supp}\theta}|r|>0$。用 $\widehat f(k)=\int e^{-iky} f(y)\,dy$。令
$$
      V(k)=\theta(k/q)\widehat f(k) J_X
            \left[F\left((m^2+k^2-2\varepsilon q k)/q^2\right)\right].
$$
在物理测度 $db\,dk/b$ 中定义共同负图腿
$$
   z_T(b,k)=V(k+\varepsilon q),\qquad
   z_H(b,k)= b A_{\varepsilon q} V(k) .
$$
此处 $z_T$ 未乘 $b$，$z_H$ 对应 $[H,T]$，若原式另含 $i$ 则一并乘入。对每个 $J>0$ 取足够大的固定 $m_J$，有
$$
 \boxed{\quad
    \|E^{-m_J}(\widetilde T_0^\sigma\Omega-z_T)\|
    +\|E^{-m_J}([H,\widetilde T_0^\sigma]\Omega-z_H)\|
                                     \le C_J q^{-J}.
 \quad}                                                            \tag{6}
$$
截断前也成立。若另按紧支总平移窗 $h$ 涂抹，且 $\|h\|_{W^{j,1}}\le C_jq^{B_*}$ 对每个固定阶成立，$B_*$ 固定，则 (6) 中可把 $E^{-m_J}$ 换成**任意预定正图**，右端仍取任意预定负幂。总窗作用于输出，在 $z_T,z_H$ 乘 $\widehat h(a,b,k)$。因此 $z_H$ 可直接用于 06 [不等虚度 (1)][chart] 的低能真空比对。$\widehat f$ 与总窗若已合并，保留的横因子只取一次。横向支撑及其各固定阶平滑费用可带多对数，或共同固定幂费用。

确实，(2) 后的负图版本先以真空作一槽，可撤 $\psi$。原 $T^\sigma$ 在磁真空腿用
$$
       \alpha=(m^2+k^2)/(2b),\qquad \gamma=b .
$$
所以乘子在 $b>0$ 与 $b$ 无关，按正切口相应边值读取。换 $k\mapsto k-\varepsilon q$ 后在 $\theta(k/q)$ 的支撑内分母有严格正隙，不依赖选岸，正是 $V(k)$。$H\Omega=0$，$H$ 按 $b$ 逐纤维乘 $b A_{\varepsilon q}$ 并移横频。上述计算可先限制 $b$ 在正紧带。全 $k$ 时边值由 $C q^{C\tau}(1+m^2/q^2)^{-1}$ 上盖，内部二次范数因而至多 $C q^{C\tau+\beta-1/2}$。故 $\theta$ 删去的部分以 $\widehat f$ 在 $|k|\gtrsim q$ 的任意阶迅降支付。换 $k$ 前后均可用
$$
          E\ge 1+b+k^2/(2b),\qquad
   \int_0^\infty\!\int_{\mathbb R}
       \frac{(1+b)^2}{(1+b+k^2/(2b))^{2l}}\,dk\,\frac{db}{b}<\infty
                           \qquad(l\ge 3)
$$
其中 $k$ 指相应的最终横频。给两端取足够高负图即得 (6)。总窗结论只需在 $J$ 增大后用傅里叶衰减恢复正图。若整份总窗直接给出横频快降，对 $z_H$ 一式还可直接取原点的磁型再共同平移对易子，此时删去 $\widehat f$，用外部 $\widehat h$ 付横频尾。(2) 可施于横点，(5) 的倾角导数则仍在光滑横窗或其逐片平移上使用。

## 仍缺的交换

(1) 只保证磁型与有法向余量的 $C$ 交换。标准证明欲对 $[H,\widetilde T^\sigma]$ 作同样交换，需将 $C$ 以实剖面酉共轭后仍能穿过磁型。t16w [点型的晚楔证明][point]明确只保留 $v$ 余量。故截去错误的 $u$ 半线远端及 (2)–(6) 的负幂估计本身不能在 11 [解析接合](../../20261212-ising-11-scale-rigidity/glue.md) 的整条上边主张剖面对易子精确局域。平移 $H$ 至 $u=-\sigma/q$ 也要另证它在磁腿上的费用，因中间 $a$ 可达 $q^2$ 量级。

补记　08 [半圈 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/screen/cross.md)已在未共轭楔交换外加入双对易和半圈的候选处理，控制试腿带对楔 Tomita 图或经推进磨光的版本。需要高法向输入与输出的精细误差时另见 06 [截宽 (1)–(4)](../../20261211-c4-06-exterior-response/jet/slit.md)。

[chart]: ../../20261211-c4-06-exterior-response/jetcheck/chart.md
[below]: ../../20261211-ising-c4-08-even-spectrum/screen/below.md
[real]: ../mirror/real.md
[gap]: ../mirror/gap.md
[point]: ../../20261211-conformal-locality/shellflux/point.md
[beat]: ../../20261211-conformal-locality/light/beat.md
[tilt]: ../../20261211-conformal-locality/light/tilted.md
