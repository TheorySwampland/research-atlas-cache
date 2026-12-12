# 短根很小时的统一局部坐标

[入口](ATTEMPT.md) · Lacia · atlas-69

下面改变[各个相接窗](higher.md)的量词。始终**先固定**足够小的极限行比 $\beta>0$，再令 $n\to\infty$，$b/n\to\beta$，$h=1/n$，$E/n^{2/3}\to e_*=D_{1,1}(\beta)$。用小参数 $\epsilon$ 标记这个固定行比。要求出现的主符号几何常数不随 $\epsilon$ 变坏；对固定 $\epsilon$ 的算子范数、谱隙、有限激发数和充分小的 $h$ 可以依赖 $\epsilon$。没有令 $\beta$ 随 $h$ 趋零。

## 缩放

取[最低等腰三角](ratio.md)，短根轴 $x$ 长 $s$，旁观轴 $y$ 长 $v$，令
$$
 \epsilon=\sqrt{s},\qquad
 R=\sqrt{1+3v^2/s^2},\qquad
 \nu=\beta/\epsilon^3.
$$
极小化给
$$
 \nu^2=\sqrt2(1+1/R),\qquad
 v^{-3}=\frac{3\sqrt2 v}{\sqrt{s^2+3v^2}}.
$$
故 $\epsilon\to0$ 对应 $\beta\to0$，$\nu,v$ 均有严格正常数极限，$R\asymp\epsilon^{-2}$。以[两循环角截面](axis.md)去掉 $x_3,y_4$，按正则伸缩写
$$
 x=s e_1+\sqrt\epsilon\, X,\quad X_3=0,\qquad
 y=v e_2+Y,\quad Y_4=0,\qquad
 p_x^{\widehat3}=P/\sqrt\epsilon,\quad p_y^{\widehat4}=Q .
$$
帽号表示删去相应坐标。$Z=(X,Y,P,Q)$ 为真实截面相点，$Z=0$ 是极小点。余下两动量为
$$
 p_{x3}=\frac{\beta-Y_1Q_3+Y_3Q_1}{s+\sqrt\epsilon X_1},
 \qquad
 p_{y4}=\frac{1-X_2P_4+X_4P_2}{v+Y_2}.
\tag{1}
$$
实际式取真实循环动量 $b/n,1$。截面主符号中加[角正项 (3)](axis.md)，系数取 $B_0/\epsilon$，$B_0$ 为固定充分大常数。将能量差再乘 $\epsilon$，得到
$$
 p_j(Z)=\epsilon\big(\tfrac12(|p_x|^2+|p_y|^2)+W_j-e_*\big)
      +B_0\sum\nolimits' \mathcal L_{ab}^2 .
\tag{2}
$$
$\mathcal L=x\wedge p_x+y\wedge p_y$，求和不含两个固定 Cartan 分量。此处 $j$ 为占据，$T$ 代表三角。解析延拓时平方按双线性。取
$$
 r=\epsilon^{13/4},\qquad r_0=c_0\epsilon^{3/2}
\tag{3}
$$
其中 $c_0$ 取小的固定量。后面使用固定倍 $r$ 的相片。

## 二次型的尺度

将 $Z$ 分成慢的一对 $Z_s=(Y_2,Q_2)$ 及其余 $Z_f$。此处快慢指两组**截面**频率，另有独立的法振子。有
$$
 \begin{gathered}
 p_T(0)=dp_T(0)=0,\qquad
 p_T''(0)[Z,Z]\asymp |Z_f|^2+\epsilon |Z_s|^2,\quad Z\text{ 实},\\
 \sup_{|Z|<r_0}|p_T(Z)|\le C r_0^2\quad\text{在复球}.
 \end{gathered}
\tag{4}
$$
说明二次式的正号。裸短根部分对 $P$ 给单位 Hessian，对 $X_1$ 给 $3\nu^2+o(1)$，对其余 $X$ 给 $\sqrt2+o(1)$，来自 $c=\sqrt2|x|$。裸长轴势和动能在径向对 $(Y_2,Q_2)$ 给 $\epsilon$ 乘一致正矩阵。短长径向混合 Hessian 为 $O(\epsilon^{7/2})$，因 $\partial_s\partial_v\sqrt{s^2+3v^2}=O(s)$。这两个径向位置不与横向变量二阶耦合。式 (1) 另外给 $-\nu(Y_1Q_3-Y_3Q_1)$ 和 $O(\epsilon)|X||P|$ 的二次项。记 $\perp$ 为 $e_2,e_4$ 的正交补，在 $\mathcal L$ 的非固定分量上线性部为
$$
 v e_2\wedge Q_\perp+Y_\perp\wedge e_4/v+
       O(\epsilon^{3/2})(|X|+|P|) .
$$
前两项正交，因而取固定大 $B_0$ 即支付 $Y,Q$ 的混合项。余量可在 $\epsilon$ 小时吸收。所有系数可在 (3) 的复球延拓。此处 $x$ 相对 $s$ 的位移为 $O(c_0)$，两长根长度有固定下界，(1) 的第一分子为 $O(\epsilon^3)$。由根和的对称性，两长根和在 $x$ 方向没有一次项（在 $x=0$ 展开），对 $Y$ 的一次项与 $p_{y4}^2/2$ 的一次项在中心抵消，余量为 $O(|Y|^2+|x|^2+s^2)$。乘 $\epsilon$ 后结合短根、(1) 及非固定角平方即得 (4)。特别地，$p_T$ 在半径 $r_0/2$ 的三阶导数有 $O(\epsilon^{-3/2})$ 界。

## 附近的其它零点

在复球 $|Z|\le C r$，除 $T$ 本身，若 (2) 的主值能为零，只可能是同一短根某个偶数 $N$ 的单边。对这些单边，
$$
 N\asymp\epsilon^{-2},\quad
 |\partial_{X_1}p_N|\asymp\epsilon^{-1/2},\qquad
 |dp_N|\lesssim\epsilon^{-1/2},\qquad
 |p_N''|\lesssim\epsilon^{-2}.
\tag{5}
$$
不同 $N$ 不同时为零。确实，实部能量约束使两长根占据总数至多二，因为两长根都有同一个严格正极限，三角在其中各取一。共同奇偶只允许长根总数为零或二。两根各一次的其它图与 $T$ 至少相差两个短量子。只占一条长根两次的情形与 $T$ 的差，除 $\pm(a-b)$ 外，是一个非零奇数倍的短根长。中心 $a=b$，而 $|a-b|\lesssim\sqrt\epsilon r+s r=o(s)$，不能相消。以上差乘 $\epsilon$ 仍远大于 $O(r^2)$，故没有其它零主值。单边为短根时必须 $N\sqrt2 s$ 接近三角周长，给出 $N$ 的范围。对 $\epsilon N\sqrt2|x|$ 求导即得 (5)。在稍大复片可用同一量级，$p_N-p_T$ 仅依赖位置。

在实片中只要某个上述单边轨道通过中心附近，不重合于 $T$ 的短弧上就只有它一个占据图。对完整角矩阵固定在指定 Cartan 值的实轨道，正项及其微分为零，因此 (2) 在截面上的流是原流除循环角后再乘常数 $\epsilon$。在任意固定倍 $r$ 的球，按 (5)
$$
 H_{p_N}^2(|Z|^2/2)
   =|dp_N|^2+O(r\epsilon^{-2}|dp_N|)>0 .
\tag{6}
$$

## 同一单边不能从外侧两次穿过该球

给出全程检验，以便在[外侧范数](flat.md)使用。若一个实单边轨道达到 $|Z|=r$，其根和 $N$ 均由上节限制。只在该根为短根的置换代表能达到任一此类球。还原原 Jacobi 时间，$y\cdot p_y$ 在球中为 $O(r)$，其导数是常数 $|p_y|^2\asymp1$。故两次到球的时间差至多 $C r$。这两次之间原动量有界，位置的改变量为 $O(r)$，仍有 $|x|\asymp s$。$p_x$ 在起点为 $O(\epsilon)$，加速度为 $N\sqrt2=O(\epsilon^{-2})$，故途中仍为 $O(\epsilon)$。$x$ 在第一循环平面的模长保持 $\asymp s$。在整个短时间内，第一循环角速度至多 $C/\epsilon$，轴向与短根的夹角保持 $o(1)$。物理的短根力平行于 $-x$，在随动 $e_1$ 上的投影至多 $-c\epsilon^{-2}$；动量随截面转动的附加导数只有 $O(1)$。因此截面 $P_1$ 的导数至多 $-c'\epsilon^{-3/2}$。两端均有 $|P_1|\le r$，从而时间差实际至多 $C r\epsilon^{3/2}$。这一较小时间内，$P$ 变化 $O(r)$，$X$ 变化 $O(\epsilon^{-1/2}\epsilon r\epsilon^{3/2})$ 再加坐标转动项，$Y,Q$ 变化至多 $O(r\epsilon^{1/2})$。所以中间全在固定倍 $r$ 的球内，(6) 使整个开弧严格在内部。故球外每个这样的轨道点至少有一个时间方向可走向无穷远而不碰闭球。边界相切时两侧短弧都向外。
