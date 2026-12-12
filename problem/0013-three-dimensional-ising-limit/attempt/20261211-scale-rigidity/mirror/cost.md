# 固定对数段只需要终点短长度首项的次指数上盖

固定[零质量方向 (1)–(6)](casimir.md)与[长段 (1)–(3)](long.md)的实际切线及候选输入。另用本端[缩盘时间轴 (6)][tiny]、t16x [全角图 (4)][whole]。不要求二点为幂。下文只计算固定总次数的代价。令 $\theta=2\beta-1\in(0,1/2)$，$l=|m|\le j$，
$$
        B_{j,m}=\frac{1}{(2j+1)((j-l)!(j+l)!)^2}.
$$
这里不含有限宽稿中利用二点幂引入的 $j^{-3\delta}$。以 $H_j(X)$ 表 06 [短长度 (1)][short]在 $r=1,\ |S|\le j$、翻号奇、$\Lambda\le1$ 的**系数** $w\mapsto c_X(w)$ 的范数，$j<2$ 可用 $H_2$。每阶有限，不对低质量余项的常数作任何增长要求。

## 两端的费用

<!-- dag
id: mirror-angular-cost
claim: 每枚实际切线，零质量方向的第 j 次第 m 行在单位共同带的平方范数除以 1/((2j+1)((j−|m|)!(j+|m|)!)²)，介于常数乘 (j+1) 的负 2(2β−1) 次幂和常数乘 06 短长度有限静止自旋首系数范数的平方之间。只需终点该系数范数次指数即可在固定对数段取得角移与速度取等的高阶极限，未证这种次指数上盖。
use: [mirror-casimir-charge, mirror-long-speed, ../traceprobe/tiny.md, ../../20261211-ising-kac-fold/mellin/whole.md, ../../20261211-c4-06-exterior-response/disk/short.md#低质量首项]
-->

则有全角一致的
$$
     \boxed{\quad
        c (j+1)^{-2\theta}
         \le \frac{N_{j,m}^X(1)}{B_{j,m}}
                     \le C H_{\max(j,2)}(X)^2 .
         \quad}                                                     \tag{1}
$$
尤其对固定 $I=(s,s+T]$，在[长段稿 (2)](long.md#端点与余量)的相邻角移和归一法下，
$$
 \begin{aligned}
      L_{j,m}(I)
       &\le 2T(1+\beta/j-b_{j,m})\\
       &\qquad+\frac{C}{j}
            \left(1+\log(j+1)
               +\log^+ H_{\max(j,2)}(X_{[e^{2(s+T)}]})\right) .
 \end{aligned}                                                       \tag{2}
$$
取 (1) 的上界于终点、下界于始点，代入该稿的精确换元式即可。只要终点的 $\log^+H_j=o(j)$，即使只沿一列，也给固定段、$|m|=o(j)$ 上谱量归一后的两种速度偏差及移位平方误差趋零。每份 $\|u_m\|^2$ 都趋于 $T$，由同一端点上盖和相邻两行的配对下盖。此条件未证。

## Casimir 筛阶不损失指数

沿[零质量系数稿](casimir.md#无负质量幂的筛选)，固定单位带的输入 $v$。取静止自旋 $s'$，置 $n=|s'|$，$d_*=\max(n,l)$。仅 $d_*\le j$ 留下。按 t16x [全角多项式 (4)][whole]，在该行
$$
              v_{m,s'}=P_{m,s'}(b,k)F_{s'}(M,E) .
$$
行编号与原稿的普通角可相反。多项式的总动量次数为 $d_*$，允许 $b^{-1}$。将 $F_{s'}$ 依 12 筛到 Casimir 阶 $j$ 后，在 $E$ 中只剩至多 $j-d_*$ 次。于是偶部的
$[\zeta^{-l}E^{j-l}]$ 只需 $P_{m,s'}$ 的
$[\zeta^{-l}E^{d_*-l}]$；该项按次数无 $M$ 因子。取 $M=0$ 后，在原稿四根式中配出 $d_*-l$ 对 $k^2+4b^2=4bE$，余下
$$
        (-1)^{s'} E^{d_*-l}(4b)^{-l}(k\pm i2b)^{2l}.
$$
其偶部的所要系数模等于 $|d_l|$，$d_l$ 见[零质量系数稿](casimir.md#无负质量幂的筛选)。因此在全静止列同时除去 $d_l$，只余模一的因子，无角频放大。

记 $q=j-d_*$，两份 Jacobi 指数为 $a_1,a_2\ge0$，$a_1+a_2=2d_*$。筛后首项 $[E^q]$ 由 Rodrigues 公式及分部积分给出
$$
    \frac{
      \displaystyle\int_{-1}^1
        (1-u)^{a_1+q}(1+u)^{a_2+q}
           \frac{\partial_E^q F_{s'}(M,Mu)}{q!}\,du
    }{
      \displaystyle\int_{-1}^1(1-u)^{a_1+q}(1+u)^{a_2+q}\,du
    } .
$$
这里是正概率平均。确实将 $F_{s'}(M,Mu)$ 与第 $q$ 次 Jacobi 多项式配对，导数全部转到 $F_{s'}$ 上。取 $F_{s'}=E^q$ 定归一，$M^q$ 抵消，所得即上式。

02 [Hankel 最高行 (3)][hankel]写成
$$
       x^{d_*}F_{s'}(M,M+x)
             =\int_0^1 J_{2d_*}(2\sqrt{h x})G_{s'}(M,h)\,dh .
$$
对 $F_{s'}$ 取 $q$ 次导数再除 $q!$。核的 $x^k$ 系数绝对值为
$h^{j+k}/(q!\,k!\,(j+d_*+k)!)$。在 $|x|\le2M$ 上用
$\sum y^k/(k!)^2\le e^{2\sqrt y}$，再对 $h^j$ 用 Cauchy，有
$$
     \sup_{|u|\le1}
          \frac{\|\partial_E^q F_{s'}(M,Mu)\|}{q!}
        \le \frac{e^{2\sqrt{2M}}}{(j-d_*)!(j+d_*)!\sqrt{2j+1}}\,
                                    \|G_{s'}(M,\cdot)\|_{L^2(dh)} .
                                                                    \tag{3}
$$
由于 $d_*\ge l$，此处分母不会小于 $1/\sqrt{B_{j,m}}$。乘同一枚 Gevrey 质量窗 $\chi(M)$ 吸收指数，按质量、重数和静止自旋平方求和，右边的 $G$ 平方总量至多 $C\|v\|^2$。故送入 06 的短长度向量范数至多 $C\sqrt{B_{j,m}}\|v\|$。真实支撑由 12 的筛选极限给出，本页只对极限后的向量计费。应用 $H_{\max(j,2)}$ 即得 (1) 的上盖。

## 单磁比较带给下盖

取 $h$ 变量的非负实光滑窗 $f_j$，支在
$$
      1-\frac{1}{2(j+1)} < h < 1-\frac{1}{4(j+1)}
$$
内，为固定非零形状的伸缩，普通二次范数一。令
$$
   G(E)=\int J_{2l}(2\sqrt{hE}) f_j(h)\,dh,\qquad F(E)=E^{-l} G(E).
$$
则 $F(E)$ 的时间轴单磁波在 $P_1$ 内。具体地，$F(|x|^2)$ 在辅助实平面为径向 Schwartz 函数，Fourier 支在半径严格小于二的盘。由平面 Hankel 公式，
$(x_1+i x_2)^{2l}F(|x|^2)$ 有该支撑且为 Schwartz。原点处 $F$ 的整性由 Bessel 级数给出，实无穷远去掉多项式因子保留快降。验证 $F$ 本身的 Fourier 支撑，可对复 $x$ 用
$|\Im\sqrt{x_1^2+x_2^2}|\le|\Im x|$ 和整数阶 Bessel 圆周积分在 $|x_1^2+x_2^2|\ge1$ 估指数型，其余用一元紧盘上界。由平面 Paley–Wiener 得支撑。于是用[缩盘时间轴 (6)][tiny]所述的径向表示和共同上盖得 $F\in P_1\mathcal H$。再用[动量导数][tube]乘 $p_{\operatorname{sgn}m}^{\,l}$ 仍在带内，记所得单磁波为 $v$。

按[零质量系数 (1)](casimir.md)，
$$
       |c_{j,m}^X(v)|=\frac{\int h^j f_j(h)\,dh}{(j-l)!(j+l)!}
                      \ge c \sqrt{B_{j,m}} .
$$
另一方面 $|p_\pm|\le E$，故
$$
    \|v\|^2\le\int_0^\infty S_X(E)|G(E)|^2dE,\qquad
    S_X(E)\le C(1+E^\theta).
$$
后式由 $\rho_X((0,E])\asymp h_X(E)^2$ 和滑动幂。Hankel 等距给 $\|G\|_2=1$，且
$$
     \int E|G(E)|^2dE
        =\int\left(h|f_j'(h)|^2+\frac{l^2}h |f_j(h)|^2\right)dh
                   \le C(j+1)^2 .
$$
可对 Bessel 核用微分方程再作分部积分。按 $\theta$ 插值得 $\|v\|^2\le C(j+1)^{2\theta}$，证 (1) 下盖。

[tiny]: ../traceprobe/tiny.md
[tube]: ../traceprobe/tube.md
[whole]: ../../20261211-ising-kac-fold/mellin/whole.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[hankel]: ../../20261211-ising-c4-02-entropy/front/hankel.md
