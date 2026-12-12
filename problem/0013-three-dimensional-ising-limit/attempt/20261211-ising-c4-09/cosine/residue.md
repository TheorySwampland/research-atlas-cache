# 首极点留数的二次远移与全律识别

在任意实际磁切线 $X$ 上，取非负非零光滑紧支窗 $f$，记
$$
 Q_X(h)=\frac{\mathcal L_X(e^{X(h)})}{E e^{X(h)}},\quad
 F_X(f)=\text{首根倒数},\quad
 p_X(f)=\operatorname*{Res}_{z=\mathrm i} Q_X(z f/F_X(f)).
$$
采用[磁荷传递][charge]、[远端严格 Rayleigh][remote]、[两盒磁荷修正 (2)][cubic]、[首根恢复全律][first]及各自上游。按这些候选前提，$p_X(f)>0$，随切线和固定窗族连续，且
$$
    p_X(c f)=p_X(f),\qquad p_{cX}(f)=c^{-1}p_X(f)\quad(c>0).
$$
下文新增远移公式以及与[角点积分](corner.md)的联系，尚待独立审读。

## 二次项恢复首根

对另一非负光滑紧支概率窗 $g$，写 $g_L=\tau_{L e_1}g$、$K_X(L)=E[X(0)X(L e_1)]$。只使用 $t\ge0$ 一侧沿解析分支取得的系数。则某个 $\eta>0$ 给
$$
 \boxed{\quad
     [t^2]\frac{p_X(f+t g_L)}{p_X(f)}
        =\frac{K_X(L)}{F_X(f)^2}
            +O_{X,f,g}\big(K_X(L)L^{-\eta}\big).
       \quad}                                                       \tag{1}
$$
这里 $g$ 若不归一，右边主项再乘 $(\int g)^2$。注意取的是留数本身的相对增量，不是对数的二阶导数。

置 $F=F_X(f)$，取 $\mathrm i$ 周围固定小圆 $\mathcal C$，正向，不含原点及其它零点。写
$$
      q(z)=Q_X(z f/F),\quad b(t,z)=Q_X(ztg/F),\quad
      q_L(t,z)=Q_X(z(f+t g_L)/F).
$$
在 $\mathcal C$ 上，当 $|t|$ 充分小时，[两盒修正][cubic] 给
$$
 q_L(t,z)=q(z)+b(t,z)
       -K_X(L) q(z)b(t,z)\big(q(z)+b(t,z)\big)
       +O(K_X(L)L^{-\eta}).                                        \tag{2}
$$
说明复参数使用。两个局部指数各自除以均值后，绝对一阶矩在该圆及小 $t$ 复闭盘上一致有界，因为分母离零，Wick 控制实部指数。原格投影估计分别用于实部和虚部；分子中两枚中心化读数的奇偶交叉按[修正稿 (2) 后][cubic] 给热量级 $O(P)$，$P\lesssim K_X(L)L^{-\eta}$。分母为 $1+K_X(L)q b+O(P)$，可一致相除。这里用到该文的二盒强化，单独用其[多盒稿 (2)](../../20261211-scale-rigidity/response/addition.md) 的磁荷误差不足。

复闭盘还可选得使未归一配分在 $\mathcal C$ 内只有一枚简单零点。确实单窗分母乘积有此性质，在边界上联合分母与乘积之比一致趋于一，Rouché 即可。$t$ 实且非负、接近零时，该零点为 $z_*=\mathrm i F/F_X(f+t g_L)$。由留数的变量换元，
$$
               p_X(f+t g_L)=\frac{1}{2\pi\mathrm i}
                       \oint_{\mathcal C}\frac{\mathrm i}{z}q_L(t,z)\,dz .
$$
因 $b(t,z)=zt/F+O(t^3)$，(2) 的二次项只有 $-K_X(L)q(z) z^2/F^2$ 与一致小误差。乘以 $\mathrm i/z$ 后，$-\mathrm i z$ 在极点恰等于一。Cauchy 控制余项二次系数，得到 (1)。

特别对固定非负非零参考窗 $f_0$，
$$
        \frac{F_X(f)}{F_X(f_0)}
           =\lim_{L\to\infty}
             \left(\frac{[t^2]p_X(f_0+t g_L)/p_X(f_0)}
                        {[t^2]p_X(f+t g_L)/p_X(f)}\right)^{1/2}.     \tag{3}
$$
只须有一组无界的 $L$。这里先固定 $L$ 取系数再送远，未取两重极限的对角列。

## 角点比例也足够

置 $C_X(f)=\lim_{s\to\infty} Q_X(sf)$，由 FKG 及[局部磁泛函上盖][charge]知存在且有限，且 $C_X(f)>0$。设
$$
                   \kappa_X(f)=\frac{\pi p_X(f)}{2 C_X(f)}.
$$
它在场单位和窗的正倍数下都不变。给 $f/f_X$ 和 $\tau_{R e_1}f/f_X$ 两枚窗取[角点稿](corner.md)中的 $E_*,\Omega$，$f_X=F_X(f)$。则
$$
             \boxed{\quad
      \lim_{R\to\infty}\frac{E_*}{2\Omega}
                =1-(1-\kappa_X(f))^2 .\quad}                       \tag{4}
$$
此处两个窗都保持固定大小。与[角点稿 (3)](corner.md) 的内外倍率情形相比，两个响应都换成 $Q_X(zf/f_X)$，小参数换成 $K_X(R)$。确实 [多盒公式 (2)](../../20261211-scale-rigidity/response/addition.md) 第一行对两枚未归一指数给
$$
       Z_R(z,w)=A(z)A(w)+K_X(R)(Aq)(z)(Aq)(w)
           +O(K_X(R)R^{-\eta} A(\Re z) A(\Re w)),
$$
$A(z)=E e^{zX(f/f_X)}$。实参数上的相对误差一致，因为按一次绝对矩付费。各自的饱和量就是同一固定切线上的 $C_X(f)$，不涉及不同切线的饱和连续性。由实四角得 $\Omega/K_X(R)\to4 C_X(f)^2$。其余根分裂和两次 Fatou 步骤与[角点稿 (5)–(7)](corner.md)相同。该稿的非原子部分非零论证也给 $0<\kappa_X(f)<1$。

若 $f_1,f_2$ 互相受对方的正常数倍上盖，由 $Q_X$ 对非负实场逐项非减，$C_X(f_1)=C_X(f_2)$。因此对任意固定的 $L$ 和所有 $t>0$，$C_X(f+t g_L)$ 是与 $t$ 无关的常数。即使它在 $t=0$ 不连续，仍有
$$
    \frac{p_X(f+t g_L)}{p_X(f)}
          =\frac{\kappa_X(f+t g_L)}
                 {\lim_{u\downarrow0}\kappa_X(f+u g_L)}
                               \qquad(t>0).                         \tag{5}
$$
从而只用角点比例 (4)，由一侧系数、(5)、(3) 即可恢复首根比。

## Comparator C

在所引前提下，下列条件等价。

* Comparator C。
* 对任一固定非负非零光滑紧支 $f$，$p_X(f)/p_X(f_0)$ 在全部同一探针归一的实际切线上相同。
* 对每枚这样的 $f$，(4) 的极限在这些切线上相同。

确实后两项各自由 (3) 或 (3)–(5) 得首根倒数的全部相对值。以非负紧支截断逼近[共同首根稿][first] 的高斯试验，由整函数收敛和实根性传递。由该稿的全律恢复及归一单位换算得到 C。反向由同律即得。后两项只须在一枚紧支可数稠密表及其与预设整数远移 $g_L$ 的正有理小扰动上检验，(5) 只用 $t>0$ 连续分支，(3) 后再作形状逼近。

第二项也可在原格上直接要求留数比收敛。取任意正实宽 $s$，用相应归一格窗和远端磁泛函读相同的归一留数，远端磁泛函的共用单位在比值中消失。沿给定切线列，首根邻域可选固定小圈，格配分与带远端磁读数在该圈一致收敛，由 [磁荷传递 (3)][charge] 和固定阶 Wick 控制。Rouché 及留数积分给比值收敛；任意格宽列有收敛子列，故与第二项等价。没有证明该原格收敛。第三项的角点极限是在先固定切线后计算，不在此交换硬钉、虚边和格极限。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[remote]: ../../20261211-scale-rigidity/zero/remote.md
[cubic]: ../../20261211-scale-rigidity/response/cubic.md
[first]: ../../20261211-tangent-uniqueness/field/first-zero.md
