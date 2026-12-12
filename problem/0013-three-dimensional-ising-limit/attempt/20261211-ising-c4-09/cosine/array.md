# 单站钉正与同一实宽的正窗阵列

以 [t13s 有号图样 (1)][signed]、[滑动幂 (1)][power]、[单纯首根][simple]、[实际切线的紧性及首根恢复][first] 为前提。本稿给[两窗幂分离](split.md)之外的一个全实宽检验。这里没有内外两个极限，窗强度不用对每个格宽作寻根校准。

## 阵列

用 $\psi(x)=e^{-|x|^2}$ 定标，原格上写
$$
    A_s^2=E\left(\sum_{x\in\mathbb Z^3}\psi(x/s)\sigma_x\right)^2,
     \qquad Y_{s,z}(f)=A_s^{-1}\sum_x f((x-z)/s)\sigma_x .
$$
取非零非负光滑紧支 $f$，实格宽 $s\to\infty$。取整数 $n=\lfloor\sqrt s\rfloor$，$z_j=j\lfloor s^2\rfloor e_1$，$1\le j\le n$。令
$$
  V_s=\sum_{j=1}^n Y_{s,z_j}(f),\qquad
  D_s(t)=\left|E\left[e^{\mathrm i t V_s}\mid\sigma_0=+1\right]\right|^2,
  \qquad
  b_f(t)=\limsup_{s\to\infty}\frac{-\log D_s(t)}{n\log s}
                  \quad(t>0).                                      \tag{1}
$$
取 $-\log0=+\infty$。$D_s$ 也可写成无钉正的非负积分。令 $M=E e^{\mathrm i t V_s}$，则翻号对称性给
$$
       D_s=M^2+(E[\sigma_0\sin(tV_s)])^2 .
$$
在有限自由图上它由[删根恒等式 (6)][simple]取两端都在原点给出，即两份无源电流中删去原点完整分量 $K$ 后，余图特征函数的平方取平均。这里用 $\sigma_0^2=1$，余图保留原单位。先固定 $s$ 耗尽即可。

**二择一。** 以下 $\alpha>1/2$ 取自[滑动幂][power]。

* 若 C 成立，对每枚 $f$，除局部有限个振幅外，$b_f(t)=0$。这里局部有限指每个有界区间只有有限个例外。
* 若 C 失败，存在一枚 $f$ 和非空开区间 $I\subset(0,\infty)$，对每个 $t\in I$ 都有 $b_f(t)\ge 2\alpha>1$。

故 C 等价于对每枚 $f$，$\{t>0:b_f(t)\le1\}$ 稠密，甚至可以只要求该集合中的有理点稠密。$f$ 可限于一张预先选定的可数稠密表，例如[共同首根稿][first]的正有理高斯和乘以半径趋于无穷的光滑非负截断。没有证明此稠密条件。

## 条件化的乘积

记 $m_s(t)=E e^{\mathrm i tY_{s,0}(f)}$。在每个 $z_j$ 周围取最大范数半径 $\lfloor s^2/4\rfloor$ 的格盒，给定全部这些盒以外的记录 $\mathcal E$。原点属于该记录。各盒内部条件独立。由[有号图样比较 (1)][signed]，在支撑半径 $C_f s$ 和外半径 $\lfloor s^2/4\rfloor$ 之间，
$$
  E[e^{\mathrm i t Y_{s,z_j}(f)}\mid\mathcal E]
         =m_s(t)+\epsilon_j,\qquad
                   |\epsilon_j|\le C_f' s^{-\alpha} .             \tag{2}
$$
确实内端系数上盖为 $C/g_{C_f s}$，外端上盖为 $C g_{\lfloor s^2/4\rfloor}$，乘积及余项由[滑动幂][power]控制。只需给定本盒的外邻层，所有图样一致，故无需按阵列总长付费。整数中心确保每个无条件均值相同。

由此，若 $m_s(t)=0$，则
$$
                   D_s(t)\le (C_f' s^{-\alpha})^{2n}.             \tag{3}
$$
若 $|m_s(t)|\ge c>0$，则
$$
 \left|\frac{E[e^{\mathrm i tV_s}\mid\sigma_0=+1]}{m_s(t)^n}-1\right|
       \le (1+C_f' s^{-\alpha}/c)^n-1=o(1).                        \tag{4}
$$
两式都先在给定记录下逐盒相乘，再在钉正原点下平均。(4) 用 $n s^{-\alpha}\to0$。这里在共同一次幂估计内允许盒数增长，无需多盒高阶余量。因而 (1) 也可去掉原点钉正，或在 $\mathcal E$ 中选取任何正概率事件来条件化。

## 全实宽命中

若 C 成立，$m_s(t)$ 在每个固定 $t$ 趋于极限场单窗特征函数。它整且在零取一，故其零集局部有限。对其余 $t$ 用 (4) 得 $-\log D_s(t)=O_t(n)$，即第一项。

若 C 失败，有两条同一高斯探针方差一的不同切线。由[共同首根恢复][first]有一枚非负光滑紧支 $f$ 的单窗首根在这两条切线上不同。若先用高斯和，作截断时 Wick 上界及特征函数整收敛保持首根差。设两值为 $a<b$。

记 $y_s$ 为 $m_s$ 的第一枚正根。对全部充分大的实 $s$，它存在且单纯。否则取坏序列的切线子列，由复紧集收敛、[切线首根单纯][simple]及隔离小圆上的 Rouché 定理得到矛盾。函数 $s\mapsto y_s$ 在这条实半轴连续。确实紧支窗的格权在局部只涉有限站且连续，高斯归一 $A_s$ 由局部一致可和性连续，故 $m_s$ 随 $s$ 在复紧集上一致连续于每一点，隔离首根便给结论。

两条切线列分别使 $y_s\to a,b$。对每个 $a<t<b$，在任意足够远的尾段都能取到 $y_s<t$ 和 $y_s>t$ 的两个宽度。由介值定理，该尾段有宽度恰使 $m_s(t)=0$。沿这些宽度应用 (3)，得第二项。阵列中心和盒数的取整不影响单窗寻根的连续性。命中列可随 $t$ 改变。

## 一致范围

同一论证允许任意实函数 $L(s)\to\infty$，中心间距改为 $\lfloor s L(s)\rfloor$，$1\le n(s)=o(L(s)^\alpha)$，分母改为 $n(s)\log L(s)$。也可取任意相隔并距原点至少 $s L(s)$ 的整数中心。即使 $n=1$ 也有二择一。增长阵列给的是未经取根的 $D_s$ 本身具有 $n\log L$ 级的对数差距。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[power]: ../../20261211-tangent-uniqueness/transport/local.md
[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[first]: ../../20261211-tangent-uniqueness/field/first-zero.md
