# 伸缩真空项的一次位置矩和对数阈值

本页把 t13t [伸缩导数 (1)–(4)](../../../20261211-conformal-locality/choice/comparison/generator.md) 中的切向导数记为 $Z$，保留 $D$ 表真实法向梯度。采用该稿、[二次权 (3)](../../../20261211-conformal-locality/choice/comparison/quadratic.md)、c4-05 [单点二次权 (1)–(4)](../../../20261211-ising-c4-05/energy/potential.md)、[双点核 (3)](../../../20261211-ising-c4-05/energy/kernel.md)、本组[通量 (1)、(5)](flux.md)、[投影 (1)、(3)](projection.md)以及所列候选输入。固定一条实际磁切线。以下 $u$ 和 $Au$ 均可用正高度紧支有界读数预测实现。这一类含下文见证及沿正时间平移过、又在平移参数上光滑平均的有界局部预测。

## 结论

设 $r=|y|$，
$$
     W_\gamma(y)=(1+r)\log(2+r)^\gamma,
      \qquad
     N_\gamma(u)=\|W_\gamma D u\|_{L^2(\mu)}
                         +\|W_\gamma D A u\|_{L^2(\mu)} .
$$
若 $\gamma>1/2$，则不论有无尺度律，
$$
                   \boxed{\quad |E Z u|\le C_\gamma N_\gamma(u).\quad}          \tag{1}
$$
若 $\gamma\le1/2$，则 $E Z$ 关于 $N_\gamma$ 连续**等价于该切线有尺度律**。更强地，若无尺度律，可取同一列有界正高度紧支预测 $u_n$，满足
$$
 \boxed{\begin{aligned}
     &u_n\to0,\qquad Z u_n\to1\quad\text{于 }L^2(\pi),\\
     &\sup_{f\in\mathcal F}
         \sum_{j=0}^1\bigg[
           \| f D A^j u_n\|_{L^2(\mu)}
           +\|\sqrt K (f D A^j u_n)\|_{L^2(\mu)}
            \bigg]\longrightarrow0,
 \end{aligned}}                                                        \tag{2}
$$
其中 $K$ 是联合标记算子，$\mathcal F$ 为全部局部 Lipschitz 实权，满足
$$
             |f(y)|\le W_{1/2}(y),\qquad
             |\nabla f(y)|\le\sqrt{\log(2+r)}\quad\text{几乎处处}.
$$
故 $N_{1/2}(u_n)\to0$，只须在 $W_{1/2}$ 上乘固定小倍。由联合闭型及[角向算子 (6)](flux.md)，(2) 同时给所有固定转轴的角向算子像、刚体转动、带权法向通量 $L_f u_n$ 趋零，还给所有固定 $o,\tau$ 的[二次位置型](radial.md)能量趋零。对任意固定 $f\in\mathcal F$，$L_f u_n$ 按 $\delta(fD u_n)$ 解释，$\delta=D^*$。近无穷远的定义也由下面的标记型截尾及闭性保证。特别是**多条转轴的共同图估计本身尚不能排除该见证**。

## 单点向量给出上侧

记 $v_y(u)$ 为单点标架中的预测向量，$\int\|v_y(u)\|^2d^2y=\|D u\|^2$，确定位置权也相容。记 $Q_s(y)=v_y(T_{33}(g,s))$，$g(x)=|x|^2/2$，全平面解释见[单点二次权 (1)](../../../20261211-ising-c4-05/energy/potential.md)。有
$$
             \boxed{\begin{split}
          \tfrac12 E Z u
           &=\int\langle Q_1(y),v_y(u)\rangle d^2y\\
           &\quad+\int_0^1\int\langle Q_s(y),v_y(Au)\rangle d^2y\,ds.
             \end{split}}                                               \tag{3}
$$
确实先取 $g_R(x)=g(x)\chi(x/R)$，$\chi$ 光滑紧支、原点邻域为一。令 $U_R(s)=u_{T_{33}(g_R,s)}$，在固定 $s>0$ 采用正高度壳实现。由正时间传递，
$$
     -\partial_s\langle U_R(s),u\rangle
             =\int\langle v_y(U_R(s)),v_y(u)\rangle d^2y .
$$
右侧的负导数正是将 $u$ 换为 $A u$ 所得，因 $U_R(s)$ 随 $s$ 按物理半群演化。这里将 $A$ 移至另一端只在固定 $R$、正高度使用。

有对 $R,y$ 一致的
$$
                     \|v_y(U_R(s))\|\le C s^{-1/2}.
$$
由[单点二次权 (4)](../../../20261211-ising-c4-05/energy/potential.md)，可在 $y$ 减去 $g_R$ 的一次 Taylor 多项式。余项在以 $y$ 为心的半径 $l$ 环上的上确界加 $l$ 倍斜率至多 $C l^2$，因二阶导数一致有界。用该稿 (3) 分别对 $l\le s$ 和 $l>s$ 的二幂档求和即可。固定 $y,s$ 时极限为 $Q_s(y)$。而 $v_y(u),v_y(Au)$ 的范数在 $y$ 可积，由[通量 (5)](flux.md)和 Cauchy，取位置二次幂稍高的权即可。

对任意紧正高度段积分再送 $R\to\infty$。原内积由[二次权](../../../20261211-conformal-locality/choice/comparison/quadratic.md)的绝对尾趋于 $m_g(e^{-sA}u)$。第一负导数的极限记为 $B(s)$；第二次使用导数式和一致上盖，则 $B(s)$ 在 $s\downarrow0$ 有连续极限，等于 (3) 右侧。原函数在零右导数为 $-E Z u/2$，故 $B(0)=E Z u/2$。这证明 (3)。当 $\gamma>1/2$ 时 $W_\gamma^{-1}\in L^2(\mathbb R^2)$，直接 Cauchy 并用 $\int_0^1 s^{-1/2}ds<\infty$ 得 (1)。上侧并未对未经时间导数的 $m_g$ 断言整体二次连续性。

## 一枚正高度迹点的标记尾

若无尺度律，按 t13t [伸缩导数 (2)](../../../20261211-conformal-locality/choice/comparison/generator.md)，固定 $h>0$，$u$ 取 $\Theta(0,h)$ 的壳预测再除以其严格正的 $E Z$，则 $E u=0$、$E Z u=1$。所有固定阶 $A^j u$ 仍有正高度有界紧支壳实现，可用[点插入 (1)](../../../20261211-conformal-locality/local/point.md)在固定小壳上微分及分离反射配对。令 $V(x)$ 为移动读数的水平平移，
$$
           b_{j,x}=D V(x)A^j u,\qquad L(x)=\sqrt{\log(2+|x|)},
          \qquad R_{j,x}=\frac{f(y)-f(x)}{L(x)} b_{j,x}(y)
                         \quad (j=0,1).
$$
本节 $L(x)$ 只表确定的对数权。记 $\mathscr V=\operatorname{Dom}\sqrt K$，范数含二次部分。对全部 $f\in\mathcal F$，
$$
 \begin{split}
     &\|R_{j,x}\|_{\mathscr V}
         +\left\|\int |R_{j,x}(y)|^2 M_y\right\|_{L^2(\pi)}
                    \le C_h,\\
     &\|(1-\chi((\cdot-x)/S))R_{j,x}\|_{\mathscr V}
                      \le C_h S^{-\sigma}\qquad(S\ge1) .            \tag{4}
 \end{split}
$$
$\sigma>0$ 可取一固定小数。为证，按[标记平移](pencil.md)将 $x$ 搬至原点，正磁参考比随同变换。标记型等距可直接用[投影 (1)](projection.md)，散度部分按水平平移、反对称部分 $|c|^2 M_y M_z$ 按参考比平方抵消；先作有界位置截断。上式的随机质量同样在平移之后同律。

换元后乘在 $b_{j,0}$ 上的位置权 $q$ 满足
$$
            |q(y)|+(1+|y|)|\nabla q(y)|
                     \le C_\eta(1+|y|)^{1+\eta}
$$
对任意小 $\eta>0$ 成立。这由线段积分和 $\log(2+|x|+|y|)\le\log(2+|x|)+\log(2+|y|)$。乘远截断后上盖保持。取 $2+2\eta<1+2p$，用[通量高矩 (5)](flux.md)并稍增 $\eta$，得二次部分、随机质量及二次部分远尾。标记型的[展开 (3)](projection.md)中，首项用 $|b_{j,0} b_{j+1,0}|$ 的同一矩。跳项用[全平面尾 (1)](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)。在大半径 $r$ 同档且两端相距 $d<c r$ 时，差平方至多 $C r^{2\eta}d^2$，全环费用 $O(r^{-3+2\eta})$。若两端相距可比于较大半径 $r$，较小半径 $s\le C r$，两半径都加一计，则差平方至多 $C r^{2+2\eta}$，费用 $O(r^{-2+2\eta}s^{-1})$。因此有严格幂尾，可先在有界截断上使用公式再闭包，得 (4)。

## 两个中心

存在 $\sigma'>0$ 使
$$
             |\langle R_{j,x},R_{j,z}\rangle_{\mathscr V}|
                         \le C_h(1+|x-z|)^{-\sigma'} .                \tag{5}
$$
相距 $d=|x-z|\gg1$ 时，先用 (4) 截到各自半宽 $d/8$ 内，误差 $O(d^{-\sigma})$。剩余两份标记的支撑互隔，二次内积、记录导数内积、势项全为零。跳项只需估计两片之间的核。由[双点核 (3)](../../../20261211-ising-c4-05/energy/kernel.md)，两片上的 $E\iint k^2 M M$ 至多 $C d^4 d^{-6}=C d^{-2}$。按 Cauchy，余下因子为相应两份随机质量乘积期望的平方根，由 (4) 有界。故 (5) 成立，允许 $\sigma'=\min(1,\sigma)$。这是对同一面记录的完整联合型，未从面记录混合直接推测标记型的混合。

另有
$$
          |\langle b_{j,x},b_{j,z}\rangle_{\mathscr V}|
                              \le C_h (1+|x-z|)^{-6}.                \tag{6}
$$
由梯度交织，左边的两项分别是 $\langle V(x)A^j u,V(z)A^{j+1}u\rangle$ 与 $\langle V(x)A^{j+1}u,V(z)A^{j+1}u\rangle$。均按分离的迹二点函数在镜像高度 $2h$ 微分，由[分离核导数](../../../20261211-conformal-locality/stress/kernel.md)给上盖。对 $u$ 本身及其固定次水平导数的二次空间内积也有相同上盖。

## 临界对数平均

取非负光滑截断 $\chi$，令
$$
      \omega_S(x)=\frac{\chi(x/S)}
              {Z_S(1+|x|^2)\log(3+|x|^2)},\qquad
      \int\omega_S=1 .
$$
则 $Z_S\asymp\log\log S$，且
$$
       \|W_{1/2}\omega_S\|_2^2\lesssim Z_S^{-1},
               \qquad \|\operatorname{div}(x\omega_S)\|_1
                                      \lesssim Z_S^{-1}.             \tag{7}
$$
第二式对无截断分母求导时两份主项抵消，余项在无穷远由 $C r^{-2}\log(r)^{-2}$ 上盖，截断环另付有界费用。记 $u_S=\int\omega_S(x)V(x)u\,d^2x$。按 t13t [平移平均](../../../20261211-conformal-locality/choice/comparison/generator.md)的原式，$u_S\to0$，伸缩像的平均为
$$
             \int\omega_S(x)V(x)Zu\,d^2x
                  -\int\operatorname{div}(x\omega_S)V(x)u\,d^2x
                    \longrightarrow1 .
$$
第一项用水平混合和 $\|\omega_S\|_2\to0$，第二项由 (7)。

对 $f D A^j u_S$ 分别估计
$$
     \int \omega_S(x) f(x)b_{j,x}\,d^2x,
                   \qquad
     \int \omega_S(x)L(x)R_{j,x}\,d^2x .
$$
由 (6) 的可积核和 (7)，第一项的 $\mathscr V$ 范数平方至多 $C_h Z_S^{-1}$。由 (5)，第二项的平方至多
$$
   C_h Z_S^{-2}\iint \frac{(1+|x-z|)^{-\sigma'}}
                           {(1+|x|)^2(1+|z|)^2}\,d^2x\,d^2z
                      \le C_h' Z_S^{-2} .
$$
最后积分有限，因为两半径差大倍时按大半径得负幂，半径同阶 $r$ 时把相对位移积分至 $C r$ 只付 $O(r^{2-\sigma'})$。这些绝对上盖与 $f$ 无关。

严格说只需对每个 $S$ 取有限 Riemann 和。二次输入和伸缩像按平移连续性同时逼近，后者用 t13t 的仿射平移公式。两份标记估计直接在有限和上先取绝对值，以 (5)–(6) 的确定连续核和权作 Riemann 和上盖，误差对全部 $f$ 一致。取逐渐增大的 $S$ 和足够细的有限和即得 (2)，不依赖 $Z$ 的可闭性。若已有尺度律，$E Z=0$ 由同一上游判据，故阈值下侧的等价结论成立。
