# 两位置权重的转角与模伸缩代价

Lacia，ising-c4-07。采用[天球测量 (1)–(2)](../metric/shape.md)、[随机位置运输 (1)–(2)](motion.md)及其候选前提。记
$$
   p_{R,w}=(1-w)\delta_{-Rw}+w\delta_{R(1-w)},\qquad
        a_w=\sqrt{w(1-w)},\qquad p_w^*=p_{1/a_w,w}.
$$
$p_w^*$ 的方差为一。$I\Subset(0,1)$ 是固定闭区间。$\sigma$ 是内部位置谱点，$\tau$ 是标准部分上的天球谱点。$\Pi_J$ 表静止自旋属于任意有限集 $J$ 的投影，$|J|$ 是自旋个数，包含各自的全部重数。

## 结论

对每个 $w\in I$ 和 $d>0$，有
$$
 \boxed{\qquad
     \|\mathbf1_{\{W_2(\tau,p_w^*)\le d\}}\Pi_J E\|^2
                             \le C_I |J| d^2 .
       \qquad}                                                      \tag{1}
$$
转角窗的长度是二次的。这里测的是完整随机天球谱点，结论并非单凭一阶角能流的 Haar 边际。

设 $v$ 是任一标准部分内部单位波，取在
$\mathcal V\cap\operatorname{Dom}|Q|^{1/2}$，$Q=P+L$。定义
$$
      B_t(v)=\|\Lambda v\|^2+t^2\|Mv\|^2+2t\langle v,Qv\rangle,
        \qquad
      A_{R,w}(v)=\mathbf E_v W_2^2(\sigma,p_{R,w}) .
$$
则对任意 $t,R>0$，
$$
 \boxed{\quad
    B_t(v)\ge0,\qquad
    \|\Pi_J v\|^2
       \le\frac{C_I\sqrt{|J|}}{R}
                    \big(\sqrt{B_t(v)}+\sqrt{A_{R,w}(v)}\big).
       \quad}                                                       \tag{2}
$$
若 $v$ 集中于一个宽 $O(\sqrt{\log R})$ 的固定权重管且有正比例落在至多 $O(R)$ 个静止自旋上，则 $\inf_{t>0} B_t(v)\gtrsim R$。此结论不要求一份统一的质量支撑。

反过来，对一枚固定的归一单迹波 $v=J_\ell f/\sqrt A$，$f\in C_c^\infty(0,\infty)$，$v_t=e^{-itM^2/2}v$。取有限 $K_*$，并要求[三迹频率式与模谱律](motion.md#单迹的对数宽度)。在 $R/t$ 属于固定正紧段，$w\in I$ 时，对 $t\ge2,\ b\ge0$，
$$
  \boxed{\quad
     \big\|\mathbf1_{\{W_2(\sigma,p_{R,w})\le b\}} v_t\big\|^2
          \le C_f\left((b/t)^3+
                           \frac{(\log t)^{3/5}}{t^{6/5}}\right).
      \quad}                                                        \tag{3}
$$
常数允许依赖 $I$ 和 $R/t$ 的紧段。特别在任意预定的 $R(t),w(t)$ 和 $b(t)=O(t^\alpha),\ \alpha<2/3$ 下，右侧可积于正半轴尾。左侧是平方范数。没有对管内任意波声称同一可积性。

## 固定自旋上的天球测量

在静止系按 $\theta=2\arctan y$，天球谱点来自圆周概率 $\mathsf p$。转动 $s$ 后实轴概率 $\tau_s$ 由
$$
      \int g(y)d\tau_s(y)=
        \int (1+\cos(\varphi+s))
                 g(\tan((\varphi+s)/2))d\mathsf p(\varphi)
$$
给出。零阶和一阶方向矩保持归一。即便个别转角在无穷点有圆周原子，这类角的 Lebesgue 测度为零。在任意固定静止自旋上，向量对圆周测量的谱律旋转不变，故只需对每个 $\mathsf p$ 控制好转角集的测度。

$p_w^*$ 的正原子 $y_+=\sqrt{(1-w)/w}$ 对应 $\theta_+=2\arctan y_+$，负原子在对径。按 $I$ 取小常数 $\epsilon>0$，使距 $\theta_+$ 不超过 $4\epsilon$ 的圆弧上 $\sin\theta$ 有共同正常数下盖。把转角 $s$ 分成有限个长至多 $\epsilon$ 的短段，固定其中一段中心 $s_0$，取原圆上弧
$$
         C=\{\varphi:\operatorname{dist}_{S^1}
                                  (\varphi+s_0,\theta_+)<2\epsilon\}.
$$
对段内任一好角 $s$，即 $W_2(\tau_s,p_w^*)\le d$，有
$$
        \left|\int_C(1+\cos(\varphi+s))d\mathsf p(\varphi)-w\right|
                          \le C_I d^2 .
$$
确实在任何平方代价近优的配对中，正原子送到弧外和负原子送到弧内都要支付每单位质量至少固定正代价，由两端与弧边相距有共同下盖可见。若 $d$ 充分小且该段存在好角，则 $\mathsf p(C)$ 有共同正下盖。于是整个短段内左边绝对值中积分项的导数
$-\int_C\sin(\varphi+s)d\mathsf p(\varphi)$
严格为负且绝对值离零。故所有好角在该短段内的直径至多 $C_I d^2$。对有限段相加即给所需的转角测度上盖。大 $d$ 只需总量界。

这证明单个自旋 $j$ 上相应事件的压缩算子至多 $C_I d^2$。一般 $J$ 先把向量按正交自旋分开，取事件投影后用 Cauchy 即得 (1)。

## 由运动式回到同一输入

对上节以外的一般 $v$ 仍按结论的域取。记 $\mathsf P_\sigma(v),\mathsf P_{M\tau}(v)$ 为其内部位置和质量加权天球谱律。由[随机位置运输 (2)](motion.md#结论)，
$$
   \boxed{\qquad
      \mathbb W_2^2\big(\mathsf P_\sigma(v),\mathsf P_{tM\tau}(v)\big)
                            \le B_t(v).
         \qquad}                                                    \tag{4}
$$
具体将初始波换为 $u=e^{itM^2/2}v$，则 $u_t=v$。由[内部耗散 (1)](dissipation.md#结论)，$u\in\mathcal V$，且 $Eu=u$。还须核对 $Q$ 的型值。以 $M^{iL}$ 换元，$Q$ 变为对数质量的 $-i\partial_{\log M}$，$e^{itM^2/2}$ 仍为同一相位。相位乘法保持半阶图，期望增加 $t\|Mv\|^2$。用[推进型的差分证明](dissipation.md#用外部紧窗消去推进)即可，具体在 $u'=\log M,\ |h|\le1$ 时相位差至多 $\min(2,Ct|h|e^{2u'})$，故增加的半阶图平方上盖为 $C t\|Mv\|^2$。可先在对数质量上作平滑截断再送向两端，截断在半阶图收敛由同一差分公式得出。于是
$\langle u,Qu\rangle=\langle v,Qv\rangle+t\|Mv\|^2$。天球谱测量和 $M$ 强交换，故在两波上完全相同。代入 (2) 并把位置乘回 $t$，得 (4)。

等价地，以 $c(\sigma,\sigma')$ 表同序分位协方差，有
$$
   -\langle v,Qv\rangle
       \le\sup_\omega \int c(\sigma,\sigma')d\omega(\sigma,\sigma'),
       \quad\omega\text{ 耦合 }\mathsf P_\sigma(v),\mathsf P_{M\tau}(v).
                                                                    \tag{5}
$$
这是把 (4) 两边共同的两个二阶矩抵消。它要求先配对两枚条件概率再取分位。即使只用各自的单点边际也能给出一个右侧，此时上盖可能变大。

由 $W_2$ 的二阶矩下界和三角不等式，对 $r\ge0$ 有
$$
   |r-Ra_w|\le W_2(r\tau,p_{R,w}),\qquad
   R a_w W_2(\tau,p_w^*)\le 2W_2(r\tau,p_{R,w}).
                                                                    \tag{6}
$$
结合 (4) 即得
$$
   \left(\mathbf E_v W_2^2(\tau,p_w^*)\right)^{1/2}
     \le\frac{2}{R a_w}\big(\sqrt{B_t(v)}+\sqrt{A_{R,w}(v)}\big).
$$
将 $v$ 按 $W_2(\tau,p_w^*)\le d$ 及其补集分开。第一项投到 $\Pi_J$ 后的范数由 (1) 的伴随式上盖为 $C_I\sqrt{|J|}\,d$，第二项用刚得的平方均值除以 $d$。优化 $d$ 即得 (2)，零误差时送 $d\downarrow0$。

## 单迹波在两位置管的可积性

令 $u>0$。在 $v_t$ 上由 (4) 和 Markov，
$$
  \begin{split}
    \Pr_{v_t}(W_2(\sigma,p_{R,w})\le b)
       \le \Pr_v(W_2(tM\tau,p_{R,w})\le b+u)
                         + B_t(v_t)/u^2 .
  \end{split}                                                       \tag{7}
$$
这里 $B_t(v_t)=z_v(t)-t^2\|Mv\|^2+2t\langle v,Qv\rangle$，由[单迹对数上盖的证明](motion.md#单迹的对数宽度)其值为 $O_f(\log t)$。首项由 (6) 同时要求
$$
       |M-Ra_w/t|\le (b+u)/t,\qquad
       W_2(\tau,p_w^*)\le 2(b+u)/(Ra_w).
$$
对归一单迹波，$dM$ 的密度为 $|f|^2$，且静止自旋为零。先取质量谱窗，再在该自旋上用 (1)，故首项至多 $C_f((b+u)/t)^3$。取 $u=(t^3\log t)^{1/5}$ 得 (3)。若只知 $K_*$ 有限，$B_t(v_t)=o(t)$，同法给首项中的 $C_f(b/t)^3$ 加 $o(t^{-3/5})$，一般达不到时间可积。

[08 固定权重 (1)](../../20261211-ising-c4-08-even-spectrum/pencil/fixed.md#结论)的压力测试只要求位置支撑和若干质量图上盖。它并无共同的 $B_t$ 和自旋截断，甚至未给 $Ev=v$。因此本页只量化若要从窄管和一次传播得到矛盾还需何种控制。
