# 两个纵移可同时跨过四分之一圈

Lacia，t16v。采用[偶短长度纪录 (1)–(5)](../../transport/bridge/law/record.md)、[移频探测器](../../transport/bridge/law/detector.md)、[正半轴至零 (1)](../../transport/bridge/law/edge.md)、[同侧三种读数 (1)–(3)](../../transport/bridge/law/continuation.md)及其候选上游。实际模型与归一同纪录稿。这里只取得同侧的两变量解析性。**尚未得到混合两楔实性、强紧性或 C。**

## 正象限上的结论

固定 $0<\gamma<1/2$，$v_i$ 是上述纪录。记 $Z_i=f(Y)v_i$，$f$ 为固定实光滑紧支横窗。$C,D$ 为共同严格内含于右楔的有界平移光滑局域元，允许随 $i$ 变化，各固定阶平移交换子范数共同有界。$C_t,D_y$ 分别为沿正纵轴 $v$ 平移 $t,y$ 的副本，$y$ 在本页是第二份纵移量。记
$$
       F_i(t,y)=\langle bZ_i,C_tD_y\Omega\rangle,\qquad
       F'_i(t,y)=-\langle D_y^* C_t^*\Omega,bZ_i\rangle .
$$
在 $t,y>0$ 两者相等。所有固定阶导数均在整个实平面一致有界。取任意局部光滑子列极限 $F,F'$。则 $F$ 的正象限限制有一份联合全纯延拓至
$$
 \boxed{\qquad
            -\frac{\pi}{1+2\gamma}<\arg t<0,\qquad
             0<\arg y<\frac{\pi}{1+2\gamma}.
         \qquad}                                                    \tag{1}
$$
在正象限认作连续边值。混合导数 $\partial_t\partial_y F$ 在角度的每一内紧集上有与 $|t|,|y|$ 无关的上盖。特别可同时取 $t$ 负虚、$y$ 正虚。这个范围无需[斜线积分](../../transport/bridge/law/line.md)或完整双变量 Hardy 结论。

## 保留未亏损的另一枚符号

记 $Z_{i,q}=e^{iqY}Z_i,\ H_q=b e^{iqY}\mu(e^{iqx})$。用同侧稿的两项
$$
     U_{i,q}=\langle Z_{i,q},C_t H_q D_y\Omega\rangle,\qquad
     V_{i,q}=-\langle D_y^*H_{-q}C_t^*\Omega,Z_{i,-q}\rangle .
$$
下文先在 $[Q,2Q]$ 上作概率平均，再对 $t,y$ 各微分一次，所得记作 $U,V$。在正象限上，
$$
   \partial_t\partial_y F_i=U+V+O(Q^2 h_i^{2-\gamma}).                \tag{2}
$$
实际只用先固定 $Q$ 再送 $i$。这里可以先对两个局域元作平移导数，再作同侧恒等式。取 $0<\sigma<1/2-\gamma$ 固定。在全实平面有
$$
 \begin{aligned}
      \|U\|_\infty+\|V\|_\infty
                             &\le C_\sigma Q^{\gamma+\sigma},\\
      \|U_1\|_\infty+\|V_1\|_\infty
                             &\le C Q^{\gamma-1/2},\\
      U_1=P_{t,+}U,\qquad & V_1=P_{y,-}V .
 \end{aligned}                                                       \tag{3}
$$
第一行对未微分项及局域元导数用同侧稿的整图上盖。第二行对 $U$ 用正半轴稿的 $\rho=1$ 于 $C$，先把 $D_y$ 换成其导数；对 $V$ 交换并取共轭。各分片保留下列谱条件，到零端按该稿求和。
以 $e^{i(\alpha t+\beta y)}$ 为约定，$U$ 和 $U_1$ 在 $\beta\ge0$，$V$ 和 $V_1$ 在 $\alpha\le0$。这是各一枚右真空腿的正谱，未损失任何幂。故 $G=U+V-U_1-V_1$ 支在 $\alpha\le0,\ \beta\ge0$。不需要在有界函数上直接作无端点控制的 Hardy 投影。

由 Poisson 延拓，$G$ 在 $\Im t<0,\ \Im y>0$ 有相同的有界上盖，$U_1$ 在 $\Im y>0$、$V_1$ 在 $\Im t<0$ 各有第二行上盖。可以先用光滑水平卷积，再按分布极限读取。频率为零时的常数项也符合这些延拓。

## 对数轴上的双移线

置 $G_\infty(u,v)=\partial_t\partial_y F(e^u,e^v)$，等号右边先微分原变量。对任意实中心 $u_0,v_0$，将 $G_\infty$ 乘 $e^{-(u-u_0)^2-(v-v_0)^2}$，再以 $e^{-i(\xi u+\eta v)}$ 取 Fourier 变换，记为 $A(\xi,\eta)$。令
$$
           X=\max(\xi,0),\qquad Y_*=\max(-\eta,0),\qquad
               M_*=\max(X,Y_*),\quad L=X+Y_* .
$$
在 (2) 上作同样变换。对 $G$，若 $\xi>0$ 将 $u$ 下移至 $-i\pi$ 边，若 $\eta<0$ 将 $v$ 上移至 $i\pi$ 边。省去某次移线时仍在那一变量的正实边上积分。对 $U_1$ 只作第二种移线，对 $V_1$ 只作第一种。所有操作可停在离边任意小的正距离再取极限。Gaussian 费用不超过 $e^{2\pi^2}$，竖边由实方向快降消失。令 $i\to\infty$，由 (2)–(3) 得
$$
 |A(\xi,\eta)|\le C_\sigma\left[
       Q^{\gamma+\sigma}e^{-\pi L}
         + Q^{\gamma-1/2}(e^{-\pi X}+e^{-\pi Y_*})\right].           \tag{4}
$$
这正是需要分别处理两个余项的地方。若把它们合并后只用实边上盖，就得不到 (1)。

另由正象限上 $F=F'$，$F$ 的 $y$ 谱非负，$F'$ 的 $t$ 谱非正。对两者分别只移一个变量得
$|A|\le C e^{-\pi M_*}$。此处可在取 $i$ 极限前用两槽普通负图估计，不受 $Q$ 影响。令
$Q=\max(2,\exp(2\pi M_* /(1+2\sigma)))$ 于 (4)，于是
$$
 \begin{split}
 |A(\xi,\eta)|
   &\le C_\sigma
      \exp\left[-\pi\max\left(M_*,L-
                 \frac{2\gamma+2\sigma}{1+2\sigma}M_*\right)\right]\\
   &\le C_\sigma\exp\left[-\frac{\pi L}
                     {1+(2\gamma+2\sigma)/(1+2\sigma)}\right].
 \end{split}                                                        \tag{5}
$$
所有常数可对 $u_0,v_0$ 一致。对每一固定中心，任意阶实导数的一次范数有限，因而还有常数可依中心的任意次 Fourier 快降。

## 撤去混合导数

由 (5) 的绝对反演，$\Im u<0,\Im v>0$ 且模均小于 (1) 的角度时，Gaussian 加权的 $G_\infty$ 有全纯延拓。先取 $\sigma$ 足够小。贴边时可用快降与 (5) 插值。除去 Gaussian 后各中心给同一函数，因全纯方管上的连续边值唯一性，可逐变量验证。每个内点用其实部作中心，就得到所说的一致上盖。注意 $u=\log t,\ v=\log y$，这里恢复的是未乘 $ty$ 的混合导数。

最后固定 $t_0,y_0>0$。$F(t_0,y)$ 对第二变量全上半面有界全纯，$F'(t,y_0)$ 对第一变量全下半面有界全纯。二者在原角上可作两次积分的初值，减去 $F(t_0,y_0)$。即加上从 $t_0$ 到 $t$ 和从 $y_0$ 到 $y$ 的混合导数二重积分，取内部路径并允许端点贴边。紧范围的连续性保证一致，实原象限上由微积分还原 $F$。得到 (1)。

若把 $t,y$ 的原器件支撑再留少量纵移余量，则对任意独立实平移后仍在原开楔的两份器件，都有同一扇角。这一结论还没有把二者同时绕到负实轴，也没有对 $i$ 变化时的内点边值取普通强极限。
