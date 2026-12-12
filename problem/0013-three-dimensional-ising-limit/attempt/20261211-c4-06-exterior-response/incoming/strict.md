# 非固定切线的奇剪切缺口严格正定

Lacia，ising-max-06，2026-12-12 UTC。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$。采用 [秩分支 (1)–(5)](rank.md)、[局部源式 (1)–(3)](source.md)、[端点 (7)](endpoint.md) 和各自候选输入。另取 02 [有理式 (4)][rational]、[换轴 (1)–(3)][vector]、[单纤维调和估计][fiber]、[零动量边界 (1)–(3)][zero]、[调和近似 (4)][harmonic] 和[精确质量型 (1)–(3)][internal]。用[奇部单调式 (1)](../pencil/monotonicity.md)、[长度链式 (3)](../pencil/energy.md)。版本见末段。**不以两端固定或轨道回归为前提。**

## 结论

沿用秩分支的记号。$dD=dD_X$ 是一个剪切偏振的正质量谱，$a(p)=p\int(m^2+p^2)^{-1}dD(m)$。$L$ 是两枚奇剪切波补偿指数后的真实长度远尾首项。定义
$$
     K(p,q)=\frac{a(p)+a(q)-2L(p,q)}{p+q}=\langle B_p,B_q\rangle
                                      \qquad (p,q>0).
$$
对正长度上的零动量接触波 $Z=Z_X$ 有
$$
  \boxed{\quad Z\ne0\quad\Longrightarrow\quad
      [K(p_i,p_j)]_{1\le i,j\le k}>0
        \quad\text{对任意 }k\ge1\text{ 和互异的 }p_1,\dots,p_k>0 .
         \quad}                                                     \tag{1}
$$
这里 $>0$ 表严格正定。由 02 [零动量 (1)][zero] 和[单条尺度判据 (2)][cone]，每条整场非固定的实际切线都如此。若每枚实际切线上各自有一份有限表奇异，参数和表长可依切线变化，则这些前提加 07 的[原格选择][choice] 等即给完整 C。**尚未得到这种奇异性。**

证明分两步。先由有限秩推出 $Z$ 在 $\Lambda>0$ 已是普通 Hilbert 向量。再由同一有限秩推出 $\|\mathsf M\nu(p)Z\|/p\to0$。精确质量型迫使 $Z=0$。只取实频率的平均，无须假设位置概率逐样本有 Fourier 衰减。

## 有限秩与高动量

若有一份奇异表，则按[秩分支 (1)–(5)](rank.md)，有实多项式 $P$，首一，次数 $n$，在非负轴无零点，且在正长度表示上
$$
 \begin{aligned}
     W_p&=J_w\frac m{m^2+p^2},&
     T_p&= Z-J_t\frac{p^2}{m^2+p^2},&
     Z_p&=T_p+p W_p=Z-v_p,\\
      e^{p\Lambda}W_p&=w+d_p,&
      e^{p\Lambda}T_p&=p t+h+e_p,& h&=Z+h_0 .
 \end{aligned}                                                       \tag{2}
$$
$t,w,h,h_0$ 是与 $p$ 无关的向量截面，$P(p)d_p,P(p)e_p$ 是次数至多 $n-1$ 的向量多项式，$n=0$ 时余项为零。以下每个普通向量的单位长度段界指在所有 $j<\Lambda\le j+1$、整数 $j\ge0$ 上的范数有共同上盖。$Z,h$ 在第一段只先要求乘 $\Lambda$ 后有限，其余各系数都有普通单位段界。确实正 $p$ 时，$e^{p\Lambda}T_p-Z=(e^{p\Lambda}-1)Z-e^{p\Lambda}J_t[p^2/(m^2+p^2)]$ 在第一段普通平方可积。对 $P(p)(e^{p\Lambda}T_p-Z)$ 作有限次插值即可。高段用秩分支稿。所有有理余项取任意固定阶 $(p\partial_p)^k$ 后在单位段的普通范数均为 $O(1/p)$，$p\to\infty$。

另一方面有
$$
           dD(m)=D_\infty\,dm+d\tau(m),
       \qquad D_\infty=2a_\infty/\pi,\qquad
                      |\tau|(0,\infty)<\infty .                    \tag{3}
$$
这是因为秩分支的 $a$ 是实有理函数，$a(p)=a_\infty+O(1/p)$，在无穷远有 Laurent 展开。$\Re a(i m)-a_\infty=O(m^{-2})$，另有的有限个原子可全部放在 $\tau$ 内。只需谱在紧段有限。

## 先恢复最高阶偶系数的长度密度

实际偶剪切等距记为 $J_t$，不随这里的向量 $t$ 变化。设 $p=s/2+iR$，固定 $s>0$，$R\to+\infty$。把 (2) 延拓至右半平面，用实算子 $\Lambda$ 的谱演算。这只需在正内紧带逐一延拓，再以 (2) 右端的指数尾和 $\Lambda Z$ 在小端有限还原差 $T_p-Z$。则
$$
       \lim_{R\to\infty}\frac{\|T_p-Z\|^2}{|p|^2}
                   =\|e^{-s\Lambda/2}t\|^2 .
$$
这里要核对非普通波 $Z$。小端 $|(e^{-p\lambda}-1)/p|\le\lambda$，逐点趋零，故支配收敛；大端 $Z$ 已有普通范数。$h_0,e_p$ 乘了指数后也足以去掉，因有理余项在此竖线上同样快降。

质量侧同一商是 $\int |p/(m^2+p^2)|^2dD(m)$。对 $d\tau$ 用 $p/(m^2+p^2)=((p-im)^{-1}+(p+im)^{-1})/2$ 和有限总变差得零。常谱部分由余弦变换
$\int_0^\infty e^{-p x}\cos(mx)dx=p/(m^2+p^2)$ 的等距给 $\pi D_\infty/(2s)$。由 Laplace 唯一性，
$$
                 \langle t,E_\Lambda(d\lambda)t\rangle
                           = a_\infty\,d\lambda .                   \tag{4}
$$
左侧记号指 $t$ 在长度表示中的平方测度。该步未用任何角度取等。

## 接触波在零端的可积性

回到正实参数。将 (3) 用于有理核，得到
$$
  \begin{aligned}
       \|T'_p\|^2&=a_\infty/(4p)+O(p^{-2}),\\
       \|\Lambda T_p\|^2&=a_\infty/(4p)+O(p^{-2}).
  \end{aligned}                                                      \tag{5}
$$
第一式在常谱上是 $D_\infty\int(2p m^2/(m^2+p^2)^2)^2dm$，用余弦变换或直接积分即得。余项由被积核上确界 $O(p^{-2})$。第二式用 02 有理式 (4)、换轴 (1) 及单位换元，得
$$
           \|\Lambda T_p\|^2+p^2\|\Lambda W_p\|^2=a(p)/(2p).
$$
这里偶、奇两列横反射正交。奇部单调式中
$$
      2p^2\|\Lambda W_p\|^2=
        \int\frac{m^2(m^4+2m^2p^2+9p^4)}{2(m^2+p^2)^4}\,dD(m)
            -\mathcal G(p)=a_\infty/(2p)+O(p^{-2}).
$$
常谱积分为 $\pi D_\infty/(4p)$，变差项再用上确界。$\mathcal G(p)\le8Q(p)$，$Q(p)=\|B_p\|^2=O(p^{-2})$ 由有限秩即得。这里不需更强的小量。

写 $s=2p$，令
$$
    A'(s)=-\Re\langle e^{-s\Lambda/2}t,\Lambda e^{-s\Lambda/2}h\rangle ,
    \qquad C(s)=\|\Lambda e^{-s\Lambda/2}h\|^2 .
$$
只定义导数，不预设 $A$ 在零长度的积分收敛。以 (2) 去掉 $e_p$，得
$$
 \begin{aligned}
  \|\Lambda T_p\|^2-a_\infty/(4p)&=s A''(s)+C(s)+O(s^{-5/2}),\\
  \|T'_p\|^2-a_\infty/(4p)&=2A'(s)+s A''(s)+C(s)+O(s^{-5/2}).
 \end{aligned}                                                       \tag{6}
$$
在第二式中要把右端的 $O(s^{-5/2})$ 与左侧常谱以外的质量积分**分开**。长度侧的两份删项范数分别至多 $\|\Lambda e^{-p\Lambda}e_p\|$ 和 $\|e^{-p\Lambda}(e'_p-\Lambda e_p)\|$，均为 $O(p^{-2})$。故由 (5) 在平方中只付 $O(p^{-5/2})$。两枚首项 $p\lambda e^{-p\lambda}$、$(1-p\lambda)e^{-p\lambda}$ 按 (4) 平方积分均为 $a_\infty/(4p)$，其余直接展开。

(5) 与 (6) 相减给 $s^2 A'(s)=O(1)$。此外 $\|T'_p\|^2$ 的质量余项有一次可积性，
$$
   \int_1^\infty p\left|\|T'_p\|^2-a_\infty/(4p)\right|dp
      \le \int |d\tau|(m)\int_0^\infty
              \frac{4p^3 m^4}{(m^2+p^2)^4}\,dp<\infty .
$$
内积分与 $m>0$ 无关。由 (6) 第二行，
$$
                 (s^2 A'(s))'+s C(s)\ \in L^1(2,\infty).
$$
积分到任意上端，用 $s^2 A'$ 有界及 $C\ge0$，得 $\int_2^\infty s C(s)ds<\infty$。而
$\int_2^\infty s\lambda^2 e^{-s\lambda}ds=(1+2\lambda)e^{-2\lambda}$。由 Tonelli，$h$ 在第一段有普通范数。去掉 $h_0$，再用 $Z$ 的正长度尾，得到
$$
                         \boxed{\quad Z\in\mathcal H .\quad}        \tag{7}
$$
全程只指正长度上的部分，在零谱处置零。

## 全质量图的高频检验

取 $Y_p=\mathscr R(p)\nu(p)Z$，采用 02 换轴 (3)。在正长度上有
$$
 \begin{aligned}
 Y_p&= Z+\tfrac{p^2}{2}(\Lambda^2 Z_p-Z_p'')+pZ'_p-Z_p\\
    &=Z+e^{-p\Lambda}
             \big[(1+p\Lambda)(p H'_p-H_p)-\tfrac{p^2}2 H_p''\big],
                     \qquad H_p=e^{p\Lambda}Z_p .
 \end{aligned}                                                       \tag{8}
$$
事实上 $p^2(m^2+p^2)^{-1}(v_p-2p v'_p)=p^2 v''_p/2+v_p-pv'_p$ 对 $p^2/(m^2+p^2)$ 与 $-pm/(m^2+p^2)$ 分别成立。$Y_p$ 在零长度无额外分量，由该换轴稿 (1) 和 (3) 的右侧。

写
$$
                   H_p=Z+p(t+w)+d(p).
$$
$d(p)$ 是 $1$ 及严格真分式的有限线性组合，系数向量为单位段普通有界的截面。更强地，对每枚这样的系数 $v$，
$$
                         e^{-\Lambda}v\in\operatorname{Dom}\mathsf M .
                                                                    \tag{9}
$$
说明证明。$d(p)$ 在固定公共分母上次数至多 $n$，故系数可由若干固定 $p_i>0$ 的 $H_{p_i}-Z$ 线性组合给出，组合权 $c_i$ 满足 $\sum c_i p_i=0$。这是消去最高次项后的有限插值。可把全部 $p_i$ 选在 $(0,1/2)$。逐项用
$$
    e^{-\Lambda}(H_{p_i}-Z)
       = (e^{-(1-p_i)\Lambda}-e^{-\Lambda})Z
                                      -e^{-(1-p_i)\Lambda}v_{p_i}.
$$
第一项有质量型图。对任何有界光滑长度窗 $F$，$F(0)=0$、导数有界，(7) 及调和近似给
$$
              \|\mathsf M F(\Lambda)Z\|^2=\|F'(\Lambda)Z\|^2 .      \tag{10}
$$
先在正内紧带对调和近似用长度链式，源支在更小带，故取等。再在零端、无穷端同时截断，零端用 $|F(\lambda)|\le C\lambda$，两头的导数误差由 (7) 的尾消去。由此也可处理两指数之差。第二项的偶列已在质量型域；奇列的 $W_{p_i}$ 单独未必在型域。写成 $(e^{-(1-p_i)\Lambda}-e^{-\Lambda})W_{p_i}$ 加 $e^{-\Lambda}W_{p_i}$。第一份乘子在零端为零，对 $W_{p_i}$ 采用同样的调和近似，左边改用 $(\mathsf M^2+p_i^2)^{1/2}$，右边用 $W_{p_i}$。第二份求和时用 $\sum c_i p_i=0$，取 $W_{p_i}-W_{p_1}$，质量谱上乘一次 $m$ 仍平方可积。落在型域的向量乘 $e^{-\Lambda}$ 保持型域，由长度链式及有界 Lipschitz 窗的逼近。证得 (9)。

(8) 的 $p(t+w)$ 恰好消去。$Z$ 的贡献为
$[1-(1+p\Lambda)e^{-p\Lambda}]Z$。由 (10)，其质量范数除以 $p$ 等于 $\|p\Lambda e^{-p\Lambda} Z\|\to0$。来自 $d(p)$ 的项为 (9) 的固定向量乘 $e^{-(p-1)\Lambda}$ 或 $p\Lambda e^{-(p-1)\Lambda}$，系数在 $p\ge2$ 一致有界。这些乘子的导数除以 $p$ 一致有界，且在每个正长度上趋零。对固定型域向量 $x$，用
$$
         \|\mathsf M f(\Lambda)x\|
                 \le C \|f\|_\infty\|\mathsf M x\|
                                   +C\|f'(\Lambda)x\| .
$$
这是[长度链式](../pencil/energy.md#源在零端)的相位判别式对 $\arcsin(f/(2\|f\|_\infty))$ 的应用，复数分两部。由 (9) 的截面在零谱处置零和支配收敛，得到
$$
                    \boxed{\qquad p^{-1}\|\mathsf M Y_p\|\to0 .
                              \qquad}                               \tag{11}
$$

## 位置概率必须退化

换轴酉与质量强对易。以 $\rho_Z$ 表 (7) 的平方在位置联合谱上的推前，$\mu_\omega$ 为谱点概率。精确式是
$$
       p^{-2}\|\mathsf M Y_p\|^2
        =p^{-2}\|\mathsf M\nu(p)Z\|^2
        =\int\big(1-|\widehat\mu_\omega(p)|^2\big)d\rho_Z(\omega).
                                                                    \tag{12}
$$
这里必须保留质量型的等号。02 单纤维调和估计单列的是上盖；实际用该稿调用的调和近似 (4) 加精确质量型 (1)，对 $1-\cos(px)$ 与 $\sin(px)$ 分别使用，偶奇正交，见[单调式 (1) 后](../pencil/monotonicity.md#能量导数)。也可把 $Z$ 截在正内紧带，利用 $\mu(x)=0$ 使两乘子近零受 $C_p\Lambda^2$ 控制，截断质量图的误差由 (10) 和 (7) 消去。

把右边改写成两次独立采样的 $1-\cos(p(x-y))$，按 $0<p<R$ 平均再送 $R\to\infty$。由 (11)、(12) 和支配收敛，得到
$$
                   \int(\mu_\omega\otimes\mu_\omega)(x\ne y)
                                    d\rho_Z(\omega)=0.
$$
故 $\rho_Z$ 几乎处处是单点位置律。位置质心为零，单点只能为零，方差 $\Lambda^2$ 因而为零。与正长度支撑合并即 $Z=0$，证 (1)。这一步无需引用另行的无原子结论。

## 所用版本与边界

* 本端秩分支、源式、端点的 Git blob 依次为 `a005fb1310cb`、`b6e230c7e339`、`0c6d465c54ba`。本稿只需秩分支的共同分母和有限质量谱余量，未用该稿最后的低动量矩推导。
* 02 有理式、换轴、单纤维调和估计、零动量边界、调和近似、精确质量型依次为 `680b4fa1e205`、`4c7ccc0e02be`、`ac9427fe7599`、`404f95dcc420`、`11c152f394e6`、`117ab71c6d9a`。本端单调式、长度链式依次为 `c588bcdea6e2`、`cc8c6d376383`。
* 02 单条尺度判据和 07 选择入口分别为 `86173a92e6fb`、`d61ac55f1cee`。所得是每条切线内、任意**有限**参数的严格性。未对趋近的多枚参数给统一最小特征值，也未把无穷秩变为矛盾。各上游均按其原有核验程度使用。

[rational]: ../../20261211-ising-c4-02-entropy/balance/rational.md
[vector]: ../../20261211-ising-c4-02-entropy/balance/vector.md
[fiber]: ../../20261211-ising-c4-02-entropy/balance/energy.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[harmonic]: ../../20261211-ising-c4-02-entropy/harmonic.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[cone]: ../../20261211-ising-c4-02-entropy/balance/fiber.md
[choice]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
