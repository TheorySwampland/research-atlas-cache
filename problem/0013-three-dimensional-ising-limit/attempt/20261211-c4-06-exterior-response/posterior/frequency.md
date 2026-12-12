# 任一非零水平动量选定整场

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 使用[水平动量 (1)–(9)](momentum.md)、[整面 (3)、(6)–(9)](capacity.md)及其候选输入，另用 [t13v 逐槽修正 (1)–(3)][slot]或单独使用 [t13s 的单面重建][single]。固定 $\chi$ 光滑、实值、支在 $[1/2,2]$，$\sum_j\chi(2^{-j}r)=1$。仍用 $\mathcal K_k,\Lambda_k,C_{j,k},Z_{j,k}$ 表水平动量 $k$ 的空间、正时间生成元、面上双法向位移环带与其时间原函数。下确界系数集 $\mathcal A$ 为 $|c_j|\le1,\ c_0=1$ 的有限支撑实列。

## 结论

任取固定 $a>0$，对任意实际切线 $X$ 和任一固定 $k\ne0$，
$$
 \boxed{\begin{aligned}
       X\text{ 有尺度律}
    &\iff \sum_{j\in\mathbb Z}e^{-a\Lambda_k} C_{j,k}=0\\
    &\iff \inf_{c\in\mathcal A}
                  \left\|\sum_j c_j e^{-a\Lambda_k} C_{j,k}\right\|_k=0\\
    &\iff \inf_{c\in\mathcal A}
                  \left\|\sum_j c_j Z_{j,k}\right\|_k=0 .
 \end{aligned}}                                                     \tag{1}
$$
第二行的下确界在 $X$ 远离固定点集、$a$ 在正紧段、$|k|$ 在有界区间内时有一致的严格正下盖，包括 $k=0$。准确地说，固定任意不含固定点的紧切线集合，结论在该集合上一致。第三行亦然。这里 $X$ 以轴距一二点归一。因而一张固定真面只需一个预定的非零动量，亦可改用 Fourier 支撑避开零点的任意非零 $L^2$ 面窗。

本页要点是分离处各插槽的相位可以沿一条圆周拆开。单用两个磁腿至多逼出纯幂磁二点，尚不足以得到这一结论。

## 高度趋零时的相位配平

取偶数 $n\ge2$ 和互隔正距的光滑紧支面窗 $\phi_i$，写 $P=\prod_i\xi(\phi_i)$。令
$$
 \begin{aligned}
   L_{X,k}(P)&=\int\sum_i e^{ik\cdot x_i} S_{n,X}(\mathbf x)
                          \prod_m\phi_m(x_m)\,d\mathbf x,\\
   R_{X,k,c}(P)&=\frac12\int \sum_i e^{ik\cdot x_i}
                \sum_{l\ne i} r_{il}^2 b_c(r_{il})D_{il}S_{n,X}(\mathbf x)
                           \prod_m\phi_m(x_m)\,d\mathbf x,\\
   b_c(r)&=\sum_j c_j\chi(2^{-j}r),\qquad r_{il}=|x_i-x_l| .
 \end{aligned}                                                      \tag{2}
$$
$S_n$ 为磁矩核，$D_{il}$ 为同一面法向的第 $i,l$ 混合二阶导数。$b_c$ 允许一般有界列。这里不将它与应力迹二点混用。取固定两窗积 $B_*$，使 $L_{X,k}(B_*)\ne0$。对 $k$ 在指定小邻域，可取两枚支在相近小片的非负非零窗，使相位的实部在两片同时严格正。由二点下盖可令分母离零有共同下界。置
$$
                   D=P-\frac{L_{X,k}(P)}{L_{X,k}(B_*)}B_* .
$$
在 $\mathcal K_k$ 仍先中心化。按[03 面上密度 (1)][score]及[整面 (7)](capacity.md)的同一平移换元，
$$
              \sum_j c_j(C_{j,k},D)_k=R_{X,k,c}(D).               \tag{3}
$$
这是有限项，因各组面窗支撑分离。还有
$$
 \boxed{\quad
       \left|\sum_j c_j
              (C_{j,k},(e^{-t\Lambda_k}-1)D)_k\right|
                     \le C_{P,B_*} t^\eta,\qquad |c_j|\le1 .
 \quad}                                                            \tag{4}
$$
$k$ 在固定紧集、分母有共同下界时常数一致，可取 $0<t<1$。

为核对 (4)，[整面 (6)](capacity.md)的证明只须两处改动。其一，[逐腿接触 (6)–(8)][contact]处理任意固定偶数腿。对第 $i$ 条近腿，公共系数仍乘 $E[P[i:e^{ik\cdot x_i}]]$，因为相位在平移中心，近腿的面权由该中心处的值替代，余下各腿保持不变。相加的主项恰为 $L_{X,k}(P)$，以两窗积配平即得小档可和余项。其二，本页还保留 $j>0$。对所有 $2^j$ 离零有固定下界的档，其 $\|C_{j,k}\|_k$ 之和由[动量稿 (6)](momentum.md)一致有界。$D$ 的时间差范数至多 $C t^\eta$，由[逐腿接触 (5)][contact]的原面与正高度差以及[动量稿 (3)](momentum.md)即可。因此 (4) 对完整级数成立。

## 正高度小量不依赖高度选择

反设存在 $X_m\to X,\ k_m\to k,\ a_m\le A_*$，$a_m>0$，以及 $|c_{j,m}|\le1,\ c_{0,m}=1$，使
$$
                     \left\|\sum_j c_{j,m}
                          e^{-a_m\Lambda_{k_m}} C_{j,k_m}\right\|_{k_m}
                              \longrightarrow0 .
$$
允许 $c_{\cdot,m}$ 是有界无限列，正高度级数按[整面稿](capacity.md)绝对收敛。抽子列使每个 $c_{j,m}\to c_j$。对任意固定 $t>0$，上式将 $a_m$ 换成 $t$ 后仍趋零。确实在 $A_*$ 处范数趋零，在 $t/2$ 处范数一致有界，由[动量稿 (5)–(6)](momentum.md)的统一可和上界即可。当 $t<A_*$，对同一向量在 $t/2$ 和 $A_*$ 的谱表示用 Hölder 得到 $t$ 处的对数凸上盖。$t\ge A_*$ 直接用压缩。

取上节的 $D$ 测试，$\|D\|_{k_m}$ 一致有界。对固定 $t$ 先送 $m\to\infty$，再按 (4) 送 $t\downarrow0$。由 (3) 的固定有限项和，以及[分离磁核][kernel]在各阶导数上的紧性，得到
$$
             R_{X,k,c}(P)=d L_{X,k}(P),\qquad
             d=\frac{R_{X,k,c}(B_*)}{L_{X,k}(B_*)}.                 \tag{5}
$$
这里对所有磁阶使用同一 $B_*$，故 $d$ 不依赖 $n$ 或测试位置。已知的切线弱收敛给磁矩的分布收敛，分离区间的一致光滑上盖足以识别全部所需导数。这一步没有假设切线变化时各 $\mathcal K_{k_m}$ 中的预测算子范数连续。

在 $n=2$ 代入 $D_{12}S_2=-K'_X(r)/r$，以相位和不为零的位移作点测试，得
$$
                        \gamma_X(r)b_c(r)=d,\qquad r>0 .
$$
同[整面稿 (8) 之后](capacity.md)，$b_c(1)=1$ 且所有正阶导数在一处为零，故 $d=\gamma_X(1)>0$， $\gamma_X$ 恒等于 $d$，并且 $c_j=1$ 对所有 $j$。特别 $d$ 为实数。

## 沿圆周拆开全部磁插槽

固定面上任意互异的 $x_1,\ldots,x_n$。由 (5) 及分离核的光滑性，令
$$
        d_i=\frac12\sum_{l\ne i}|x_i-x_l|^2D_{il}S_{n,X}(\mathbf x)
                         -d S_{n,X}(\mathbf x)
$$
则 $\sum_i e^{ik\cdot x_i}d_i=0$。对点组作共同面内转动，$d_i$ 不变，故
$$
                 \sum_i e^{iq\cdot x_i} d_i=0\qquad (|q|=|k|).
                                                                    \tag{6}
$$
若 $k\ne0$，这给每个 $d_i=0$。取单位向量 $u$ 使 $u\cdot x_i$ 两两不同，取 $v$ 为垂直的单位向量。在 (6) 写 $q=|k|(v\cos\theta-u\sin\theta)$。有限和是 $\theta$ 的整函数，实轴为零。令 $\theta=iT$，则各项绝对值为
$$
                     |d_i|\exp(|k|\,u\cdot x_i\sinh T).
$$
若有非零项，选其中 $u\cdot x_i$ 最大者并除去其指数因子，其余模长随 $T\to+\infty$ 都趋零，此项模长固定，矛盾。按[t13v 逐槽修正 (1)][slot]，各 $d_i=0$ 使 $V(f)=d\xi(f)$，故 $X$ 整场有尺度律。

也可用同时包括 $k=0$ 的证明。上段若 $k\ne0$，或 (6) 直接取 $k=0$，均知 $\sum_i d_i=0$。按[共面逐边 (2)][planar]这恰为全部磁矩的普通尺度 Ward 式。沿正倍率积分，得全部面磁矩以维数 $d$ 共同伸缩。碰撞集可由 Wick 界删除，且磁指数矩给面律。用[单面重建][single]即得整场。此法避免借用逐槽修正的存在证明。

## 极限的反向

若 $X$ 有尺度律，[整面稿 (9)](capacity.md)使完整的正高度环带和在任何紧支面窗上为零。由该稿的连续谱密度证明，$\sum_j e^{-a\Lambda_k} C_{j,k}=0$ 对每一个 $k$ 都成立。又 $G_{j,k}=0$，可在[动量稿 (9)](momentum.md)取两份三角列之差，得到
$$
                   \sum_j(1-|j|/n)_+ Z_{j,k}
$$
在每个固定 $k\ne0$ 下是强 Cauchy。$k=0$ 时用同一稿的零动量一阶差上盖。对极限作用 $\Lambda_k e^{-a\Lambda_k}$，由绝对收敛得零，故极限为零。反之，若 (1) 末行成立，作用这一有界算子给上一行。上两节作用在常切线列上给尺度律，作用于不含固定点的紧集上则证明一致正下盖。对逆时间原函数的下盖若 $a$ 可变，固定 $a=1$ 即可。

对非零 $f\in L^2$，选 $K<\infty$ 使 $\int_{|k|\le K}|\widehat f(k)|^2d^2k>0$。由[动量稿 (7)](momentum.md)及刚证的一致下盖，非固定切线上 (1) 的三个零值条件全不成立，即使允许频率间分别选择有限系数列。固定切线上可用同一三角列并以[动量稿 (9)](momentum.md)作支配收敛。这里对一般 $L^2$ 窗的正高度 $e^{-aA}C_j(f)$ 是按经时间平滑的有界映射延拓。

**边界**　结论 (1) 作用在指定的一枚水平动量，任何正半径都可。取得其中的零值仍是待解项。若每条实际切线上都有一枚这样的动量，可接[07 的去慢漂移][drift]得到 Comparator C。上游文件对象为动量稿 3f67773d006d、逐腿接触稿 d086632fd32a、逐槽修正稿 9dd89054b2f4，整面稿为本轮第一版。

[slot]: ../../20261211-ising-kac-fold/generator/velocity.md
[single]: ../../20261211-tangent-uniqueness/fk/single.md
[score]: ../../20261211-ising-c4-03-even-channel/plane/score.md
[contact]: ../../20261211-ising-c4-05/energy/contact.md
[kernel]: ../../20261211-conformal-locality/stress/kernel.md
[planar]: ../../20261211-conformal-locality/choice/magnetic/planar.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
