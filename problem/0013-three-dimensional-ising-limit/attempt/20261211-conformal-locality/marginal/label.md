# 移动角带不能沿质量的非特征曲线集中

Lacia。取[截断零旋转 (1)–(5)](drift.md)的模型、空间及候选输入。另用 03 [角相位 (4)–(5)][phase]及其中引用的共同局域提升。设 $w_i$ 是有界内部波，
$$
        [w_i]\in P_{\rm int}\mathcal K_c,\qquad
           \lim_\omega\|\mathbf1_{|J_i|\le L}w_i\|=0
                        \quad(0<L<\infty),\qquad J_i=M_i S_i .
                                                                    \tag{1}
$$
$S_i$ 是整数静止自旋。按 03 [径向族 (1) 前][radial]，第一条件指张上任意固定外波均落在两楔支撑 $\mathcal T$ 中，特别质量上端谱紧。可取跨切线列，不要求伸缩律、真实二阶矩在极限没有余量或 $|S_i|$ 有共同上盖。以下取 $2ab=k^2+M^2$。

## 曲线

固定质量平方内紧段 $I\subset[0,\infty)$。设 $f_i$ 在 $I$ 的某个共同邻域中实光滑，各正阶导数逐阶有共同上盖，且
$$
       \sup_{i,s\in I}s f_i'(s)<1 .
$$
允许任意加常数。取 $Z_i\subset\mathbb R$，同一集合内两点相距至少某个固定 $d>0$。对 $r_i\downarrow_\omega0$ 有
$$
 \boxed{\quad
  \lim_\omega
    \left\|\mathbf1_{\{M_i^2\in I,\quad
      \operatorname{dist}(\log|J_i|-f_i(M_i^2),Z_i)\le r_i\}}w_i
    \right\|=0 .
        \quad}                                                      \tag{2}
$$
原谱的 $J_i=0$ 一律略去。$Z_i$ 可有无限多个点。下列读数都适用。

* $\log |J_i|$。
* $\log |S_i|$，在正质量紧段上取 $f(s)=(\log s)/2$。
* $\log(|J_i|/(q^2+M_i^2))$，任意固定 $q\ne0$，亦可让 $q$ 在离零的紧段中变动。此项允许 $I$ 含原点。

按下面的证明，若放宽斜率条件，只能在
$$
                       2 b A\,f'(M^2)=1                           \tag{3}
$$
的部分留有图质量。$A=a-a_0$ 是反轴的远端动量，$f'$ 是 $f_i'$ 的超滤极限。这是放大空间中的必要条件。因为 $0\le 2b A\le M^2$，上面三种情形均没有这种部分。

## 交换标签

取实光滑 $\eta$ 支在 $(-d/3,d/3)$，在零点邻域等于恒等函数，置
$$
     p_i(x)=\sum_{c\in Z_i}\eta(x-c),\qquad
           h_i(x,s)=p_i(x-f_i(s)).
$$
缩小共同邻域并在 $s$ 上光滑截平即可延至整轴，仍使各阶导数一致有界。用一条稍大的紧段做截平，使公式在 $I$ 附近精确。取所有 $h_i$ 的第一变量平移的闭包 $\mathcal D$，拓扑为各紧集上的 $C^\infty$ 收敛，这是紧可度量空间。平移记为 $\theta_l h(x,s)=h(x+l,s)$。

实验室空间转动的整数生成元记作 $\mathcal J_i$。取充分慢的 $N_i\to_\omega\infty$，使 $|J_i|\le N_i^2$ 的质量在 $w_i$ 上趋零。取
$$
           d_i=\theta_{\log\max(\sqrt2|\mathcal J_i|,N_i)}h_i .
$$
这是由谱演算定义的 $\mathcal D$ 值标签。任何 $\Phi\in C(\mathcal D)$ 读它都是实验室角的有界乘子，相邻整数差一致趋零。因此在整个能量紧超积上 $\mathcal R(\Phi)=[\Phi(d_i)]$ 与目标的局域网对易。也与时空平移对易，确实在有界能带上，平移酉在转动共轭下有共同算子连续模，故用有限角阶卷积及相邻差即可。这两步同 03 角相位稿 (4)。这里不能把 $d_i$ 直接说成真实长度的交换标签。

记 $\Pi$ 为到 $\mathcal T$ 的投影。令 $E$ 由 $\mathfrak B$ 和三份平移酉在 $\mathcal T$ 上生成。压缩
$$
             \Phi\longmapsto \Pi\mathcal R(\Phi)|_{\mathcal T}
$$
是交换子代数 $E'$ 中的含幺完全正映射。可取正规放大，使之成为交换标签 $d_*$。具体地，在闭张成
$\overline{\operatorname{span}}\{\mathcal R(\Phi)z:\ z\in\mathcal T\}$ 上，将 $X\in E$ 放成
$\mathcal R(\Phi)z\mapsto\mathcal R(\Phi)Xz$，由正矩阵和压缩在 $E'$ 得有界，有限和上的矩阵元给正规性。$\mathcal R$ 在此处是乘法表示。以下用 $d_*$ 表其谱变量。这个放大不要求 $\Pi$ 与 $\mathcal R$ 对易。

取固定归一外波 $\varphi(b,k)$，光滑紧支，$b$ 离零。取 $v=[\varphi\otimes w_i]$ 放在该放大内。$v$ 上 $(d_*,b,k,M^2)$ 的联合律恰为原列在
$$
        \left(\theta_{\log |J_i|-\log b}h_i,\ b,\ k,\ M_i^2\right)
                                                                    \tag{4}
$$
上的弱极限，外测度为 $|\varphi(b,k)|^2db\,dk/b$。先以乘积函数读，截 $M_i$ 于固定大紧带。对标签测试 $\Phi$ 可沿平移参数作任意小宽度卷积，一致逼近且沿平移有一致导数。逐质量和有号自旋取 $R=|J_i|$，按照 03 相位稿 (5) 比较
$$
        L=\sqrt2\mathcal J_i/R
            =L_0+ i\sqrt2\partial_\phi/R,\qquad
               L_0=\pm\operatorname{sgn}(J_i)/b .
$$
$\phi$ 的轨道导数在该外波支撑上的系数有共同上界。$|L_0|$ 有共同正上下界。对 $x\mapsto\Phi(\theta_{\log R+\log|x|}h_i)$ 先加稍宽的光滑紧窗，有限阶导数对 $R$ 一致。一次 Duhamel 比较 $L,L_0$ 的此种函数在外波上差 $O(1/R)$；对窗本身同算即可撤窗。因 $R>N_i^2$，在该窗内没有下端截平的代价。由 (1) 去掉截断，等距性及乘积测试的稠密性给 (4)。真谱中 $\log|J_i|$ 仅在原本与质量共同的坐标中读取。

## 非特征部分

在放大中用实函数
$$
           F=d_*(\log b,M^2),\qquad
           F_x=(\partial_x d_*)(\log b,M^2) .
$$
可在 $a,b$ 紧盒并且 $b$ 离零处计算。在 $I$ 内 $\partial_s d_*=-f'(s)\partial_x d_*$，这是所有标签经所取原列收敛后的性质。更准确地，先按超滤取 $f_i'$ 的极限，再用 (4) 即得这条关系于 $v$ 的谱测度上。
[导数稿 (2)、(5)](drift.md)给
$$
       i[F,F_R]\longrightarrow
                (k/b)\big(1-2b A f'(M^2)\big)F_x                    \tag{5}
$$
在 $v$ 的上述谱段中按固定槽读取。式中 $F_R$ 是反轴截断生成元，链式先对一般的 $d_*$ 用，再在联合测度中代入导数关系。$A$ 与 $a,b,k$ 强对易且从属于 $E$。$a$ 的有限上端使得 $F_R$ 对每个固定 $R$ 为有界算子。

在 $F=0$ 的谱子空间上左边两槽压缩恒为零。用 $v$ 乘上任一联合谱子集作两个相同的槽，若 $F=0,F_x=1,M^2\in I$，则 (5) 迫使 $k(1-2b A f'(M^2))=0$ 几乎处处。$k=0$ 在 $v$ 上为零测，故只余 (3)。原列落在 (2) 所示事件时，(4) 中的 $h_i$ 在所读点函数值绝对值至多 $r_i$ 且第一导数为一。对联合谱的闭条件先放宽任意固定宽度，再缩至零，即给 (2)。

**边界。** 不得把这个结论换成整个 $(\log |J|,M^2)$ 平面相对于面积的绝对连续。也没有给宽度趋零的速率。若用 $\log |J|-\log M^2$，则在 $M_0^2=0$ 上 (3) 仍可能成立。

[phase]: ../../20261211-ising-c4-03-even-channel/cone/phase.md
[radial]: ../../20261211-ising-c4-03-even-channel/cone/radial.md
