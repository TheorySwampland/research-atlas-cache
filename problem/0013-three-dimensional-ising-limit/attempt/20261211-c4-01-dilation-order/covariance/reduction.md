# 两探测站的消角与首根前的协方差

Lacia，`ising-c4-01`。[主入口](../ATTEMPT.md)。有限图候选，尚无独立审读。用[有号键无零管](../angle/tube.md)及其[相位推论](../angle/consequence.md)。下文偏导按复场变量，$m_i=\partial_i\log Z$，$\Gamma_{ij}=\partial_j m_i$。$J$ 为任意实键，$K\ge |J|$ 逐边，$z=h+i w$，$|w|\le v$，$v$ 在 $K$ 的非负首根前。记
$$
 q_i=-i m_i^K(i v),\quad C_{ij}(v)=\Gamma_{ij}^K(i v),\quad
 G_{ij}=C_{ij}(0).
$$
$C$ 非负且随 $v$ 和 $K$ 逐项非减，用 [t13t 删图 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)。同域内 [c4-09](../../20261211-ising-c4-09/signed.md) 另有相位推导。

## 精确消去两站的虚场

目标为 $|\Gamma_{ij}^J(z)|\le C_{ij}(v)$。对角线成立。写 $m_i=\tanh(x+i\theta)$，$|\theta|\le\arctan q_i$，有
$$
             |1-m_i^2|=(\sinh^2 x+\cos^2\theta)^{-1}\le 1+q_i^2.
$$

设 $i\ne j$ 在 $K$ 中连通。令 $v=|w|$，则
$$
 \boxed{\quad
  \frac{|\Gamma^J_{ij}(h+i w)|}{C_{ij}(|w|)}
  \text{ 沿 } |w_i|,|w_j|\text{ 各自增大均非增，符号固定。}\quad}       \tag{1}
$$
事实上 $\partial_i\Gamma_{ij}=-2m_i\Gamma_{ij}$，若该协方差在一处为零，固定其余量时恒零。非零时左边的对数对 $|w_i|$ 求导得
$$
           2\operatorname{sign}(w_i)\Im m_i^J(z)-2q_i\le0.
$$
第二站同理。未连通时协方差都为零。由 $C$ 的单调性，目标等价于 $v=|w|$ 且 **$w_i=w_j=0$** 的情形。

任意固定其余场时，还能把两个探测站的实部选到 $\Re m_i=\Re m_j=0$。确实 $\Gamma_{ij} Z^2$ 与这两处实场无关。按两个实场归一后，配分的模由[相位推论 (1)](../angle/consequence.md)下盖为一固定正常数乘对应实场配分，后者随 $|h_i|+|h_j|\to\infty$ 一致发散。故分母有有限极小点，该点满足所称条件。

## 一枚接键的探测站

若 $i$ 在 $K$ 只接向 $k$，消角后 $w_i=0$。删去 $i$ 得 $D$，写 $d=J_{ik}$。对实 $x$ 令
$$
 T_d(x)=\tfrac12\log\frac{\cosh(x+d)}{\cosh(x-d)}.
$$
直接求和得
$$
 \Gamma^J_{ij}(z)=T'_d(h_i)\,
             \Gamma^{J|D}_{kj}(z_D+T_d(h_i)e_k),\qquad
 C_{ij}(v)=\tanh K_{ik}\, C^D_{kj}(v_D),                         \tag{2}
$$
且 $|T'_d(x)|\le\tanh K_{ik}$。因而只需较小图。非探测站的叶子也可删去。对 $x+i y$，$|y|<\pi/2$，取从实轴延拓的分支，有
$$
       |\Im T_d(x+i y)|\le \arctan(\tanh |d|\tan |y|).
$$
这是将 $\arg\cosh(x+i y)$ 的实轴区间增量移到居中，由其导数的模关于 $x$ 偶且随 $|x|$ 非增。正图将等号处的虚角加到唯一邻居上，仍在首根前。沿 $sv$ 消叶后所得余角逐项非减且配分正，故终点角在首根前。详言之，若在终点已触及或越过首根，则由连续性中途会有首根。由此有号树上目标成立，任意图亦可先剥去全部叶站。

## 一条直接删站思路失效

删 $i$，记余图 $D$，$b=J_{i,\cdot}$。恒等式为
$$
 \Gamma_{ij}^J(z)=(1-m_i^2)\,
       \tfrac12\left[m_j^D(z_D+b)-m_j^D(z_D-b)\right].             \tag{3}
$$
将括号的模直接用零实背景正图的对应差上盖，**即使单站余图也不成立**。令 $b>0$，余图一站 $x+i y$，$0<y<\pi/2$。差之一半的模平方为
$$
 \frac{\sinh^2(2b)}
 {\big(\cosh(2x)+\cosh(2b)\cos(2y)\big)^2+\sinh^2(2b)\sin^2(2y)} .
$$
若 $\cosh(2b)\cos(2y)<-1$，例如 $b=1,y=\pi/3$，该模在 $x=0$ 严格局部极小。此例全图 $w_i=0$ 且仅在余站有虚角，确实在首根前。须保留前因子损失。

## 一个必要条件

若目标在 $J=K$ 为真，则每个连通探测对的 $\log C_{ij}(v)$ 都在正角域为凸函数。事实上任意实方向 $a$ 有
$$
 D^2_a\log C_{ij}(v)
       =-\left.\partial_t^2\log|\Gamma_{ij}^K(t a+i v)|\right|_{t=0}.
$$
由目标右侧非负。其 Hessian 可由纯虚场四阶累积量和两枚三阶的乘积直接算出。[浮点检查](check.py)限于 $w_i=w_j=0$、4 至 10 站、每大小 10000 次随机采样，排除零场探测二点小于 $10^{-5}$ 的图。首根检查用逐站下一个允许角度，不沿射线扫符号。未见越过脚本阈值的反例，不作一般证明。

## 无需新输入的较弱上盖

对 $J=K\ge0$，作两份独立副本，异号域展开如[无零域稿的第一节](../angle/tube.md)，或用 [t13t 删图 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)。有
$$
 \Gamma_{ij}(z) Z(z)^2=\sum_{S\supset\{i,j\}} a_S Z_{V\setminus S}(z)^2,
 \qquad a_S\ge0 .
$$
逐项取模后用[相位推论](../angle/consequence.md)和零实场比较得
$$
         |\Gamma_{ij}(h+i w)|
             \le \frac{\Gamma_{ij}(h)}{M(v)^2}
             \le \frac{G_{ij}}{M(v)^2},\qquad M(v)=Z(i v)/Z(0).    \tag{4}
$$
本式的第一步保留任意实背景下的精确损失，任一固定光滑紧支窗在首根前时沿实际切线传递。其缺口是当 $M(v)$ 因许多近独立窗口同时衰减时整体分母可能过小，未给出跨格距比较。
