# 闭临界角内的统一形变速度

ising-c4-10 内部 tilt。采用[实源几何速度](speed.md)、[限制端点](marginal.md)、[三标投影](probe.md)、[三标权 (1)–(3)](triple.md)、[弱源分区 (1)–(2)](cutoff.md)、[第三标 (1)](interaction.md)和 t13s [调单位的速度 (1)](../../20261211-tangent-uniqueness/field/sector/speed.md)的候选输入。这里将[小角稿](wedge.md)的实部比较推到闭角 $|\arg z|\le\pi/6$。未独立重审上游。

## 比较

固定任意一枚实际切线和任意正单位。$z$ 是光滑紧支复面窗，满足
$$
                       |\Im z|\le\Re z/\sqrt3 .
$$
同一张面上的光滑流 $T_t$ 初时为恒等，初速度 $v$。两部分源依同一质量推前。写 $q$ 为远端磁荷，$H(z)=q(z)-Dq(z)[z]$。则存在与源、强度、支撑和切线无关的模型常数 $C$，使
$$
       \boxed{\quad
       \big|\partial_t|_0\,\Re q((T_t)_\# z)\big|
                      \le C\operatorname{Lip}(v)\,\Re H(z).
              \quad}                                                \tag{1}
$$
事实上如下式 (4)，在逐边公式的每对端点上先对实部取绝对值再积分，同一上盖仍然成立。

若沿流速度的 Lipschitz 常数积分为 $l$，末态为 $\widetilde z$，则
$$
       \boxed{\quad
           e^{-C l}\Re q(e^{C l}z)
                    \le\Re q(\widetilde z)
                    \le e^{C l}\Re q(e^{-C l}z).
              \quad}                                                \tag{2}
$$
这从沿程对场单位同时调整、用 $\partial_\tau[e^{-\tau}q(e^\tau z)]=-e^{-\tau}H(e^\tau z)$ 得到。对有界紧支源，也可用保持扇形的光滑逼近取得 (2)。

## 两份实代价

将
$$
        z=\sqrt2\,(e^{\mathrm i\pi/6}f_+
                      +e^{-\mathrm i\pi/6}f_-),\qquad
            f=f_++f_-,\qquad f_\pm\ge0 .
$$
于是 $|z|\le\sqrt2 f$，$(\Re z)^2-(\Im z)^2\ge f^2$。按 t13s [调单位速度](../../20261211-tangent-uniqueness/field/sector/speed.md)有
$$
                   \Re H(z)\asymp H_5(f)-D^2 q(f)[f_+,f_-] .        \tag{3}
$$
这里 $H_5$ 按[分区稿](cutoff.md)定义，$-D^2 q(f)$ 逐槽非负。所引稿在有限图上适用于任何非负探针平均，故可用同一磁远窗除二点传到本题的面源。实端使用固定有限阶源微分，复端的分母由[钟模型 (4)](../../20261211-tangent-uniqueness/field/wedge/README.md#两份自旋给出一个钟模型)有共同模下盖。其余传递同[小角稿](wedge.md#复删除与形变)。同色时 (3) 只剩五次项，不能把实轴的 $H$ 上盖直接用于此处。

## 几何实部

沿用[三标权](triple.md)的记号。由[逐边公式](speed.md#两点正测度和填回其它内场)和复删图恒等式，(1) 只须证明
$$
  \iiint
       \left|\Re\big[z(x) z(y) z(u) P_{xyu}(z)\big]\right|
                                  \,dx\,dy\,du
        \le C\big[H_5(f)-D^2 q(f)[f_+,f_-]\big].
                                                                    \tag{4}
$$
确实 $P$ 中已含 $|x-y|^2$，其余空间权为 $[v(x)-v(y)]\cdot(x-y)/|x-y|^2$ 的一半。

按[弱源分区](cutoff.md)写 $f=a+b$，$a$ 在 $s_f\ge1/2$ 上。若三标至少一枚在 $b$ 上，用 $|P(z)|\le P(f)$。在 $x$ 或 $y$ 上用 $b$ 时，先积普通第三标 $u$ 得 $|x-y|^2 J_f(x,y)$，按[端点上盖 (1)](marginal.md)，贡献至多 $C q(b)$。若只有 $u$ 在 $b$ 上，则[第三标上盖 (1)](interaction.md)给同样费用。合计至多 $C H_5(f)$，由分区稿 (1)。

只剩三枚弱标。先将 $P(z)$ 换成 $P(0)$。由三标稿 (2)–(3)，实部之前的这一绝对误差至多
$$
 \begin{aligned}
    &C\iiint a(x)a(y)a(u)\,K(\operatorname{diam}(x,y,u))
                        [S_f(x)+S_f(y)+S_f(u)]\,dx\,dy\,du\\
    &\qquad\le C'\int a\,V_a(1-s_f)
          \le C'\left(E_5(a)\int a(1-s_f)^2\right)^{1/2}
          \le C'' H_5(f).
 \end{aligned}
$$
这里 $S_f$ 为累积盘磁荷平方和，$V_a$ 为三点直径势，均按分区稿 (1) 使用。在剩下的 $P(0)$ 项，三份同色的相位为 $\pm\pi/2$，对实部贡献恰为零。异色项的绝对值由
$$
           C\iiint a_+(x)a_-(y)a(u)
                        K(\operatorname{diam}(x,y,u))\,dx\,dy\,du
$$
上盖，用三标稿 (1) 最后一项和变量重排。由分区稿 (2) 即得 (4)，完成证明。

## 直接实射线推论

按[射线稿 (1)–(5)](ray.md)，$Q_f(v)=q(\sqrt v f)/\sqrt v$，$f_s$ 为面内对数伸缩。若仍记 $T=q+H/2$，则
$$
 \partial_s|_0 T(f_s)
       =-\left.\partial_v\right|_{v=1}
                      \left[\frac{\partial_s|_0 Q_{f_s}(v)}v\right]
       =\int_0^\infty u e^{-u} b_f(u)\,du\ge0 .
$$
此项也有与 (1) 同量级的实上盖
$$
                  0\le \partial_s|_0 T(f_s)\le C H_5(f).           \tag{5}
$$
事实上在三标权的每个实因子积上，这次只须取
$-\partial_v|_{v=1}\Phi(\sqrt v f)$。它非负，至多 $1-\Phi(f)$，且至多 $C\Phi(f/\sqrt2)$，后者由完全单调性或实指数混合逐项得到。对三枚弱标使用前一上盖，正好是 (4) 的误差项；含强标时使用后一上盖。更明确地，此时从头按 $f/\sqrt2$ 作弱强分区，三次源权只多固定因子。对弱项也可用 $1-\Phi(f)\le2[1-\Phi(f/\sqrt2)]$，由完全单调性。$H_5(f/\sqrt2)\le H_5(f)$。在极限中实导数可先用紧正强度上的差商，完全单调的二阶导数在该段由零场总权上盖，故差商一致。由此 (5) 成立。

已有 (2) 仍未给出无损的共同场单位。特别在两条切线之间、或同一条切线在不同倍率之间，最优对数单位差还可能同时有两个方向的正宽度。越过 $\pi/6$ 的统一比较已知会直接要求同律，见[角度限制 (3)](../../20261211-tangent-uniqueness/field/sector/order.md#一个不能越过的角度)。
