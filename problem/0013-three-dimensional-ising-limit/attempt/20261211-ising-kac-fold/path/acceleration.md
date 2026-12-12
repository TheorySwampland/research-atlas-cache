# 伸缩导子与法向生成元的弱交换差

采用[二阶接触 (1)–(4)](contact.md)及其候选前提，另用 t16y [共同代数 (1)–(3)、(9)][common]、[二次权 (1)–(5)][bracket]，本端 [逐槽伸缩 (1)–(5)](../generator/velocity.md) 与 [正损失 (1)–(7)][loss]。这里用的是已经修正的反对称导子 $\mathsf D$。以下不要求未修正的切向通量可闭。

## 两个弱入口

设 $m_t(f)=P_t\xi(f)$，$m_t^x=u_{X(x,t)}$，$f$ 实光滑紧支。取
$$
 \begin{gathered}
     Q=L_{|y|^2/2},\quad Q_x=L_{|y-x|^2/2},\quad
     B_i=L_{y_i},\quad \mathscr L f=-\operatorname{div}(xf),\\
                U_t(f)=\int f(x)Q_xm_t^x\,d^2x ,
       \qquad W=2Q-\sum_i B_i A^{-1} B_i .
 \end{gathered}
$$
本页 $Q$ 表二次位置算子，不表一次标记。$\mathsf D$ 在有界正高度紧支预测上的弱作用为 $[A,Q]$，在原始磁腿上为 $\mathsf D\xi(f)=\xi(\mathscr L f)+V(f)$。$\gamma_X(t)$ 用[接触 (2)](contact.md)。对任一有界正高度紧支预测 $v=u_F$，
$$
 \boxed{\begin{aligned}
     \langle v,U_t''(f)\rangle
        &=\gamma_X(t)\langle Av,\xi(f)\rangle+O_{f,v}(t^\epsilon),\\
     \frac12\langle v,W A^2 m_t(f)\rangle
        &=(2+\gamma_X(t))\langle Av,\xi(f)\rangle+O_{f,v}(t^\epsilon) .
 \end{aligned}}                                                     \tag{1}
$$
有效范围包括 $v=m_s(g)$ 的各阶正时间导数，$s>0$ 固定。第二行的 $W A^2 m_t(f)$ 可按正时间的二次强微分 $\partial_t^2[W m_t(f)]$ 解读。无须对真面原始磁窗直接使用 $W$。另有
$$
 \boxed{\begin{aligned}
   \mathcal A_t(v,f)
       &:= \langle A v,\mathsf D m_t(f)\rangle
                          +\langle\mathsf D v,A m_t(f)\rangle\\
       &=2\langle A v,V(f)\rangle
                  +\gamma_X(t)\langle A v,\xi(f)\rangle+o_{f,v}(1).
 \end{aligned}}                                                     \tag{2}
$$
所以消去磁方向后，法向与伸缩的弱交换差有通常极限。这里的消去是令 $\langle A v,\xi(f)\rangle=0$，不需要同时消除高阶导数。

## 证明

由局部能量标定，
$$
        \langle v,U_t(f)\rangle
          = \int f(x)\frac{|y-x|^2}2 P_2(t;x,y)\,d^2x\,d^2y ,
$$
使用[接触稿](contact.md)的 $a=1$，$P_2$ 的另一端为 $F$。固定正高度时可先把 $x$ 端及各阶导数用同一有界壳代表，再按[二次权稿][bracket]的二次连续性传微分。由[接触 (1)、(4)](contact.md)得 (1) 第一行。特别地，二阶 Taylor 权在 $\Delta_y/2$ 下给一，不能再多除以二。

在[正损失 (7)][loss]的磁质量谱中，记 $\alpha=(|p|^2+m^2)^{1/2}$，$b=|p|^2/\alpha^2$。$2U_t(f)-W m_t(f)$ 对应
$$
                 t e^{-t\alpha}(2-b-t\alpha b)\widehat f(p).
$$
二阶时间导数在 $t=0$ 的值为 $-4\alpha\widehat f(p)$，$b$ 项完全消去。与 $v$ 的配对可在正时间留一段平移余量，$v=P_h v_*$，$h>0$，故此微分的余项在该配对中为 $O_{f,v}(t)$。由 (1) 第一行得第二行。

用 t16y [弱对易子 (5) 的证明][bracket]，固定任一测试 $w$ 为正高度预测，有
$$
      \langle w,\mathsf D m_t(f)\rangle
         =\langle A w,U_t(f)\rangle
             +\langle w,U_t'(f)+m_t(\mathscr L f)\rangle .
$$
左侧对 $t$ 的导数为 $\langle\mathsf D w,A m_t(f)\rangle$，用反对称性即可，无需先证强图微分。把 $w=v$ 的导数与 $w=A v$ 的式子相加，$\mathscr L f$ 项消去，得到
$$
        \mathcal A_t(v,f)=\langle A^2v,U_t(f)\rangle
                    +2\langle A v,U_t'(f)\rangle+\langle v,U_t''(f)\rangle .
$$
$A v$ 仍有正高度有界代表，可通过一段分离壳平移微分实现。按[二次权 (4)][bracket]，$U_t\to0,\ U_t'\to V(f)$ 强成立，结合 (1) 即得 (2)。

## 尺度律判据及标定

在以上前提下，一条实际切线有尺度律的充分必要条件为：存在一枚实光滑紧支 $f$，$\int f\ne0$，使对所有满足 $\langle Av,\xi(f)\rangle=0$ 的上述预测 $v$，
$$
                      \lim_{t\downarrow0}\mathcal A_t(v,f)=0 .       \tag{3}
$$
确实 $A$ 在预测算子核上的像稠密于去常数空间，且存在 $\langle Av,\xi(f)\rangle\ne0$ 的预测。零配对部分的像在该余维一子空间稠密，只要以一枚固定非零配对的 $v$ 消去逼近误差。由 (2)，(3) 迫使 $V(f)=\lambda\xi(f)$。对所有平移后的窗乘同一个 $\lambda$，故可用 Fourier 支撑在原点附近的一枚非零实 Schwartz 窗作同一替换。再用[单窗谱判据][spectrum]得尺度律。若不使用该谱判据，可把条件中存在一枚 $f$ 改为所有实光滑紧支 $f$，用线性和[逐槽等价](../generator/velocity.md)即可。反向由逐槽等价与 (2) 立即得到。

若该切线有维数 $\Delta$ 的尺度律，还有
$$
                          \gamma_X(t)\longrightarrow-1-2\Delta .  \tag{4}
$$
为核对符号，令 $T_r$ 是水平放大 $e^r$ 并补场倍数 $e^{r\Delta}$ 在 $L^2(\pi)$ 上给出的酉群。因整个三维场具有同一尺度律，真面上的条件预测协变，$T_r P_t=P_{e^r t} T_r$。其生成元在有界磁柱的光滑函数上与 $\mathsf D$ 相同，由 $V=\Delta\xi$。对 $m_t(f)$，$T_r$ 的强导数存在，等于
$$
             m_t(\mathscr L f)+\Delta m_t(f)-t A m_t(f).
$$
此式也给 $\mathsf D m_t(f)$，因为与稠密的有界光滑磁柱配对，可把两个反对称导子都移到该测试上。故对任意 $v$，由 $\partial_t m_t=-A m_t$ 和 (2) 左侧的弱导数解释，
$$
                           \mathcal A_t(v,f)=-\langle A v,m_t(f)\rangle .
$$
取一组非零磁配对，代入 (2) 给 (4)。

所以在有尺度律的切线上，(1) 第二行的系数趋于 $1-2\Delta$，严格负于零，因滑动幂的下端严格大于 $1/2$。这与 $W$ 的对角非负性相容，第二行比较的是两个不同高度的量。尚未从标记传递的正性获得 (3)。

[common]: ../../20261211-scale-rigidity/traceprobe/common.md
[bracket]: ../../20261211-scale-rigidity/traceprobe/bracket.md
[loss]: ../generator/loss.md
[spectrum]: ../generator/spectrum.md
