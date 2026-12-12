# 磁荷的正梯度表示和一条反向标记链

本页在最近邻临界零场自由原格工作。用[有号磁首项][rank]、[全尺度估计][main]、[实场赔率][odds]和[严格自由表面臂][surface]的候选输入。记 $H=\mathbb Z^2$ 为水平整面，$\pi$ 为其边际，$\sigma^{(k)}$ 为高度 $k$ 整面，$T$ 为真实的一步 Markov 转移，
$$
                T f(\eta)=E[f(\sigma^{(1)})\mid\sigma^{(0)}=\eta].
$$
用半空间给定底面的 Gibbs 核作处处定义。固定有限目标时，远壁的影响由实场赔率和正臂一致消失，故该核对柱函数连续。$T$ 也是自伴的。对 $i\in H$ 与其余站图样 $\xi$，记把 $i$ 填为两种符号所得的配置为 $\xi^{i,\pm}$，写
$$
                D_i f(\xi)=\tfrac12[f(\xi^{i,+})-f(\xi^{i,-})].
$$
$\sigma_j$ 未标高度时指平面坐标自旋。记 $g_r^2=G(r e_3)$，$g_r/g_R\le C(R/r)^\beta$，$\beta<3/4$。取 $p=1+\kappa>1$ 使自由半空间贴壁接线臂上盖为 $C(r/R)^p$。

**结论。** 存在协变于平移的一族概率 $\lambda_i$，各自在 $i$ 以外的整面图样上，使
$$
 \ell(f)=\lim_{n\to\infty}\frac{E[f(\sigma^{(0)})\sigma_{(0,0,-n)}]}{g_n^2}
       =\sum_i\int D_i f\,d\lambda_i
 \tag{1}
$$
对全部平面柱函数成立。可使其为下面的正梯度转移的左不变测度。对任意满足 (1) 的平移协变族，
$$
             J_n(i)=\int D_i T^n\sigma_0\,d\lambda_i
$$
是概率分布，并有
$$
  \boxed{\qquad
        0\le J_n(i)\le
          \frac C{(n+|i|)^2}
          \left(\frac n{n+|i|}\right)^{p-\beta},
           \qquad n\ge1 .
  \qquad} \tag{2}
$$
当 $\lambda$ 选成左不变族时，它是某个反向概率链在时刻 $n$ 的位移分布，特别有
$$
    P(|Z_n|\le\delta n)\le C(\delta+1/n)^2,\qquad
    P(|Z_n|>L n)\le C L^{-(p-\beta)}\quad(L\ge1).
 \tag{3}
$$
这里 $|\cdot|$ 可取最大范数。过程的初始位置为零。尚未证明极限唯一、平稳增量或增量独立。

## 磁荷的梯度表示

把整面在远处单站 $\sigma_{(0,0,-n)}=\pm1$ 的两种条件律作单调耦合。在两份图样之间按固定枚举逐站从下图换到上图。不变站略去，对变化的 $i$ 记录当时其它各站图样，给它质量 $1/g_n^2$。由协方差与条件均值差的恒等式，这组有限测度 $\lambda_i^{(n)}$ 的质量为
$$
                 G((i,n))/g_n^2\le C,
$$
由全尺度比较和固定倍径。对固定 $i$，质量趋一，因为单站磁荷为一。交换的望远镜和给出 (1) 的极限前公式，作用在任何柱函数上只涉及有限个 $i$。紧致性和对角抽列给概率族。磁荷平移不变，用水平大方框的平移平均再抽列，得到平移协变族。

对连续 $f$，若 $\sum_i\|D_i f\|_\infty<\infty$，(1) 右边与具体概率族无关。把大方框外固定为全正得到柱函数，固定各个 $i$ 的导数一致收敛，且被原来对应的上确界支配。由全体配置上的一致连续性和望远镜，在最初远站耦合中也可用全部站的绝对可和界。远站测度的质量有统一上盖，所以 (1) 的左端极限仍成立。

## 一步正核

一枚底站改变对上面第一层距其 $l$ 的单站影响至多 $C(1+l)^{-2p}$。确实，固定其余底站相当于给上半空间施加共同实场。由[实场赔率][odds]，可用零场半空间的两枚近壁单站二点上盖，底站的唯一向上边可以作为附加叶。两端各在半径 $\asymp l$ 的互不交半盒取条件平均，分别用[严格臂][surface]。特别
$$
             0\le D_i T\sigma_j\le C(1+|i-j|)^{-2p}.
 \tag{4}
$$
这个界在二维面上可和。故对柱函数 $f$ 有
$$
        |D_i T f|\le\sum_j D_i T\sigma_j\,\|D_j f\|_\infty,
$$
由单调耦合后逐站变化即得。$T$ 保持连续且总振荡可和的函数类。按 (1) 和整面 Markov 性，
$$
      \ell(T f)=\lim_n
          \frac{E[f(\sigma^{(1)})\sigma_{(0,0,-n)}]}{g_n^2}=\ell(f).
 \tag{5}
$$
这里条件于高度零的整面后过去与未来独立，且 $g_{n+1}^2/g_n^2\to1$。迭代得到 $\sum_i J_n(i)=1$，其中各项非负。

在边状态 $(i,\xi)$ 上定义正核 $M$。给定 $\xi^{i,+},\xi^{i,-}$，对下一平面的两份条件律作单调耦合。具体以 $i$ 为中心按逐渐增大的方框枚举各站，按此前已读图样依次作同一均匀变量的阈值抽样，铁磁性保证有序。给定有限前缀的条件概率连续，因为分子分母都是连续的柱概率，且分母由有限能量严格正。逐站把下图换成上图，每个变化站 $j$ 都给当时的边状态 $(j,\eta)$ 一份单位质量。其期望计数测度就是 $M$。则

$$
          D(T f)=M(D f),\qquad
           M((i,\xi),\{j\}\times\cdot)=
                  \text{质量为 }D_i T\sigma_j(\xi)\text{ 的测度}.
 \tag{6}
$$

冠以 $i$ 的枚举用同一平移规则，故核与平移相容。由 (4) 行和有统一上界。每个固定 $i,j$ 对连续测试积分是 $\xi$ 的连续函数，先看柱测试再一致逼近。$(6)$ 对振荡可和类成立，故 $J_n(i)$ 也就是 $M^n$ 从位置 $i$ 到位置零的质量按 $\lambda_i$ 平均。

## 选择平稳表示

写 $\lambda$ 为给每个位置 $i$ 质量一、条件律 $\lambda_i$ 的 $\sigma$ 有限测度。由 (4)–(6)，$\lambda M$ 仍满足 (1)，且各个位置质量一，因为取 $f=\sigma_j$ 即可。平移相容性保留。由每块状态空间的紧致性及 (4) 的一致可和控制，$\lambda\mapsto\lambda M$ 对逐位置弱收敛连续。于是取 $\lambda,\lambda M,\ldots,\lambda M^{k-1}$ 的 Cesàro 平均再抽列，得到 $\lambda M=\lambda$ 的表示。

按这个 $\lambda$ 反向分解
$$
            \lambda(de)M(e,de')=\lambda(de')\,P(e',de).
$$
$P$ 是概率核，版本可按位置平移协变选取。取位置零的 $\lambda_0$ 为初始，其后按 $P$ 运行，位置过程写为 $Z_n$。对每个 $n$，直接反向积分给 $P(Z_n=i)=J_n(i)$。若需增量平稳，还要检测位置平移回零后的环境边际。反向公式给这一边际为 $\lambda_0$ **当且仅当**
$$
                         M(e,\text{全空间})=1
                                     \quad\lambda\text{ 几乎处处}.
$$
一般 (4) 仅给行和有界。因而上述反向链的平稳增量不能由 $\lambda M=\lambda$ 直接推出。下文的位移界只用单时刻分布，不需要增量平稳。


## 左测度下的贴壁振幅

在上半空间 $z\ge1$ 中，把固定底图样 $\xi$ 作为第一层的外场，其在 $i$ 正上的站 $i^+=(i,1)$ 不施场。令 $S_i(l)$ 为以 $i^+$ 为心、半径 $l$ 的上半盒的侧壁和顶面，底壁除周沿外不含在内。写
$$
     \alpha_i(l,\xi)=
       E_\xi[\sigma_{i^+}\mid S_i(l)\equiv+]
                  -E_\xi[\sigma_{i^+}\mid S_i(l)\equiv-],
             \qquad
     A(l)=\int\alpha_i(l,\xi)\,\lambda_i(d\xi).
$$
$A$ 与 $i$ 无关。这里仅要求 (1) 及平移协变。$\alpha_i$ 随半径不增。证明以下加强
$$
                          A(l)\le \frac C{l^2 g_l}.
 \tag{7}
$$

取固定大 $r$，外半盒以 $0^+$ 为心，半径 $r$。取参数 $0<\epsilon<1/16$，先要求 $\epsilon r$ 充分大。将 $S_0(r)$ 中高度相对底层至少 $\epsilon r$ 的部分记为 $U$，余下侧壁为 $V$。对所有 $|i|\le r/4$，有
$$
 \alpha_i(2r,\xi)\le
      \alpha_i^U(\xi)+C\epsilon^{p-1}\alpha_i(\lfloor r/4\rfloor,\xi),
 \quad
 \alpha_i^U(\xi)= E_\xi[\sigma_{i^+}\mid U\equiv+]
                   -E_\xi[\sigma_{i^+}\mid U\equiv-].
 \tag{8}
$$

先用套盒和极端边界，将左边振幅上盖为同时给 $U,V$ 的两种相反极端下的振幅。固定 $U$ 的一端。把 $V$ 分成 $O(1/\epsilon)$ 枚直径 $O(\epsilon r)$ 的块，逐块改变 $V$ 的图样。每一步对内侧面 $S_i(\lfloor r/4\rfloor)$ 整份记录的总变差影响至多 $C\epsilon^p$。这是因为改变块在自由壁近旁，该块与内侧面相距至少 $c r$，按[任意共同实场的赔率][odds]可恢复所有其余删站，再用[贴壁严格臂][surface]。给定内侧面后，$i^+$ 的条件均值振幅至多 $\alpha_i(\lfloor r/4\rfloor,\xi)$，且该函数不随 $V$ 改变。故改掉 $V$ 的极端条件，换成只给 $U$ 后的混合，费用为 (8) 余项。两种极端各算一次。余项常数不依赖 $\epsilon$。

为算主项，在完整底图样 $\eta$ 下定义
$$
                   H_U(\eta)=\log
   \frac{\Pr_\eta(U\equiv+)}{\Pr_\eta(U\equiv-)} .
$$
这里 $i$ 亦已施场。$H_U$ 递增，且
$$
        D_i H_U(\xi)\ge c\,\alpha_i^U(\xi)
                                    \quad (|i|\le r/4).
 \tag{9}
$$
确实对 $i^+$ 的场从 $-\beta_c$ 积到 $\beta_c$，对数比的导数是两种给定 $U$ 时的磁化差。单站加场 $t$ 将磁化 $m$ 换成 $(m+\tanh t)/(1+m\tanh t)$，在上述区间内关于 $m$ 的导数有统一正下界。特别这步没有对稀有全正事件另付概率分母。

有
$$
     \|H_U\|_\infty\le C_\epsilon,\qquad
      \underset{\eta,\eta'\text{ 在 }B_l\text{ 相同}}{\sup}
                 |H_U(\eta)-H_U(\eta')|
                   \le C (r/l)^p \quad(l\ge8r).
 \tag{10}
$$
第一式由 $U$ 到整张底面有 $\epsilon r$ 的距离，逐有限片的[实场赔率][odds]给出，场为零时对数比是零。第二式将 $U$ 置于贴壁半盒中，改变的底面远区可先扩大成一张包围该半盒的贴壁外层，再用严格臂。两式中把施加 $\pm\beta_c$ 场的底点看成第一层相应站的垂直叶，恢复到零场自由半空间时只需保留这些叶或增加一层及面内键。

令 $H_U^{[l]}$ 把 $B_l$ 外的图样固定全正。由[磁荷的一次范数上盖][rank]和 (10)，
$$
   |\ell(H_U^{[8r]})|\le C_\epsilon/g_r,\qquad
   |\ell(H_U^{[2l]}-H_U^{[l]})|\le C(r/l)^p/g_{2l}.
$$
后式按二幂相加至多 $C/g_r$，因为 $p>\beta$。在每个有限 $l$，(1) 给 $\ell(H_U^{[l]})$ 的全部梯度项非负。仅留下 $|i|\le r/4$ 的部分再令 $l\to\infty$，由 (9) 得
$$
                  \sum_{|i|\le r/4}\int\alpha_i^U\,d\lambda_i
                                      \le C_\epsilon/g_r .
$$
于是 (8) 相加后有
$$
             A(2r)\le C_\epsilon/(r^2 g_r)
                        +C\epsilon^{p-1} A(\lfloor r/4\rfloor).
$$
先使 $\epsilon$ 足够小，使乘 $r^2 g_r$ 后的第二项可递推吸收，再从 $r\gtrsim1/\epsilon$ 起沿二幂归纳。较小半径用平凡上界，任意半径用单调性及固定倍数比较。这证明 (7)。若直接将 $U$ 延到贴壁层，(10) 第一项会留下长边的费用。这里用 $p>1$ 把该段另行吸收。

## 标记的位移

以 $N=n+|i|$，只需 $N$ 大。对 $D_i T^n\sigma_0$，固定其余底面并将 $i^+$ 的场先置零。改变 $i$ 的符号等于把目标站 $z=(0,0,n)$ 的条件均值随 $i^+$ 单站场变化做半差，因而
$$
         D_i T^n\sigma_0\le C\operatorname{Cov}_\xi(\sigma_{i^+},\sigma_z).
$$
可直接对 $e^{\pm\beta_c\sigma_{i^+}}$ 作商。取以 $i^+$ 为心的半盒半径 $l=\lfloor cN\rfloor$，$c$ 充分小，投影到其侧壁和顶面后，第一端的条件振幅至多 $\alpha_i(l,\xi)$。

若 $n\ge N/8$，目标站在距底面及前一半盒有距离 $\gtrsim n$ 的内部，给它一个完整小盒，半径为固定小倍数的 $n$。目标的条件磁化绝对值至多 $C g_n$，两个内区给定各自外壁后独立，故
$$
             D_i T^n\sigma_0\le C\alpha_i(l,\xi)g_n .
$$
若 $n<N/8$，先将目标磁化投到其半径 $\asymp n$ 的内部小盒壁，仍有 $C g_n$ 上盖，$n$ 很小时直接用一。该盒壁和 $i$ 的半盒壁之间还有 $N$ 的固定比例的间隔，前一盒壁在底面附近 $O(n)$ 的半盒中。按实场赔率及严格贴壁臂，两份壁记录的联合密度对边际乘积偏差至多 $C(n/N)^p$。保留第一端振幅，得两种情况共同的
$$
            D_i T^n\sigma_0\le
                       C\,\alpha_i(l,\xi)g_n(n/N)^p .
$$
在 $\lambda_i$ 下平均，(7) 及滑动幂给 (2)。平面求和即得 (3)。

反过来，位移为概率和上式还给 $A(l)\gtrsim1/(l^2g_l)$。由 (3) 选固定大 $L$ 使 $|i|\le Ln$ 中的质量至少一半。在这一段用 $A(\lfloor cn\rfloor)$ 上盖 $A(\lfloor cN\rfloor)$，得到 $1/2\le C_L n^2 g_n A(\lfloor cn\rfloor)$。固定倍径及单调性即给全体充分大半径的下界。故 (7) 的量级是准确的，常数仍未选择。

[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
[main]: ../../20261211-tangent-uniqueness/ATTEMPT.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[surface]: ../../20261211-conformal-locality/surface/arm.md
