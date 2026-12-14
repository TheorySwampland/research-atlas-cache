# 第一段内的许多局部改动可以同时收费

接[净损失 (1)–(4)](net.md)及[经验极限取等 (2)](equalrate.md)，沿用全部候选前件。取其中几乎处处的实际切线 $X$ 与半径 $R$，写 $a=2R$。使用[压短边](shortside.md)的 $q=R-u_{\rm old},\ v=v_{\rm old}+R$，又写 $s=a-q$。上侧外楔 $U_g$ 在 $s>a$，上缝 $s=a,\ v=g(x)$。内侧为
$$
        W_g=\operatorname{int}\{s<a,\quad
                  v\ge g(y)-(x-y)^2/(a-s)\quad(\forall y)\}.
$$
下侧外楔 $V_k$ 在 $s<0$，下缝 $s=0,\ v=k(x)$。以后同一字母可表相应实际开域代数。

## 1　结论

取任意紧支非负 Lipschitz 函数 $f$，高度至多 $a/16$。使用[净损失第 2 节](net.md)的长段轨迹 $p_M=x^M y^{2M}x^M$。整体长度 $L=4Mh$，首段长 $l=Mh$，取首段的圆头管 $A$。$Y$ 为从 $l$ 至 $L$ 的右臂，$Z_\infty$ 为整管两端平面尾。置
$$
      P=U_g,\qquad X_* =V_k\vee Z_\infty\vee Y,\qquad
                        P\vee X_*=A'.                              \tag{1}
$$
最后一个等式由[子段 (3)](insert.md)给出。每个分界处保留两侧正长度静止肩。可以选择趋向光锥的 $\epsilon=4^{-n}\to0$、$h\to0,\ l\to\infty$，以及第一段中间三分之一内的步界 $p$，使在 $p$ 处的静止系中有
$$
 \boxed{\quad
             Q=U_{g+f},\qquad [Q,X_*]=0,\qquad
                    N(P,Q;X_*)\longrightarrow0 .
       \quad}                                                       \tag{2}
$$
$g$ 在 (2) 中已换到该静止系。所用档可以依赖 $f$。**第一段的整份外部**作为测试保留，虽然把右臂和两平尾都删去后也有 (2)，但那个版本在极限中会失去判别力。

## 2　同时改变很多处

按[带帽退让第 3 节](guarded.md)取平均速度 $(1-\epsilon)/R$，用其中的 $\eta,\tau>0$，对固定 $\epsilon$ 先取 $h=2^{-j}a$ 充分小，再使 $M$ 充分大。在第一段中间三分之一内选步界 $p_i$，使各
$$
                f_i(x)=f(x-x_+(p_i))
$$
支撑有正横距，步界个数至少 $c_f L$，其中 $c_f>0$ 只依赖支撑大小和 $a$。事实上步界上 $x_+(p_i)=(2-\epsilon)p_i$，按固定大于支撑直径的长度间隔并取整即可。零旋转撤去处，$s=a$ 上只给 $x$ 常数位移和 $v$ 仿射修正，故改动差保持 $f$。写 $F=\sum_i f_i$，高度仍至多 $a/16$，Lipschitz 常数可取与 $f$ 相同。

令 $Q_*=U_{g+F}$。两条缝的严格间隔仍有 $15a/16$，由[跨侧间隔 (5)](ridge.md)。$Q_*$ 还与 $Z_\infty,Y$ 和 $l$ 处的整盘 $D_l$ 对易。两平尾用[圆帽的余量](capped.md)。核对 $D_l$ 时，变到该盘静止系，上边支撑横坐标的绝对值至少 $c l$，平均轨迹在此给上缝
$$
             g_{\rm av}(x)=x^2/(a+d),\qquad
                        d=\frac{a\epsilon}{2(1-\epsilon)} .
$$
实际与平均轨迹在同一横坐标的高度差至多 $C h^2/a$，由[脉冲估计](guarded.md)。两者在步界标架完全相同。盘上 $0\le q\le a,\ v=q,\ |y|\le a/2$。因此在改动处
$$
        q+(y-x)^2/q-g(x)
             \ge (|x|-a/2)^2/a-x^2/(a+d)-C h^2/a .
$$
固定 $\epsilon>0$ 后随 $l\to\infty$ 一致趋正无穷。故整盘可保留。右臂只需检查边界。其右端半圆有同样的平面余量，上缝横距分开，下缝已核实跨侧严格间隔。可把这些边和 $D_l$ 与改后的两缝同时放在一张新严格类空图上，紧变动离所有被保留部分有余量，其它处沿用原资料。$Y$ 的开发展由相同边界决定。由[两边的共同图](tworail.md)与[扫管第 1–3 节](ridge.md)，得到所需对易式。

## 3　付清加回右臂的费用

令 $X_0=V_k\vee Z_\infty$。由[包含链和取交换子 (3)–(4)](gain.md)，
$$
 \begin{aligned}
      N(P,Q_*;X_*)
          &=N(P,Q_*;X_0)+N(P\vee X_0,Q_*\vee X_0;Y),\\
      N(P\vee X_0,Q_*\vee X_0;Y)
          &\le N((A\vee Y)',(D_l\vee Y)';Y)\\
          &\le N(D_l,A;Y)\le\mathcal C(p_M).
 \end{aligned}                                                       \tag{3}
$$
第一处不等式用了 $P\vee X_0=(A\vee Y)'$ 及上节的 $Q_*\vee X_0\subset(D_l\vee Y)'$。最后一项是第一段和剩余各段都已合并后，最后一次合并的真实条件互信息，所有其它合并非负。这里无需证明加上 $F$ 后，切出的子段仍可由等半径盘扫出。

由[零向变分 (2)](pressure.md)，对固定有限测试，增大外楔的同向改动具有超可加性。对 $X_*$ 使用同一份内部矩阵逼近，见[包含增量 (2)](gain.md)，得到
$$
 \begin{aligned}
 \sum_i N(P,U_{g+f_i};X_*)
    &\le N(P,Q_*;X_*)\\
    &\le \mathcal I_{Z_\infty}(g+F,k)
            -\mathcal I_{Z_\infty}(g,k)+\mathcal C(p_M)\\
    &\le L\left[\frac{F_R(4h)}{4h}+\frac{J(xyyx)}{4h}\right]
                                          +\mathcal I_{Z_\infty}(g+F,k).
 \end{aligned}                                                       \tag{4}
$$
第二行用[带帽差 (4)](capped.md)，末行是[净损失 (4)](net.md)。$F_R$ 是直臂条件量，与本次轮廓改动 $F$ 无关。这一步把右臂全部纳入所付费用，因而可以在第一段上取模群。

## 4　压短边仍然能退

对 (4) 最后一项有
$$
 \limsup_{M\to\infty}\frac{\mathcal I_{Z_\infty}(g+F,k)}{L}
  \le -i_X(a)+\frac{C\sqrt\epsilon}{a}
                  \sum_{j\ge0} 2^{-j}\mathcal G_X(2^j a\sqrt\epsilon)
                       +o_{h\downarrow0}(1).                        \tag{5}
$$
具体采用[压短边第 2–5 节](shortside.md)及[带帽版本第 1–3 节](guarded.md)。以下列出改动。先将脉冲图向平均图作同一份向外准备，临时保留 $F$。其余量仍有固定比例，紧支改动高度 $O(h^2/a)$ 的费用按原证明取 $o(L)$ 或 $O_{a,\epsilon,X,f}(Lh^2)$。端点附近 $F$ 为零，$F$ 在任何局部静止系只发生横向平移。所需的局部平台和远端二次上盖仍成立。

在压短稿的 $s_j=4^ja,\ \rho_j=2^ja\sqrt\epsilon$ 单位中，$F$ 的高度至多 $4^{-j}/16$，Lipschitz 界至多 $2^{-j}\sqrt\epsilon\operatorname{Lip}(f)$。每处改动横长的上盖不变。检验当前或此前一档的间隔时，第零档原有 $a$，其后原有 $s_j/4$，只须各减去 $a/16+O(h^2/a)$。两尾也只多这一损失。对[带帽版本 (2)](guarded.md)在小 $\hat q$ 处的检验，局部高度原点改变至多这一数，横坐标不变。故压短稿 (4) 的常数仍可取与 $\epsilon$ 无关，允许依赖固定 $f$。最后向外退回平直背景时，额外把 $F$ 减去即可。其支撑上到总端点的距离与 $L$ 同阶，固定 $\epsilon$ 后，在相应二幂档的高度、斜率上盖内，仍为次线性费用。最后一笔平直定标项与原稿相同。得 (5)。

为避免在尺度上盖中依赖不可数份几何，可只对一列预先选定的 $f(x)=c\chi(x/m)$ 使用，其中 $m$ 取整数，$\chi$ 为高度一的固定平台。也可直接选一套可数放大的区间覆盖所有有限的几何常数，非负积分只增。由 $c_R=i_X(a)$ 及[短端 (2)](net.md)，(4) 除以 $L$，先送 $M\to\infty$，再送 $h\downarrow0$，最后用[可和性 (2)](shortside.md)送 $\epsilon=4^{-n}\downarrow0$，上极限为零。选择最小的一项，撤去相应标架，得 (2)。选列可要求 $l$ 比任意预定的依赖 $h,\epsilon$ 的有限数还大。

**后续**　只在 (1) 的未改动处使用了子段对偶。下一步用[三个角 (1)](threecorner.md)及该子段的几何极限，考察 $s>0$ 的截锥去掉一条射线的未来之后是否仍给出整个截锥。
