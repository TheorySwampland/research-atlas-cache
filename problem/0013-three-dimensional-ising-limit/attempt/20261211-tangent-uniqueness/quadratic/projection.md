# 分处两站的重叠投影与可加的动量带质量

沿用[正源二次对偶](overlap.md)中的全尺度输入、原格 Fourier 约定与记号。特别是 $g=\widehat G$、$b=g*g$，环面用归一 Haar 测度 $dk$。取两个独立副本 $\sigma,\tau$。令 $\Pi$ 为到 $\{\sigma_z\tau_z:z\in\mathbb Z^3\}$ 闭线性张成的正交投影，置
$$
 P_{ab}(x)=G(a,x)G(b,x),\qquad
 \mathcal E(P,Q)=\int_{\mathbb T^3}\overline{\widehat P(k)}\widehat Q(k)\,b(k)^{-1}\,dk.
$$
由[投影方差公式](overlap.md)，
$$
 E[(\Pi \sigma_a\tau_b)(\Pi\sigma_c\tau_d)]
                          =\mathcal E(P_{ab},P_{cd}).
$$
下文用 $|\,\cdot\,|$ 表示最大范数。定义
$$
 M(k)=g(k)^2/b(k),\qquad
 \Lambda(R)=\int_{|k|\ge1/R} M(k)\,dk,\quad R\ge1 .
$$
由 $g(k)\asymp\chi_s$、$b(k)\asymp J_s$（$s=1\vee|k|^{-1}$）知 $M(k)\asymp |k|^{-3}$，故 $\Lambda$ 非减，$\Lambda(2R)-\Lambda(R)\asymp1$，$\Lambda(R)\asymp 1+\log R$。

**结论。** 原格点 $a,b,c,d$ 中的重复标签允许跨对出现。令 $R=\min(|a-b|,|c-d|)\ge1$，$u\in(a,b)$、$v\in(c,d)$ 表示分别遍历两枚标签，记 $[t]_+=\max(t,0)$。则
$$
 \frac{\mathcal E(P_{ab},P_{cd})}{G(a,b)G(c,d)}
    =\sum_{u\in(a,b),\,v\in(c,d)}
       [\Lambda(R)-\Lambda(1\vee|u-v|)]_+ + O(1).                    \tag{1}
$$
余项为与端点、比例、方向无关的绝对常数上盖。特别地，
$$
 \|\Pi \sigma_0\tau_x\|_2^2
       = 2 G(0,x)^2[\Lambda(|x|)+O(1)].                              \tag{2}
$$
若两对只共一端、另外两点相距至少 $R$ 的固定正倍数，则 (1) 的主项为一份 $\Lambda(R)$。

当 $r=\min(|x|,|y|)\to\infty$ 时，(2) 给出原格实际二点比
$$
 \frac{G(0,x)}{G(0,y)}
 =
 \frac{\|\Pi\sigma_0\tau_x\|_2}{\|\Pi\sigma_0\tau_y\|_2}
 \sqrt{\frac{\Lambda(|y|)}{\Lambda(|x|)}}
 \left(1+O\left(\frac1{\log r}\right)\right).                      \tag{3}
$$
若 $|x|,|y|$ 可比，平方根也可吸收入误差。共同首项 $\Lambda$ 有逐带可加性。对于投影本身，(3) 仍未给出各固定倍率比的收敛。[动量带刚性](rigidity.md)给出直接从 $M$ 的无归一读数反推二点唯一性的条件。

## 一条长边的两端

令 $a=0$、$b=z$，$d=|z|\ge1$，$H_z=P_{0z}/G(0,z)$。对二幂 $s\ge1$，取动量带 $I_s=\{(2s)^{-1}\le|k|<s^{-1}\}$，把 $|k|\ge1$ 的部分也并入 $I_1$。写
$$
 \|F\|_{[s]}^2=\int_{I_s}|F(k)|^2/b(k)\,dk .
$$
有
$$
 \begin{aligned}
 \|\widehat H_z-(1+e^{-ik\cdot z})g\|_{[s]}
        &\lesssim (s/d)^{1/2} &&(s\le d),\\
 \|\widehat H_z\|_{[s]}&\lesssim d/s &&(s\ge d).                    \tag{4}
 \end{aligned}
$$
第二行直接由 $|\widehat P_{0z}|\le g*g=b$，因为这是 $g$ 与乘相位的 $g$ 的卷积。故左端至多 $C\sqrt{J_s/s^3}/q(d)=Cq(s)/q(d)$。此卷积公式只需 $g\in L^1$，两边的 Fourier 系数逐项相同。

为证首行，先看一个以任意点为心、支撑半径 $C t$ 的格函数 $F$，有
$$
 \|F\|_\infty\le A q(t),\qquad
 \|\nabla F\|_\infty\le A q(t)/t ,
$$
其中梯度取单位格差。由 Parseval 和 $b\asymp J_s$，
$$
 \|\widehat F\|_{[s]}
 \lesssim A\sqrt{J_t/J_s}\min(1,s/t)
 \lesssim A
 \begin{cases}
       (s/t)^{1/2},&s\le t,\\
       (t/s)^{\eta/2},&s>t.
 \end{cases}                                                        \tag{5}
$$
第一步对差分使用了 $\sum_i|e^{ik_i}-1|^2\gtrsim s^{-2}$ 于 $I_s$。第二步用[尺度幂界 (2)](overlap.md)。

取 $d$ 充分大，按[正源稿的分解](overlap.md)写 $G=\sum_t g_t$，各空间壳为二幂 $t$，函数支于 $Q_{2t}(0)$，上式可取 $A=C$。固定 $t_0$ 为至多 $d/16$ 的最大二幂。靠近零点，把 $H_z$ 的 $t\le t_0$ 部分同 $G$ 的相应部分相减，得到
$$
               g_t(x)\left(\frac{G(z,x)}{G(0,z)}-1\right).
$$
由[相对梯度 (6)](overlap.md)，此式在 (5) 可取 $A=C t/d$。靠近 $z$ 亦同。两处的截止支撑不相交。余下的 $H_z$ 乘有 $1-\phi(|x|/t_0)-\phi(|x-z|/t_0)$，按 $|x|$ 分成 $t\gtrsim d$ 的壳。每壳在 (5) 可用 $A=C$，因为两端距离都至少是 $t$ 的固定正倍数，且 $q(t)\lesssim q(d)$。被减去的两个 $G$ 的 $t>t_0$ 部分也各用 $A=C$。

对 $s\le d$ 求和。近端壳中 $t\le s$ 的总量为 $O(s/d)$，$s<t\le t_0$ 的总量为 $O((s/d)^{1/2})$。$t\gtrsim d$ 的壳同样可和，得到 (4)。虽 $G$ 未必属于 $\ell^2$，这里其空间分解在每个 $I_s$ 都由 (5) 绝对收敛于所用范数，且在分布意义下收敛到 $g$，故可在带内作此比较。有限小 $d$ 的情形由第二行所用的卷积上界和 $\|g\|_{[s]}\asymp1$ 直接得到。

## 跨带求和

传回任意位置。对 $s\le R$，(4) 允许将两个归一后的 Fourier 项分别替换为
$$
       (e^{-ik\cdot a}+e^{-ik\cdot b})g(k),\qquad
       (e^{-ik\cdot c}+e^{-ik\cdot d})g(k),
$$
乘积积分的误差至多 $C(s/R)^{1/2}$，因为每一项的带范数都一致有界。对 $s>R$，较短的一对贡献至多 $C R/s$，另一项有界。因此丢掉 $|k|<1/R$ 并作上述替换总共只需 $O(1)$。跨过截止的单带可直接用有界性。

剩下要对 $w=u-v$ 求
$$
 \int_{|k|\ge1/R} e^{ik\cdot w} M(k)\,dk
             =[\Lambda(R)-\Lambda(1\vee|w|)]_+ +O(1).                 \tag{6}
$$
$w=0$ 时由定义立即成立到固定常数。若 $w\ne0$，在 $|k|<1/|w|$ 用 $|e^{ik\cdot w}-1|\le 3|k|\,|w|$，带误差可和。

在剩余区域选 $|w_i|=|w|$。$g$ 沿每个坐标的绝对值非增，$b=g*g$ 也有此性质。后者先固定横向卷积变量，沿第 $i$ 坐标卷积两个偶且单调的函数。把函数分层为圆周上关于零点对称的弧指标，弧的交长随中心距非增，积分即得。对 $I_s$ 的每个该方向截面，施加 $|k|\ge\max(1/|w|,1/R)$ 后，至多分成固定个同号区间。每个区间上 $g^2,b$ 都单调，且分别与 $\chi_s^2,J_s$ 可比。因此 $M$ 的上确界和总变差至多 $C\chi_s^2/J_s\lesssim s^3$。沿 $k_i$ 作有界变差积分，付 $C s^3/|w|$，横向面积至多 $C/s^2$。对 $s\lesssim |w|$ 求和仅需 $O(1)$。这证明 (6)，也就证明了 (1)。
