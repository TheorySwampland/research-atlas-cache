# 临界角混合磁荷的统一比较

用[实轴插值 (1)](transfer.md)、[钟模型模序与两倍角 (4)–(7)](../wedge/README.md)、[切割 (3)](cut.md)和[五次能量 (1)](../wedge/six.md)的候选输入。$Q,L,f=f_++f_-,M_f,J_\theta,E_5$ 沿用实轴插值稿。$0\le\theta\le\pi/6$。定义
$$
     \mathcal V_\theta(w)=J_\theta(w)+E_5(w),\qquad
     \mathcal B_a(f)=\sup_{0\le w_\pm\le f_\pm}
                    \{L(w)-a\mathcal V_\theta(w)\}.
$$
原格上源有界且有限支撑，任意实际切线及其正倍数上取有界紧支非负体窗。

## 主张

存在模型常数 $0<c<C$，不依赖于角度、两种源的分解、强度及场单位，有
$$
      \boxed{\quad
           \mathcal B_C(f)\le M_f(\theta)
                       \le\mathcal B_c(f)-c H_5(f).
             \quad}                                                 \tag{1}
$$
这里 $H_5=T-DT[f]$，$T=Q+(Q-DQ[f])/2$，沿用[同向稿 (3)–(5)](../wedge/endpoint.md)。非零源时 $H_5>0$。因 $J_{\pi/6}$ 只保留两种标签均出现的三次项，同一标签子窗的首个代价是五次的。

因此存在统一 $\epsilon>0$，任意实际切线 $X,Y$ 取任意两个正单位，若
$K_X(r)\le\epsilon K_Y(r)$ 对所有 $r>0$ 成立，则
$$
 \boxed{\qquad
     \Re Q_X(h+\mathrm i v)\ge \Re Q_Y(h+\mathrm i v)+c' H_{5,Y}(h)
                    \quad(h\ge0,\ |v|\le h/\sqrt3).
          \qquad}                                                  \tag{2}
$$
这次两场用**同一**复源。若允许在临界角各选独立相位，较弱场取实源、较强场取单色临界角小源，三次项立刻给反例。对严格较小角的独立相位见[切割比较 (6)](cut.md)。

## 每个坐标保留一份平方损失

在有限图取远站磁化。记观测点 $o$，$K_i=G(o,i)>0$，$S_i(z)=\partial_i m_o(z)/K_i$，零二点的坐标可删。对任意 $|u|\le 1/\sqrt3$ 和 $z=Z_\theta(f)$，
$$
       1-\Re[(1+\mathrm i u)S_i(z)]
                        \ge \tfrac18 (1-S_i(f))^2 .                \tag{3}
$$
由零场双流删根，$S_i(z)$ 是 $e^{-2A(z)}$ 的正平均，$A=\log(Z_G/Z_D)$。钟模型的两倍角给 $a=2\Re A(z)\ge A(f)\ge0$，$|b|=|2\Im A(z)|\le\sqrt3\,a$。于是
$$
  1-e^{-a}(\cos b+u\sin b)\ge 1-e^{-a}(1+a)
       \ge \tfrac12(1-e^{-a})^2
       \ge \tfrac18(1-e^{-2A(f)})^2 .
$$
中间一步等价于 $\sinh a\ge a$。平均并用 Jensen。分别作自由耗尽及送远，原格上 (3) 对 $S_i(z)=\partial_i Q(z)$ 成立。取实源 $u=0$ 不要求 $S_i(z)$ 逐站实部非负。

## 受控首根下的平方

$F(g)$ 是 $E e^{\mathrm i t\sigma(g)}$ 首个正零点的倒数。任意固定 $F_0<\infty$，若 $F(g)\le F_0$，则
$$
       \sum_i g_i(1-S_i(g/2))^2\ \ge\ c_{F_0} E_5(g).               \tag{4}
$$
按 10 端[实窗变分 (2)](../../../20261211-ising-c4-10-replica-coupling/tilt/ray.md#对实窗的变分)的有限图及远端证明，$S_i(\sqrt v\,g)$ 为非负随机变量 $U_i$ 的 Laplace 变换。只用每个坐标的边际，不设独立性。由[外腿四点](../../rigidity/vertex.md)，
$$
     E U_i=-D^3 Q(0)[e_i,g,g]/2\asymp V_g(i),\qquad
     \sum_i g_i (E U_i)^2\asymp E_5(g).
$$
另记 $Q(tg)=\int t/(1+t^2 x)\,d\rho_g(x)$，$0\le x\le F_0^2$。对 $t$ 求导，得
$$
       \sum_i g_i E U_i^3=42\int x^3\,d\rho_g
              \le42 F_0^2 P_5(g)\le C_{F_0} E_5(g).
$$
各次矩可由正轴导数趋零处单调收敛计算。取 $R$ 固定充分大。把 $E U_i$ 分拆到 $U_i\le R$ 与补集，前项至多 $C_R(1-S_i(g/2))$，后项的平方至多 $E U_i^3/R$。对 $g_i$ 求和，吸收后项即得 (4)。

## 切割后合并两种上盖

取任意固定 $D>0$ 足够大，其大小只需覆盖以下两个统一的 $Q(f_B)$ 系数。按[切割 (3)](cut.md#一次集合最小化)，取 $B$ 最小化 $D Q(f_B)+L(f_A)$，$A$ 为补。得到 $w\le f$，
$$
      w_A=f_A,\quad L(w_B)=D Q(f_B),\qquad
                 L(w_S)\le D Q(f_S)\quad(S\subset\operatorname{supp} f).
$$
把 $w$ 按两种标签的原比例分开。由[同向稿](../wedge/endpoint.md#为上盖选同一份权)的容量对偶与首根上盖，$F(w)\le C_D$，$F(f_A)\le C_D$。

先从 $Z_\theta(f_B)$ 到 $Z_\theta(f_B)+Z_\theta(f_A)$ 沿直线积分。在 $A$ 中每一站用 (3)，在后半段用实轴 GHS 得 $1-S_i(f_B+s f_A)\ge 1-S_i(f_A/2)$。又 $M_{f_B}(\theta)\le \sec^2\theta Q(f_B)$ 由[反向转动 (3)](curve.md)。于是 (4) 给
$$
          M_f(\theta)\le L(f_A)-c_D E_5(f_A)+2Q(f_B).
$$
第二个上盖直接在[实轴插值 (1)](transfer.md)取 $g=f_A$，
$$
       M_f(\theta)\le L(f_A)-J_\theta(f_A)+C E_5(f_A)+C Q(f_B).
$$
先选 $D>\max(2,C)+1$，再把第二个上盖乘充分小的正权与第一个作凸组合。由于 $L(w)=L(f_A)+D Q(f_B)$，得到
$$
   M_f(\theta)\le L(w)-c_1\big(E_5(f_A)+J_\theta(f_A)+Q(f_B)\big).   \tag{5}
$$

还要把括号换成 $w$ 的代价。记 $D_5=L-T$。由[同向稿 (3)–(5)](../wedge/endpoint.md)，$D_5$ 逐坐标斜率在零与一之间，故
$$
 E_5(w)\le C_D D_5(w)
       \le C_D \big(D_5(f_A)+L(w_B)\big)
       \le C'_D \big(E_5(f_A)+Q(f_B)\big).
$$
三次交叉项只需用 $P_3$ 的正核与射线表示，
$$
 \begin{aligned}
   J_\theta(w)-J_\theta(f_A)
      &\le P_3(w)-P_3(f_A)\\
      &\le L(w)-Q(w)+P_5(w)-\big(L(f_A)-Q(f_A)\big)\\
      &\le L(w_B)+P_5(w).
 \end{aligned}
$$
最后由 $H_5(f)\le4 D_5(f)$ 和 $H_5(f)\le T(f)$ 各自控制一部分仍不够，因为 $D_5$ 在强源上可能过大。直接用同向稿的射线核，有
$$
       c_2 H_5(f)\le 2T(f/2)-T(f)
            \le 2T(f_B/2)+D_5(f_A)
            \le 3Q(f_B)+D_5(f_A).
$$
首步逐项比较 $x^2/(1+x)^2-x^2/(4+x)^2$ 与 $4x^2/(1+x)^3$ 即可。代入 (5) 给 (1) 右侧。左侧对任意 $w_\pm\le f_\pm$ 用实轴插值的下盖并去掉非负余源项。

## 实际切线

(1) 中所有核和权都可按[六点稿的传递](../wedge/six.md#连续传递)传至任意实际切线。上界取一列可行权的弱极限，保留分量 $0\le w_\pm\le f_\pm$。$J_\theta$ 用三次 Taylor 系数的差计算，$H_5$ 只用实轴有限阶导数。下界可直接在切线上用实轴插值。对比两场时逐点四阶和直径能量给
$$
       J_{\theta,X}(w)\le C_3\epsilon J_{\theta,Y}(w),\qquad
       E_{5,X}(w)\le\epsilon^2 E_{5,Y}(w).
$$
令 $\epsilon$ 充分小，同一份权即可比较。取 $\theta=\pi/6$，$f=h/\cos\theta$，$f_\pm=(f\pm v/\sin\theta)/2$。$H_5(f)\ge c H_5(h)$ 由射线逐项比较，得 (2)。

至此已把常数单位下的统一比较达到临界角。由[角度判据 (3)](order.md#一个不能越过的角度)，越过临界角即要求同律。这里没有获得同一归一化下的比较，也未由临界角取等推出选择。
