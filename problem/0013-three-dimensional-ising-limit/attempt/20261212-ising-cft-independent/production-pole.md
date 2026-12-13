# 低侧大角动量的主项与指数余项

取[低侧流失 (1)](production-low.md)和[三粒子谱端 (2)–(4)](triple-edge.md)的前提。仍用[无量纲角系数 (1)](symmetric.md)。对 $v$ 在二的充分小开邻域 $J$、$j$ 正偶，置
$$
 \begin{aligned}
    \alpha(x,v)&=\operatorname{arcosh}(1+2x/(v-1)),
                              \qquad \alpha(v)=\alpha(1,v),\\
    A_j(v)&=\frac2\pi\int_1^{1+\sigma}
             \frac{D(x,v)}{\sqrt{x(x+v-1)}}e^{-j\alpha(x,v)}\,dx,
                \qquad B_j(v)=\frac{A_j(v)^2}{2\sqrt v},
 \end{aligned}
$$
$\sigma>0$ 固定且充分小。$D(x,v)$ 是吸收角级数在实正转移 $v$ 处的值，$x$ 极近一时可在此正常求和。$A_j$ 是两个交叉切口靠近阈值的一段，并非整份振幅。则对某个 $c>0$，
$$
  \boxed{\quad
      \|e^{j\alpha}(M_j-A_j)\|_{L^2(J)}
        +\|e^{2j\alpha}(I_j-B_j)\|_{L^1(J)}
                          \le C e^{-c j}.
         \quad}
 \tag{1}
$$
这里未对前述绝对值和范数作能量解析代换。主项有一致渐近
$$
  \boxed{\quad
         e^{j\alpha(v)} A_j(v)\sim\frac{4\pi}{j\log^2 j},\qquad
         e^{2j\alpha(v)} B_j(v)
                  \sim\frac{8\pi^2}{\sqrt v\,j^2\log^4 j}.
                    \quad}
 \tag{2}
$$
尤其在整个 $J$ 上有
$$
           \boxed{\quad
              \Lambda_I(v)=2\alpha(v),\qquad
              a(v)=(v-1)\sinh^2\!\frac{\Lambda_I(v)}2
                                     =T(v)=\frac{4v}{v-1}.
                     \quad}
 \tag{3}
$$
$\Lambda$ 总按[邻域积分](production.md)解释。即使有其它双粒子阈值落在 $J$ 内也适用。

## 两侧 Cauchy 边缘给平方可积的误差

在[二旁的共同圆盘](triple-edge.md#两条解析带在一处相切)，使用[交叉低切口 (4)](turning.md)的扣除。在二旁的一个上半矩形及其反射矩形，令 $M_j^+(z)$ 为[色散积分给出的全纯分波](arc.md#从色散积分到真实边缘)，$M_j^-(z)=\overline{M_j^+(\bar z)}$。按该交叉扣除，存在 $\lambda>\alpha(2)$ 使
$$
             |M_j^\pm(z)-A_j(z)|
                          \le C e^{-j\lambda}/|\operatorname{Im}z| .
 \tag{4}
$$
确实在角带略过 $\alpha(2)$ 时，平移参数 $b=0$ 的乘积仍严格在半径十内，两端分母 $x-t,x-u$ 的潜在零点只在低段。按所引 (4) 用分子差商抵消到该角带，剩下的能量分母仅有 $x-z$，给 (4) 的上盖。低段在小实角有通常 Poisson 积分系数 $A_j$，再按能量延拓，$\sigma$ 先固定，$\lambda$ 的超出量可很小。$A_j$ 在跨实线的共同邻域全纯且实轴取实值。未用[漏弧稿](arc.md)的两项额外假设。

$M_j^+$ 的实边缘是 $M_j$，下侧为其复共轭。对稍小实段 $J_1$ 有
$$
           \|I_j\|_{L^2(J_1)}
                           \le C e^{-j(\alpha(2)+c_1)},\qquad c_1>0 .
 \tag{5}
$$
为此先按[低角核 (1) 的末段](pair-angle.md#收缩性消去对数分母的发散项)，在二附近一枚固定紧段有 $\|I_j\|_\infty\le C e^{-c_0 j}$，$c_0>0$。该稿用共同复角带得到这一严格正指数。再由[真空角带 (4)](vacuum-lsz.md)在充分小 $J_1$ 上有
$\|I_j\|_1\le C e^{-j(2\alpha(2)-c_0/2)}$，因为 $\lambda_3(2)=\alpha(2)$，必要时先减小 $c_0$。二者相乘即得 (5)。

令 $\chi$ 为 $J_1$ 内、二旁恒一的光滑截断，写
$$
                 C_j(z)=\frac1\pi\int
                                \frac{\chi(v) I_j(v)}{v-z}\,dv .
$$
其两侧分布边缘差为 $2i\chi I_j$。边缘的 $L^2$ 范数至多为 $2\|\chi I_j\|_2$，因为实轴 Cauchy 核的 Fourier 乘子是半轴指标乘模为二的常数（也可在离轴高度 $y$ 先乘 $e^{-|y||\xi|}$ 再取极限）。同时 $|C_j(z)|\le C\|I_j\|_2/|\operatorname{Im}z|$。故在二附近
$$
                          M_j^\pm-A_j-C_j
$$
接合为全纯函数，由[分布边缘接合](vacuum-cut.md#割面上的粗控制)。在更小实段对其模的对数用固定半径圆周次平均，(4)、(5) 的 $|\operatorname{Im}z|^{-1}$ 在取对数后可积，故有 $C e^{-j(\alpha(2)+c_2)}$ 的一致上盖，$c_2>0$。加回 $C_j$ 的 $L^2$ 边缘并缩小 $J$，得到 (1) 第一项。

## 吸收主项

在[低端吸收 (5)](length.md)换成[无量纲单位](symmetric.md)，原振幅除以 $8\sqrt{4m^2}=16m$，故对 $v$ 在该闭小段上
$$
             D(1+y,v)\sim\frac{2\pi^2}{\log^2 y}
                         \quad(y\downarrow0).
 \tag{6}
$$
严格说有同一零谐波加 $O(y^2(1+|\log y|)^C)$。换元 $r=\alpha(x,v)-\alpha(v)$，$dr=dx/\sqrt{x(x+v-1)}$，$x-1\asymp r$，于是 $e^{j\alpha}A_j$ 是
$(2/\pi)\int D(x(r),v)e^{-jr}dr$。用 $r=u/j$，在 $u\le\sqrt j$ 用 (6) 支配，在其余部分用指数尾，得 (2)。

由
$$
                   2\sqrt v\, I_j=|M_j|^2+v L_j
$$
及[流失增益 (1)](production-low.md)，在更小 $J$ 上 $L_j e^{2j\alpha}$ 的积分指数小。再用 (1) 第一项、(2) 及 Cauchy–Schwarz 比较模方，得到 (1) 第二项。特别
$$
           j^2\log^4 j\, e^{2j\alpha(v)} I_j(v)
                         \longrightarrow 8\pi^2/\sqrt v
                              \quad\text{在 }L^1(J).
 \tag{7}
$$
严格小于 $2\alpha(v)$ 的指数在 $v$ 的某个邻域可求和，严格大于的则在任意足够小邻域都有指数增长，故得 (3)。这里还保留 (1) 的指数精度，后续可用在随 $j$ 缩小的能量窗，而无需把 (7) 当作逐点渐近。
