# 稀疏集上弱平方可和的任意实场不会完全屏蔽

这里给[两种屏蔽类型](extremal/dichotomy.md)和[独立币](random.md)的另一侧结论。先在任意有限铁磁图证明一条零场四阶量控制**全部实场截断二点的对数损失**的不等式。再在三维最近邻临界自由格将它写为以两端为中心的非负级数。不使用 C、尺度律或幂振幅。

## 任意有限铁磁图

写 $G(x,y)=E_0\sigma_x\sigma_y$，$\Gamma_h(x,y)=\operatorname{Cov}_h(\sigma_x,\sigma_y)$。固定 $G(x,y)>0$，记 $\kappa_4$ 为零场四阶联合累积量，允许点重合。对每个实场 $h$，
$$
 \boxed{\qquad
  0\le -\log\frac{\Gamma_h(x,y)}{G(x,y)}
   \le \frac{1}{2G(x,y)}
               \sum_{i,j}[-\kappa_4(x,y,i,j)]\, |h_i h_j| .
 \qquad}                                                            \tag{1}
$$
证明用[同异号场比较][real]得 $\Gamma_h\ge\Gamma_{|h|}$，所以只需非负 $h$。t13t 的[根删除 (2) 和完全单调性][delete]给出
$$
        f(t)=\frac{\Gamma_{\sqrt t\,h}(x,y)}{G(x,y)}
          =E^{xy,\varnothing}_0\exp[-2A_K(\sqrt t\,h)] ,
             \qquad t\ge0 ,
$$
其中对每个给定的根分量 $K$，$A_K(\sqrt t\,h)$ 关于 $t$ 非负、递增且凹，零处为零。故 $f$ 非增且对数凸，后者可直接对凹性所得的几何平均上盖使用 Hölder。于是 $-\log f(1)\le-f'(0)$。在零处对外场展开两次得
$$
            f'(0)=\frac{1}{2G(x,y)}
                         \sum_{i,j} h_i h_j\kappa_4(x,y,i,j).
$$
这就给 (1)。也可由每个 $K$ 的切线及 Jensen 直接得到。第一项对一般实场是 [Ding–Song–Sun][odds]。非负方向上的常数 $1/2$ 已由弱场展开固定。有限个有号场加在无限格时，先在有限自由宿主用 (1)，再送容量趋无穷，右边只用有限个零场矩。

## 三维原格上的尺度级数

使用[索引](INDEX.md)中的全尺度比较。取最大范数距离，$q_r=G(0,\lfloor r\rfloor e_1)$ 于 $r\ge1$，置
$$
         V_h(x)=\sum_{n\ge0}q_{2^n}
                   \left(\sum_{i\in B_{2^n}(x)}|h_i|\right)^2 .
$$
则对任意实场
$$
          \boxed{\quad
             \Gamma_h(x,y)\ \ge\
           G(x,y)\exp[-C(V_h(x)+V_h(y))].
          \quad}                                                     \tag{2}
$$
无穷右侧费用只给平凡下盖。一般场用有限支撑逼近，给定有限站集时外部任意改场的影响由[共同实场赔率][odds]及正臂趋零控制。

核实 (2)。令 $d_i=1\vee\min(|i-x|_\infty,|i-y|_\infty)$，$d_j$ 类似，$r=\max(d_i,d_j)$，$D=1\vee|x-y|_\infty$。则
$$
              -\kappa_4(x,y,i,j)\le C G(x,y)q_r.                   \tag{3}
$$
四阶负号已知。由 GKS，$-\kappa_4$ 至多是三个 Wick 配对积中**任意两个**之和。取 $d_j=r$，交换 $x,y$ 使 $i$ 更靠近 $x$，故 $|y-i|_\infty\ge |x-y|_\infty/2$。配对 $G(x,j)G(y,i)$ 总是至多 $C q_r q_D$。若 $1\vee|i-j|_\infty\ge r/2$，另用 $G(x,y)G(i,j)$。否则 $d_i\ge r/2$，此时若 $r\ge D/4$，可用 $G(x,i)G(y,j)\le Cq_r^2\le C' q_r q_D$。若 $r<D/4$，则 $i$ 在 $x$ 的 $r$ 邻域且 $j$ 也距 $x$ 至多 $3r/2$，故仍有 $G(x,i)G(y,j)\le C q_r q_D$。有界距离用 $q_1>0$ 吸收。证毕。

把 (1) 的各对按 $r$ 所在二幂壳相加，$d_i,d_j\le2^n$ 即两站都在两个端球的并内。用两球总量之和的平方至多为各自平方和的两倍，即得 (2)。

## 弱平方可和

设支撑在 $A$，令
$$
   M=\|h\|_{\ell^{2,\infty}}
       =\sup_{\lambda>0}\lambda\sqrt{\#\{i:|h_i|>\lambda\}},
       \qquad B=\sup_{i\in A}\sum_{j\in A,\ j\ne i} G(i,j).
$$
若 $M,B$ 都有限，**不需小**，则在全部端点上一致有
$$
          \boxed{\quad
          \frac{\Gamma_h(x,y)}{G(x,y)}
                    \ge \exp[-C M^2(1+B)]>0.
          \quad}                                                     \tag{4}
$$
这是因为任意 $m$ 站场的绝对和至多 $2M\sqrt m$，所以
$$
         V_h(x)\le C M^2\sum_{n\ge0} q_{2^n}\#(A\cap B_{2^n}(x))
                   \le C' M^2\sum_{i\in A}G(x,i).
$$
第二步用滑动上幂对包含每站的全部较大球求和。取 $i_0\in A$ 离 $x$ 最近，则 $|i-i_0|\le2|i-x|$，故最后的和至多 $C(1+B)$。对固定倍率整数膨胀也成立。若 $\operatorname{dist}(x,A)$ 很大，可在最后一步将一换为 $C q_{\operatorname{dist}(x,A)}$。

因此既有小二点行和、又有任意一枚固定 $p>2$ 的小 $\ell^p$ 场强，仍不足以自动得到 (4)，见[固定稀疏屏蔽](extremal/screen.md)。这里的充分条件允许 $|h|$ 降序为 $O(j^{-1/2})$，可以不属于 $\ell^2$。

## 无需不同切线的界限例子

对任意 $\omega(x)\to\infty$、$\omega\ge1$ 和 $\epsilon>0$，有非负实场同时满足
$$
      B<\epsilon,\qquad
      \sum_i h_i^2/\omega(1/h_i)<\epsilon,\qquad
         \frac{\Gamma_h(0,z)}{G(0,z)}\longrightarrow0
                                          \quad(|z|\to\infty).      \tag{5}
$$
零项略去。取[独立币稿 (3)](random.md)的**位置和软场**，只用一个全正单位立方，所有 $h_i>0$。可在 (3) 的选择中直接对 $\omega(1/h_i)$ 作要求，因 $\operatorname{arctanh}m_i\le2m_i$，将 $\omega$ 先换成非减下包络。任选一枚已有的磁切线及其半径列。单立方的正硬钉磁荷严格为正，按该稿的有限剂量选择，单组软场磁荷除以 $u_{R_j}$ 有固定正下界。[屏蔽乘积 (4)–(6)](extremal/dichotomy.md)于是给出全方向趋零。所有选取都不要求 C 失败。可以再令 $\omega$ 换小到不超过 $\log(2+x)$，使场属于每个 $p>2$ 的 $\ell^p$。这个例子说明只要在偏置平方和分母上给任意慢发散的放宽，就已容许完全屏蔽。没有声称每个不属弱平方可和的实场都会屏蔽。

## 独立币硬钉的界限

再看[独立币稿](random.md)中组间极疏、各组半径 $O(R_j)$、距离 $d_j$，且 $\sum_j M_j q_{d_j}<\infty$ 的位置表。可改任意独立符号偏置 $m$，只要 $\|m\|_{\ell^{2,\infty}}<\infty$，负轴归一截断响应就几乎必然保持严格正的极限。这里不能把无穷强的每枚硬钉当成实场直接用 (4)。

事实上令 $Q_j(\eta)$ 为一组钉值的原格磁荷，尚未除以 $u_{R_j}$。由[有偏自旋表 (2)](coin.md)，方差至多 $M_j$。逐枚将公平币换成给定偏置，均值改变量至多 $\sum_{i\in A_j}|m_i|\le2\|m\|_{\ell^{2,\infty}}\sqrt{M_j}$，公平币时均值为零。故
$$
                 E\sum_j q_{d_j}|Q_j(\eta)|^2
                      \le C(1+\|m\|_{\ell^{2,\infty}}^2)
                                      \sum_j M_j q_{d_j}<\infty .
$$
调用[屏蔽乘积判定 (5)、(7)](extremal/dichotomy.md)即得结论。同样方法用于 (5) 的全正软场对应的独立币，则按[独立币稿 (4)](random.md)几乎必然屏蔽。若在 $R,kR$ 出现不同切线，该稿 (2) 的相反类型还可同时出现。因而把公平币扰动为弱平方可和偏置也无法构造这种反例。

[real]: ../20261211-tangent-uniqueness/core/surface.md
[odds]: ../20261211-tangent-uniqueness/box/posterior.md
[delete]: ../20261211-conformal-locality/choice/magnetic/delete.md
