# 一根斜光线上的两翼联合估计

ising-max-10，Lacia。接 03 [两片延拓 (2)][join]（29b5db0c）、[弯曲远楔 (2)–(3)][bend]，t16x [秩提升 (1)、(6)][rank]（580f2fbc，Git blob 8157fb56）和 07 [平面加性 (1)][slice]（9c114f52）及各自候选输入。此处只用 03 的换腿方法与区域几何，不用余量共同核。物理度量 $2du\,dv-dy^2$，$u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$。

## 规格

题定实际切线、单位向量 $z$，$\omega$ 真空，$\partial=\omega_z-\omega$。取 $0<h<R/10$，$H=R/h$，令
$$
       T=320000 R^2/h,\qquad \ell=(T,h/64,100R),\qquad
       c_s=sT+8R.
$$
取光滑非负 $g$，零于 $|y|\le10R$，等于 $6R$ 于 $|y|\ge20R$，介于两值之间。记 $\mathcal R(c,b,g)$ 为
$\{u<c,\ v>b\}$ 的右楔代数由 $e^{ica} e^{-iH_g}e^{-ica}$ 共轭后的代数。这里 $a$ 是 $u$ 平移生成元，$b$ 在本页的区域参数中为实数。该代数包含开区
$$
          u<c,\qquad v+\frac{(y-y')^2}{2(c-u)}>b-g(y')
                              \quad(\forall y')                      \tag{1}
$$
内严格包含的小菱形。设有 $0<\epsilon<1/2$ 使 $\partial$ 在以下限制上范数均至多 $\epsilon$，
$$
 \begin{gathered}
        \{u>h/10,\ v<-h/10\},\qquad
        \{u<-h/10,\ v>h/10\},\\
        \mathcal R(c_s,h/8,g),\qquad 1\le s\le2 .
 \end{gathered}                                                       \tag{2}
$$
平楔只需用到下文的扫过区域及秩提升的缓冲。

设 $\mathcal A,\mathcal B$ 分别为零时面 $h/2<\pm x<2R,\ |y|<2R$ 上的局域代数。则有共同常数
$$
 \boxed{\begin{aligned}
    |\partial(AB)|&\le C\epsilon^{c/H}\|A\|\|B\|,\\
    \|\partial\|_{(\mathcal A\vee\mathcal B)_*}
          &\le C\exp(C H\log(2H))\,\epsilon^{c'/H}
 \end{aligned}}                                                       \tag{3}
$$
其中 $A\in\mathcal A,\ B\in\mathcal B$。只需 [单直缝稿 (1)](seam.md) 的 $E$ 两翼时，含其 $h/10$ 邻域的局域代数已经包含在这里。

## 同时向前和横移

按平面加性，可用离零时面小于 $h/100$ 的小菱形，右侧限制到 $u<-h/4,\ v>h/4$，左侧反号，各处 $|u|,|v|,|y|<3R$。取两枚收缩，固定 $A$ 不动，将左侧 $B$ 移到 $B_s=\tau_{s\ell}B$。令 $a_*=h/(16T)$。整个 $-a_*<s<4$ 上，$B_s$ 的支撑仍在 (2) 的左楔，故与 $A$ 交换。对 $1\le s\le2$，两份支撑还**同时**满足 (1)，用 $c=c_s,\ b=h/8$。右侧已满足 $u<c_s,\ v>h/8$。左侧 $0<c_s-u<11R,\ |y|>97R,\ v>-3R$，当 $|y'|\ge20R$ 时由 $g$ 支付，余下的 $y'$ 由几何项支付。切口随 $s$ 移动，故支付横向几何项时，分母从 $T$ 降回 $R$。于是
$$
                         |\partial(A B_s)|\le\epsilon
                                \qquad(1\le s\le2).
$$

按秩稿 (6)，从 (2) 第一份左楔的交换子取收缩 $V$，$\|V\Omega-z\|\le C\sqrt\epsilon$。令 $X=V^* A V-A$。其实轴上要用的是
$$
       \big|\partial(AB_s)-\langle\Omega,X B_s\Omega\rangle\big|
                         \le C\sqrt\epsilon,\qquad [X,B_s]=0
                   \quad(-a_*<s<4).                                \tag{4}
$$
最后一式精确成立。$\ell$ 为未来零方向，故真空矩阵元由正能量平移在上半面全纯有界，交换后在下半面同样有界。跨 (4) 区间粘合，得 $\mathbb C\setminus((-\infty,-a_*]\cup[4,\infty))$ 上模至多二的全纯函数 $F$。增大 $T$ 到固定的两倍也可，方向变为未来类时。

## 裂口端的代价

$F(w^2-a_*)$ 在 $\Re w>0,\ |w|<1.8$ 全纯，在实段 $[1.1,1.3]$ 上模为 $O(\sqrt\epsilon)$。在半圆中挖去该段，该段的调和测度在 $w=\sqrt{a_*}$ 至少为 $c\sqrt{a_*}$。例如取半径 $1/2$ 的同心右半圆，其圆弧中部该调和测度有固定正下界，在小半圆内对这一段弧用 Poisson 下盖。具体将固定非负光滑弧窗关于虚轴作奇延拓，圆心处沿正实轴导数严格正，余项 $O(|w|^2)$。由两常数不等式
$$
                 |F(0)|\le C\epsilon^{c\sqrt{a_*}}
                          = C\epsilon^{c_1/H}.
$$
结合 (4) 得 (3) 首式。与沿同宽小盒逐次延拓相比，只损失一次相对缝宽。

对秩提升，可把右片放在以 $(h/4,0)$ 为顶、内外半径 $h/10,4R$ 的右半环内，取其变宽参数为 $c_2 h/R$，$c_2$ 充分小。缓冲后的右片仍在 (2) 对应右楔，左片在其交换子。故秩稿的参数至多 $C H\log(2H)$。取该稿 (1) 的 $k=1$，秩取 $\lceil\epsilon^{-c_3/H}\rceil$，其中 $c_3$ 足够小，得 (3) 次式。这里的指数代价作用于已经经过裂口延拓的精度，不能交换这两步。

[join]: ../../20261211-ising-c4-03-even-channel/shell/join.md
[bend]: ../../20261211-ising-c4-03-even-channel/remote/bend.md
[rank]: ../../20261211-ising-kac-fold/modular/rank.md
[slice]: ../../20261211-ising-c4-07-radial-comparison/cone/slice.md
