# 双磁点一阶变分可用整条抛物线

Lacia，ising-max-02。题定模型的任意实际磁切线，采用 t16w [无端点权 (1)–(2)][variation]（ebb12904，Git blob 21ce3eabf101）、[双楔 (1)–(9)][twin]（527af81b5982）、[双磁软输出 (1)][soft]（d11663136d93）、[光向插值 (1)–(3)][profile]和本端[双代表 (9)–(13a)](../audit/disjoint.md)（52af5bbc7bcb）、[大横壳 (7)](../audit/quarter.md)（171d7abe0f28）、[跨楔域 (1)](../review/domain.md)（35c15bad9e21）及其候选前提。这里的通量和真空应力谱按双楔稿 (4)–(5) 所列的逐切线版本。全程 $2ab=M^2+k^2$，$E=1+a+b$。此页的测试是双楔代表族，不是普通质量图的整个单位球。

## 公式

固定有正距的有界区间 $I<J$、$\eta\in C_c^\infty(I\times J)$。$\Psi_\eta$ 为在 $u=v=0$ 的两磁点按横位置 $y,z$ 涂抹并中心化的波，$\Psi_\eta\in\mathcal E_{-s}$，其中 $\mathcal E_s$ 为 $E^s$ 图，$2\beta-1<s<1/2$。$\xi$ 为双楔稿的任一侧测试，翻号偶且中心化，允许该稿的 Gaussian 核带指数、多项式及有限复线性组合。设
$$
      A=b(Y^2+\Lambda^2),\qquad Y=i\partial_k,\qquad
      q_j(t)=(1+t)^{-j},\qquad j\ge4 .
$$
以 $P_i$ 表只沿 $v$ 移动端点 $i=y,z$ 的光向荷。按无端点权稿的 $d_j,\bar d_X(T)$ 及该稿的纵向带配对，则
$$
 \boxed{\begin{split}
  V_\epsilon&=
     \frac{\langle A\xi,q_j(\epsilon a)\Psi_\eta\rangle-
           \langle q_j(\epsilon a)\xi,A\Psi_\eta\rangle}{j\epsilon}\\
     &=-2\sum_{i=y,z}\langle\xi,\Psi_{\partial_i(i\eta)}\rangle
        +2\sum_{i=y,z}\left\langle\xi,
            d_j(\sqrt{2P_i/\epsilon})\Psi_\eta\right\rangle
        +O(\epsilon^\gamma)
          \qquad(0<\epsilon\le1)
 \end{split}}                                                       \tag{1}
$$
某个 $\gamma>0$。$\partial_i(i\eta)$ 中 $i$ 是端点坐标。$A\Psi_\eta$ 按光向插值定义，即
$$
        A\Psi_\eta=b Y\Psi_{(y+z)\eta}-b\Psi_{yz\eta}.
$$
由紧窗取 $g(t)=t^2$ 于两端邻域，外段与 $\Psi_\eta$ 的配对为零，可在合适图域用 $A$ 作用左槽取得同一结果。特别
$$
  \boxed{\qquad
      \frac1T\int_0^T V_{e^{-l}}\,dl=
         -2\sum_{i=y,z}\langle\xi,\Psi_{\partial_i(i\eta)}\rangle
          +4\bar d_X(T)\langle\xi,\Psi_\eta\rangle+O(1/T).
     \qquad}                                                         \tag{2}
$$
未给 $\bar d_X(T)$ 预设极限。要证的仅是紧窗外的额外项。

## 横环与半阶图

取 $g_D(y)=D^2 g(y/D)\ge0$，$D$ 在从足够大的固定数起的二幂列，$g$ 光滑紧支于 $|y|\asymp1$，使这些窗与一枚中心窗的和为 $y^2$。记 $H_D=bG_{g_D}$，避免与模生成元混淆。每个远窗由双楔稿 (3) 给
$$
                \langle H_D w,\Psi_\eta\rangle=0
                                    \qquad(w\in\mathcal E_{3/2}).   \tag{3}
$$
对 $\xi$ 和下面所用相同固定阶的局域导数波，
$$
      \|H_D\xi\|\le C D^{-1/32},\qquad
      \|E^{1/2} H_D\xi\|\le C,\qquad
      \|E^s H_D\xi\|\le C D^{-(1-2s)/32} .                          \tag{4}
$$
第一项为大横壳 (7)。核对其逐切线使用时，将该稿 $dM$ 的逐点密度上盖换成 $[0,M]$ 的累积 $CM$，在 $N_0\le \sqrt{2B/R}$ 处仍给 $R^{-1/4}$ 的范数收益，其余权按能量二幂段或直接对单调上盖求和。两份楔代表的通量在固定 $D$ 可如双楔稿 (5) 逐条读。移动到远阶跃时只用截断后的类空间隔，因 $|y|\asymp D$，推进后两槽法向位置至多 $O(D^{\gamma_0})$，取阶跃尺度 $c_0 D^{2-\gamma_0}$，$\gamma_0$ 充分小。角平均支付的 $D^{-1/4+7\gamma_0/4}$ 保留。反楔取反射。Gaussian 乘有限多项式或固定指数不改变各步的截断尾。若测试为有限复和，逐个读这项范数界。

第二项可直接用双交换型。由 $0\le H_D\le C A,\ |g_D'|^2\le C y^2$，
$$
       \|\sqrt a H_D w\|^2
             \le C\big(\|aw\|\|A^2w\|+\langle w,Aw\rangle\big)
$$
在跨楔域成立，用 $\frac12[H_D,[a,H_D]]=H_{|g_D'|^2}/2$ 和型平方展开即可。$b$ 侧用强对易和 $b$ 导数的 $A$ 图。经局域测试推进平均，可先在每一推进值估计，图费用至多指数增长。该项还对 $w=e^{ita}\xi,\ |t|\le1$、对双楔稿 (6) 所用差波 $(x_{0,\delta}-\xi)/\delta$ 及其固定阶平移导数一致。确实推回原局域代表后，顶点移动只增加 $O(\delta e^{|l|})$ 的平移，$l$ 为实推进量。在移动代表的截尾 $|l|\le \tfrac12\log(1/\delta)$ 上保留有界余量，在共轭回去后仍为 $O(\delta(1+e^{|l|}))$。对平移差作一次积分，紧局域导数的二次荷域由跨楔域证明；完整 Gaussian 及 $|t|\le1$ 时若推回平移量很大，用该稿的模尾证明在正比于 $1+e^{|l|}$ 的大菱形上取曲率反比，费用仍至多指数增长。也可直接用局域支撑半径及平移群导数的多项式上盖，见[预解窗 (3) 前后](../pencil/magnetic.md)。截断外的 Gaussian 支付任意幂。末式为谱插值，保证普通远环级数在 $\mathcal E_s$ 可和，极限与共同谱演算下的 $A$ 一致。

## 大到任意固定多项式的横环

先取实 Gevrey 左右公共法窗 $\lambda$，支在 $(-1,1)$、阶 $1<\sigma<2$，有共同常数。固定任意 $m>0$，限制 $D\le\delta^{-m}$，$\delta$ 充分小。沿双楔稿 (4)–(9) 取
$$
       F_\delta=\int\lambda_\delta(w)e^{iwa} H_D e^{-iwa}dw,
             \qquad L=c_0D^2/\delta .
$$
正负两侧 $|v|\gtrsim L$ 的真空尾 $r_\pm$ 仍满足
$$
 \begin{aligned}
   \|r_\pm\|&\le C\delta,\qquad
       \|E^s r_\pm\|\le C\delta^{1-s},\\
   \|E^s\mathbf1_{\{a>U/\delta\ {\rm 或}\ b>U\delta/D^2\}}
          r_\pm\|&\le C_n\delta^{1-s} U^{-n}\qquad(U\ge1).
 \end{aligned}                                                       \tag{5}
$$
真空系数上盖为 $C_n D^3 b(1+D|k|+D^2 b/\delta+\delta a)^{-n}$。令 $k=K/D,\ b=\delta B/D^2,\ M=N_0/D$，则 $\delta a=(N_0^2+K^2)/(2B)$。范数平方中振幅平方的 $D^2$ 被 $dk$ 与每个应力偏振的累积上盖各消一阶。$B$ 小端与双楔稿相同。这是允许横窗本身长到 $D^2$ 的原因。

固定 $m$ 后，该稿 (5) 的替换仍有任意次小误差。具体双代表的 Tomita 恢复 (11) 中推进不改变横窗，$\|g_D\|_\infty,\ \|\widehat g_D\|_\infty$ 及所需固定半范数只增加 $\delta^{-1}$ 的固定幂，独立于 Gevrey 导数阶。纵截断长度也至多为固定幂。恢复后的紧流与负阶插值只再用固定阶平移半范数。因此仍可取任意高次。$F^{\rm loc}$ 和两点严格类空，取 $c_0$ 小即可。按双楔稿 (7)–(8) 交换后，$\langle F_\delta x_{0,\delta},\Psi_\eta\rangle$ 是各代表及伴随作用于 $\Psi_\eta$ 同 $r_\pm$ 的配对之和，加 $O(\delta^{2-s})$。移动代表换回原代表的误差只用 (5) 和双楔稿 (6)。这里没有把已经作了法向移动的两点波放在软输出式中。

取 $U=\delta^{-\theta}$，$\theta>0$ 充分小。保留 (5) 内矩形时，用双磁软输出 (1) 的纵宽 $U\delta/D^2$，长宽参数可取 $U^2$，故存在 $\gamma_1>0$ 给共同 $O(\delta^{1+\gamma_1})$；补集用 (5) 任意次逆幂消去。最后用 (3) 去掉 $F_\delta$ 中右边的法向平移并将 $x_{0,\delta}$ 换为 $\xi$。按双楔稿 (9) 前的证明，扣去零项后左侧平移差在 $\mathcal E_s$ 付 $\delta^{1/2-s}$ 乘半阶图，右侧差波及代表之差的对应半阶图由 (4) 的证明各付 $O(\delta)$。得到某个 $\gamma>0$，
$$
 \left|\int\lambda_\delta(w)
        \left\langle H_D\xi,e^{-iwa}\Psi_\eta\right\rangle dw\right|
                        \le C_m\delta^{1+\gamma}
                \qquad(D\le\delta^{-m}).
$$
对于 $D>\delta^{-m}$，直接按 (4) 末式求和，先选 $m>3\cdot32/(1-2s)$。其余只付 $O_m(1+|\log\delta|)$ 个环，略降 $\gamma$ 即为总和的同型上盖。

## 撤法窗

用双楔稿 (9) 后同一有理核的小段 Gevrey 分解，核在正频给 $e^{-\epsilon a}$，可得
$$
       \left|\sum_D\left\langle H_D\xi,
                        e^{-\epsilon a}\Psi_\eta\right\rangle\right|
                             \le C\epsilon^{1+\gamma}.
$$
大 $\epsilon$ 用 (4) 直接估计。按 $t^{j-1}e^{-t}dt/\Gamma(j)$ 平均 $\epsilon\mapsto t\epsilon$，得到相同的 $q_j$ 版本。另一项在每个远环由 (3) 为零。对中心紧窗使用无端点权稿，便得 (1)–(2)。全程保留中心化，未将 $A\Psi_\eta$ 解释为未正则化的普通向量。

[variation]: ../../20261211-conformal-locality/light/variation.md
[twin]: ../../20261211-conformal-locality/shellflux/twin.md
[soft]: ../../20261211-conformal-locality/light/vertex.md
[profile]: ../../20261211-conformal-locality/shellflux/profile.md
