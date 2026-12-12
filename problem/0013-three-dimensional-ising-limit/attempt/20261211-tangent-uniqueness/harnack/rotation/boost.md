# 有号转动与角向算子的共同图估计

采用[交线跳项 (1)](strip.md)、[椭圆速度的共同域](rate.md)、[交线图域 (1)–(2)](axis.md)、[角向梯度 (1)](lift.md)、[刚体通量 (8)](../../../20261211-conformal-locality/choice/comparison/flux.md)、[闭型分解 (1)–(2)](../../../20261211-ising-c4-07-radial-comparison/shell/form.md)及各自候选输入。$w(y)=|y_1|$，$L=L_\ell$，$E_\ell^* E_\ell=L$。本页 $D$ 单指真面法向梯度。所有标记双积分采用同一记录。

## 结论

令 $m$ 是交线补集上的实位置函数，$|m|\le1$，满足
$$
    |m(y)-m(z)|^2
            \le C_m\min(1,|y-z|^2/|y_1 z_1|).
$$
则 $E_\ell^* m E_\ell$ 的算子域包含 $\operatorname{Dom} L$，且对任意 $\epsilon>0$，
$$
   \boxed{\quad
          \|E_\ell^*m E_\ell u\|_2
              \le (1+\epsilon)\|L u\|_2
                        +C_{m,\epsilon}\|\sqrt L u\|_2 ,
                         \qquad u\in\operatorname{Dom} L .
           \quad}                                                    \tag{1}
$$
常数只看 $C_m,\epsilon$ 和模型。允许 $m=\operatorname{sgn}(y_1)$，在正高度预测上左侧算子恰为刚体转动 $L_{y_1}$。对任意满足同一振荡上盖且 $0<c\le m\le C$ 的速度比，由 $\langle E_\ell u,m E_\ell u\rangle$ 定义的算子与 $L$ 算子域相同。这包括两半面取不同正常数速度。

对于 $u\in\operatorname{Dom} A\cap\operatorname{Dom} L$，另有
$$
  \boxed{\quad
     E\iint \min(|y_1 z_1|,|y-z|^2)|c_u(y,z)|^2 M_y M_z
                    \le C\big(\|Lu\|_2^2+\|\sqrt L u\|_2^2\big).
          \quad}                                                       \tag{2}
$$
$c_u$ 采用[仿射分部 (2) 后](affine.md)在 $\operatorname{Dom} A$ 上的延拓。此处未预设有号算子在 $\operatorname{Dom} L$ 自伴。

## 一份有号的局部型恒等式

取 $I$ 为任一标准正磁窗，暂用它作参考，写 $M'=M^I$、$D'=D/(D u_I)$、$k'=k/[(D u_I)(y)(D u_I)(z)]$。在这组记号中 $D'u_I=1$。三点核 $c'_u=c_u/[(D u_I)(y)(D u_I)(z)]$，均按原始条件协方差比值直接换算。$\delta'=(D')^*$，$d'$ 为相应的反对称微分。取 $g$ 为仿射实函数，可变号。令 $v$ 是有界、位置紧支的联合型域元素。则
$$
 \begin{split}
  &\|\delta'(g v)\|_2^2
          +\tfrac12 E\iint g_y g_z |d'v|^2 M'_y M'_z\\
   &\quad = E\iint g_y g_z
               \big[|D'_z v_y|^2+k'|v_y-v_z|^2\big] M'_y M'_z
           + E\int g_y V_g(y)|v_y|^2 M'_y,\\
  &\hspace{35mm} V_g=D' L_g u_I .                                    \tag{3}
 \end{split}
$$
只需对下文 $v=(h/g)D'u$ 使用，$h$ 紧支在 $g>0$，$u$ 为有界正高度紧支预测。此时 $D'_z v_y=(h_y/g_y)(c'_u(y,z)-D'_y u\, c'_I(y,z))$。对于一般 $v$，若未另知无穷远一次加权的记录导数可积，(3) 只在两边以同一截断合并后取极限；下文均采用这个具体的 $v$。

为核对 (3)，可先取实向量，复向量分两部。标记型 $\mathfrak h'$ 的分解给
$$
   \mathfrak h'(g,g v^2)= E\int V_g g v^2 M'
                 +\tfrac12 E\iint d'g\,d'(g v^2) M'_y M'_z .
$$
确实 $g\in\operatorname{Dom}\sqrt {K'}$ 和 $\delta' g=L_g u_I$ 由[投影 (1)](projection.md)，$L_g u_I$ 是刚体转动及平移的光滑磁窗导数预测，属于 $\operatorname{Dom}\sqrt A$。$g v^2$ 是合法测试，按有界截断和紧片乘法即可。记 $G_{yz}=D'_z v_y+c'_I(y,z)v_y$，则
$$
     d'(g v)_{yz}=g_y G_{yz}-g_z G_{zy},\qquad
     d'g=(g_y-g_z)c'_I.
$$
把 $\|\delta'(gv)\|^2$ 用 $\mathfrak h'(gv)-\|d'(gv)\|^2/2$ 展开，代入上式消去 $\mathfrak h'(g,g v^2)$。跳项部分使用
$$
     (g_y v_y-g_z v_z)^2-(g_y-g_z)(g_y v_y^2-g_z v_z^2)
                     =g_y g_z(v_y-v_z)^2 .
$$
反对称部分中 $G_{yz}G_{zy}$ 抵消，其余的 $2c'_I v_y D'_zv_y+(c'_I)^2v_y^2$ 由 $d'g\,d'(g v^2)$ 抵消，正好留下 (3)。可以先把此代数在有界离对角处合并，再积分穷尽；只在合并前后各项本身可积的两端使用等式。对所用 $v$，无穷远一次权由[全平面尾 (1)](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)保证，紧部由联合入域保证。

## 可随交线变宽的位置分割

先取 $0<\tau\le R<\infty$，采用[交线跳项稿](strip.md)的 $a=a_y=\tau\vee |y_1|$、$e=a_z$、$f_y=\tau+\min(R,|y_1|)$ 及 $B,J,C_*,N_*,\Psi$。令 $u=u_F$ 如上。取该稿的方片 $Q$，中心 $x_Q$，尺度 $r_Q\asymp a$ 于 $Q$。可取实光滑平方分割 $\chi_j$，每片对应固定有限个 $j$，满足
$$
   \sum_j \chi_j^2=1,\quad
   \sum_j |\chi_j(y)-\chi_j(z)|^2\asymp\Psi(y,z),\quad
   \sum_{j\sim Q}\chi_j(y)^2\gtrsim1\quad (y\in Q).
$$
每片的函数支撑在扩大 $r_Q/32$ 的片中，重叠有界，斜率不超过 $C/r_Q$。具体将各片取光滑上盖并按平方和归一，再在每片上乘以向量
$$
       3^{-1/2}\big(1,\cos(\gamma y_1/r_Q),\sin(\gamma y_1/r_Q),
                        \cos(\gamma y_2/r_Q),\sin(\gamma y_2/r_Q)\big),
$$
$\gamma>0$ 足够小。若 $z$ 不在 $y$ 所在片的扩大支撑中，由该片在 $y$ 的正下盖即可。若两处都在，由相位差和原上盖两值的差给下盖。上盖直接来自有界重叠和斜率。

写 $h_j=f\chi_j$，$S=\sum_j\|L_{h_j}u\|_2^2$。由[投影 (1)、(3)](projection.md)用 $h_j$ 的和减去 $f$ 那一式，
$$
             S+c_0 C_*\le \|L_f u\|_2^2+C_0 J.                       \tag{4}
$$
关键恒等式为 $\sum_j|h_j(y)-h_j(z)|^2-|f_y-f_z|^2=f_y f_z\sum_j |\chi_j(y)-\chi_j(z)|^2$。换和与积分合法，$f$ 有界，首个内积项用 $|b b_{AF}|$，其余由[全平面尾 (1)](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)和 $f_y f_z\Psi\lesssim d^2$。

下面证明
$$
             N_*\le C(S+C_*+T+B),                                    \tag{5}
$$
其中 $T$ 为[交线跳项稿](strip.md)中用细尺度正窗的辅助量，已证 $T\le\epsilon(C_*+N_*)+C_\epsilon B$。若对 $h_j D u$ 直接用无权闭型，则在 $a\gg e$ 处会多付 $f_y^2$ 乘 $|c|^2$，不能由 $C_*$ 支付。(3) 中可让 $g_z$ 随 $z$ 靠近交线而变小。

## 局部参考与远处抵消

固定 $Q,j\sim Q$，在 (3) 取 $I=I_Q$，$h=h_j$，
$$
          g(z)=f_{x_Q}\frac{\tau^2+(x_Q)_1 z_1}{\tau^2+(x_Q)_1^2},
                        \qquad v_y=(h_y/g_y)D'_y u .
$$
支撑外令 $h/g=0$。$y$ 在支撑中时，$g_y\asymp f_y>0$，$|g_z|\le C f_y e/a$，$\|V_g\|_\infty\le C f_{x_Q}/r_Q$。末式由刚体作用在磁窗上求导，导数窗系数多付 $C f_{x_Q}/r_Q$，再以清洁 Harnack 与原正窗比较，方法同[正磁窗 (4)](rate.md)。$g$ 在片及固定小倍扩大的邻域内为正。特别在 $y$ 位于原片且 $d<a/16$ 时 $g_z\asymp f_y$。中央带方片的中心取在轴上，$g$ 为正常数。

$\delta'(g v)=L_h u$，$d'v=((h/g)_y-(h/g)_z)c'_u$。故 (3) 左侧除算子平方外的一项为
$$
         \tfrac12 E\iint g_y g_z |(h/g)_y-(h/g)_z|^2 |c|^2 M_y M_z .
$$
两端都在支撑中或一端在支撑且 $d<a/16$ 时，此项逐点绝对系数至多 $C f_y f_z\Psi$。这是 $h/g$ 有 $C/r_Q$ 斜率、两点都在该片固定倍内且各自离轴尺度可比的直接结果。右端的跳项非负，可略；记录项保留第一端在原片且 $d<a/16$ 的部分。对各 $j\sim Q$ 求和，这部分下盖 $N_*$ 在该片的贡献乘固定正数。势项绝对值求和至多 $C B$。

余下只有一端在支撑，记为 $y$，另一端为 $z$，且 $d\ge a/16$。将这部分的记录项和左侧三点平方先相减，换回原参考后，所余按绝对值至多
$$
 C |g_z/g_y| h_y^2
      \left[|c|\,|b_y|\frac{|c_I|}{A_Q(y)}
                   +|b_y|^2\frac{|c_I|^2}{A_Q(y)^2}\right].         \tag{6}
$$
这里把两种方向均计入，$1/2$ 正好消失。跳项可能为负，按绝对值上盖为
$$
              C |g_z/g_y| h_y^2 |b_y|^2
                              k(y,z)\, A_Q(z)/A_Q(y) .
$$
取 $t\le d<2t$，$q=\min(1,e/t)$，$A_t$ 同交线跳项稿。在此区域
$$
      \frac{|c_I(y,z)|}{A_Q(y)}\lesssim (a/t)^p q^p A_t(z),
       \qquad
      k(y,z)\frac{A_Q(z)}{A_Q(y)}
                         \lesssim (a/t)^{2p} q^{2p} A_t(z)^2 .       \tag{7}
$$
若 $t\asymp a$，在两枚低根附近取半宽 $c t$ 的分离半盒，$I$ 在盒外，直接用[双点核 (4)](../../../20261211-ising-c4-05/energy/kernel.md)的分子上盖和清洁 Harnack。$z$ 端由尺度 $qt$ 升到 $t$ 再付 $q^p$。若 $t\gg a$，先在 $y$ 端小盒将低根改为侧顶预测，其振幅与低根至 $I$ 的协方差可比。把它与 $I$ 各中心化后相乘，支在 $O(a)$ 的半盒内，再向 $c t$ 侧顶预测付 $(a/t)^p$，$z$ 端同前。即得首式，亦见[全平面尾大分离两端分解](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)。后式中 $k$ 的 $y$ 端与 $A_Q(y)$ 相除后付 $(a/t)^p$，$A_Q(z)$ 中的 $I$ 端另付同一幂，$z$ 端共出现两次。均在原格先比较再传极限。

由 $e\le a+2t$，$|g_z/g_y|\lesssim e/a$，$f_y/f_z\lesssim\max(1,a/e)$，有
$$
             |g_z/g_y|^2 (f_y/f_z)(a/t)^{2p}\le C .
$$
因此 (6) 首项由 $C f_y f_z |c|^2+C f_y^2 |b_y|^2 q^{2p} A_t(z)^2$ 上盖，其余平方和跳项只需后项。在 $t\gtrsim a$ 处两项恰由 $C_*$ 和 $T$ 支付到固定倍。按第一端的支撑有界重叠求和，得 (5)。

结合 (4)、(5) 与交线跳项稿末式中的任意小系数，可得
$$
 \begin{split}
      S+C_*+N_* &\le C(\|L_f u\|_2^2+B),\\
      J &\le \epsilon\|L_f u\|_2^2+C_\epsilon B .
 \end{split}                                                        \tag{8}
$$
若需先验排除 $N_*=\infty$，(5) 是对单片的估计再逐片加和，右侧 $T$ 的先验可和性已在该稿证明，$S,C_*$ 的有限性由 (4) 及 $J\lesssim T$ 得出，不用 (1) 吸收。由[仿射分部 (2) 的闭包](affine.md)和[椭圆共同域](rate.md)，按预测算子核逼近并用 Fatou，(8) 中的 $C_*$ 和 $J$ 上盖对全部 $u\in\operatorname{Dom} A$ 成立。$B\le2\langle u,L_f u\rangle$。

## 有界速度比的尖锐主项

若实 $m$ 满足 $|m|\le1$，$|m(y)-m(z)|^2\le C_m\Psi(y,z)$，对各 $n\ge0$ 取 $m_n=m^{2^n}$。$\tau>0$ 时这些是有界 Lipschitz 权。由[投影 (1)、(3)](projection.md)的双线性展开，
$$
      \|L_{f m_n}u\|_2^2
         \le \Re\langle L_{f m_{n+1}}u,L_f u\rangle
                                 + C_m 4^n J .                      \tag{9}
$$
确实二阶三点项的差为负的 $f_y f_z|m_n(y)-m_n(z)|^2 |c|^2/2$。对预测先算，再按 (8) 和相对算子界传递。对任意 $n$ 先有粗上盖
$$
           \|L_{f m_n}u\|_2\le C(\|L_f u\|_2+2^n\sqrt{C_m J}) .
$$
记 $Y_n$ 为左侧除以右侧括号中的量。由 (9) 有 $Y_n^2\le2Y_{n+1}+1$。若某级足够大，后续下盖按平方增长，与[单尺度稿 (3)](rate.md)对固定 $f,m,u$ 的指数上盖矛盾。再对 (9) 取平方根，得
$$
  \|L_{fm}u\|_2\le(1+C 2^{-N})\|L_f u\|_2+C_{m,N}\sqrt J .
$$
这里可直接用 $\sqrt{XY}\le(X+Y)/2$ 和 $\sqrt{X+Y}\le\sqrt X+\sqrt Y$，展开到第 $N$ 级。先取 $N$ 充分大，再在 (8) 取小系数，得到
$$
       \|L_{fm}u\|_2\le (1+\epsilon)\|L_f u\|_2
                                    +C_{m,\epsilon}\sqrt B .         \tag{10}
$$
常数独立于 $\tau,R$。若 $L_f u=0$，则 $D u=0$，所有结论直接成立。

## 撤去上下截断

固定 $\tau>0$，记 $A_\tau=L+\tau A$ 为[交线图估计 (1)](axis.md)的型和算子。取 $u\in\operatorname{Dom} A_\tau$，$u_R=(1+L_f)^{-1}(1+A_\tau)u$。该稿给 $u_R\to u$、$L_f u_R\to A_\tau u$ 于二次空间，且 $A u_R$ 一致有界。故在 $A$ 图范数中弱收敛，$D u_R$ 强收敛。对固定紧片和离对角紧集，$c_{u_R}$ 弱收敛到 $c_u$，由[仿射分部 (2)](affine.md)。在 (8) 对 $C_*$ 取弱下极限再穷尽，$B$ 用 $2\langle u_R,L_f u_R\rangle$ 上盖。最后对 $u\in\operatorname{Dom} A\cap\operatorname{Dom}L$ 以 $A_\tau u=Lu+\tau Au$ 送 $\tau\downarrow0$，得 (2)。

对 (10) 固定 $\tau$，选
$$
                       m_\tau(y)=\frac{w(y)}{\tau+w(y)}m(y),
$$
轴上置零。它满足 $|\Delta m_\tau|^2\le C(1+C_m)\Psi$。只需在 $d\ll a\asymp e$ 检查；两权离轴均超过 $\tau$ 时直接用原振荡，靠轴时用较小的 $w/(\tau+w)$ 抵消振荡分母，且这项自身的差为 $O(d/a)$。远处用常数上盖。对 $u_R$ 用 (10)，测试任意 $v\in\operatorname{Dom}\sqrt A\cap\operatorname{Dom}\sqrt L$。由于 $\sqrt f D u_R$ 有界并在每一紧区弱收敛至 $\sqrt{\tau+w}D u$，$\sqrt f D v$ 按支配收敛强收敛，左侧的弱极限代表
$$
                    \langle E_\ell v,m E_\ell u\rangle .
$$
测试域含 $L$ 的型核。故 $E_\ell^*m E_\ell u$ 有定义，范数由 (10) 右侧的极限上盖，其中 $B$ 仍可用二倍总型代替。先对交集算子域送 $\tau\downarrow0$，再用[交线图估计末节](axis.md)的 $L$ 算子核性质及 $E_\ell^*$ 闭性，得 (1)。

对于 $0<c\le m\le C$，从 $m$ 减去 $(c+C)/2$，(1) 和谱演算给余项对 $((c+C)/2)L$ 的相对算子界至多 $(C-c)/(C+c)<1$。如[椭圆速度稿末节](rate.md)，由预解式得在 $\operatorname{Dom} L$ 上自伴，型表示与正有界权相容，故共同域成立。
