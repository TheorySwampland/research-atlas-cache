# 两份弥散正源的磁荷比

Lacia，ising-09。沿用[实际切线相对变分 (1)](continuum.md)、[变分式 (4)](../deform/value.md)的候选输入。取实际切线的正倍数 $X,Y$，全正轴二点核双向可比。定义
$$
          c=\inf_{v\ge0,\ v\ne0}\frac{P_Y(v)}{P_X(v)}
                   \in(0,\infty),\qquad
          P_Z(v)=-[s^3]Q_Z(s v).
$$
这里取全部非负光滑紧支体窗。三标核及有界逼近允许有界紧支可测窗。特别注意此处的 $c$ 对当前整对场取下确界，若只在其共同短距极限上取则可能更大，不可直接混用。

## 变分比较

设非负非零有界紧支源 $x,y$ 满足 $y\le x/\sqrt c$。令
$$
              F_c(x,y)=\int \frac{y}{\sqrt{1-c(y/x)^2}},
$$
在 $x=0$ 处取零，在 $y=x/\sqrt c>0$ 处取无穷。则
$$
 \boxed{\quad
             V_Y(y)^{-2}\ \ge\ c V_X(x)^{-2}+F_c(x,y)^{-2} .
 \quad}                                                            \tag{1}
$$
事实上令 $w=w_y$ 为 $Y$ 变分极大点，$\nu=w/V_Y(y)$。有
$$
 \begin{aligned}
 V_Y(y)^{-2}
   &=c\left(\int\nu^3/x^2+2P_X(\nu)\right)
     +2\big(P_Y(\nu)-cP_X(\nu)\big)
     +\int\nu^3(1/y^2-c/x^2).
 \end{aligned}
$$
$\nu/y$ 有界，故 $\nu/x$ 也有界。第一项由 $X$ 变分式下盖，末项由 Hölder 下盖，即 (1)。全式还保留了同一极小方向上的三次余量。

若 $\mathfrak e_X(x)\to0$，则 $\mathfrak e_Y(y)\to0$，用[切线容量 (1)–(2)][cap]及单调性。因此一致有
$$
        Q_Y(y)\le
         (1+o(1))\big[c Q_X(x)^{-2}+F_c(x,y)^{-2}\big]^{-1/2}.     \tag{2}
$$
特别在 $y=t x$、$0<t\le1/\sqrt c$ 的情形，末项为 $(t^{-2}-c)/|x|^2$，误差同时允许 $Q_X(x)/|x|\to0$ 和 $t\to0$。当 $Q_Y(y)/Q_X(x)$ 逼近 $1/\sqrt c$，(2) 无法统一反解 $F_c(Q_X(x),Q_Y(y))$ 的上盖。若 $1-c(Q_Y(y)/Q_X(x))^2$ 有固定正下界，则可反解为 $(1+o(1))F_c(x,y)$。

## 近取等方向

令 $A=V_Y(y)^{-2}$，$\Delta=A-cV_X(x)^{-2}-F_c(x,y)^{-2}$。若 $F_c(x,y)<\infty$，记
$$
            u=\frac{y}{F_c(x,y)\sqrt{1-c(y/x)^2}} .
$$
它是概率密度。上述分解给
$$
       2(P_Y(\nu)-cP_X(\nu))\le\Delta,\qquad
              2\|\nu-u\|_1^2\le F_c(x,y)^2\Delta .                 \tag{3}
$$
第二式中，在 $u\,dx$ 下令 $r=\nu/u$。有 $E r=1$，$E r^3-1=E[(r-1)^2(r+2)]\ge2(E|r-1|)^2$。反之，若仅知 $\Delta/A\to0$，还需 $F_c(x,y)^2 A$ 有界才能按此式断言分布接近。对于实际场，(2) 达到相对取等且比值与 $1/\sqrt c$ 有固定正间隔，才自动给出这一有界性。

## 与原格方向的关系

在题定原格的 $L$ 稀疏点表上取 $X$ 为原坐标，$Y$ 为整数 $k$ 倍站。把 $x,y$ 换为两张表各站剂量的双曲正切，$M_k$ 用[弥散膨胀 (1)](../cosine/dilute.md)，取 $c=1/M_k$。当 $e_X\to0,\ L\to\infty$，(2) 仍成立。这里 $P_*$ 只删三标全重，故不可直接援用每个站三标有序来获得系数 $c$。

沿 (1) 同一推导，令 $w$ 为 $Y$ 表的格上极大点，$|w|=V_Y$。任意站集 $A$ 都有 $w(A)\le V_{Y,A}\le C_k Q_{X,A}$，由[格上 (2)](relative.md)、[逐站膨胀 (4)][packing]及固定倍单站权比较。最后一项也可直接由容量式将一份可行权缩小固定倍。取停止半径均为 $L$，于是[截断同窗比较 (1)](../cosine/cubic.md)里的截断恰好只去掉全重，且
$$
            \sum_i w_i g(L)^2 w(B_L(i))^2\le C_k e_X^2 V_Y.
$$
若 $P_{X,*}(w)/V_Y\to0$，丢掉三次差至多损失 $o(V_Y)$。否则取有正下界的子列，该同窗比较给 $P_{Y,*}(w)\ge(c-o(1))P_{X,*}(w)$。两表三标双向可比、$2P_{Y,*}(w)\le V_Y$，所以仍至多损失 $o(V_Y)$。以 $V_Y^3$ 除后代回，再用[原格相对变分](relative.md)，得 (2)。这也给出了随 $t\downarrow0$ 变化的[多倍率稿 (7)](../audit/vector.md)的相对上盖，该处约定 $y_i=t x_i$ 发生在双曲正切坐标。

[cap]: ../../20261211-scale-rigidity/capacity/continuum.md
[packing]: ../../20261211-ising-kac-fold/packing.md

## 小支撑上可以精确使用共同短距常数

对 $X,Y$ 作共同放大，用 $g_X(r)=\sqrt{K_X(r)}$ 定单位。设
$$
 c_{\rm near}=
       \inf_{U,V,\ v\ge0,\ v\ne0}\frac{P_V(v)}{P_U(v)},
 \qquad
 \left(\frac{X(r\,\cdot)}{g_X(r)},\frac{Y(r\,\cdot)}{g_X(r)}\right)
                     \longrightarrow (U,V)
$$
在这里指沿某列 $r\downarrow0$ 同时取得的两条场律极限，$v$ 为非负光滑紧支窗。则
$$
       \lim_{a\downarrow0}\,
          \inf_{\operatorname{diam}(\operatorname{supp}v)\le a}
                       \frac{P_Y(v)}{P_X(v)}
                            =c_{\rm near}.                         \tag{4}
$$
上盖将固定窗缩到给出共同短距极限的尺度即得。反向沿用[同窗稿 (2) 后的求和](../cosine/cubic.md)，下面核对粗端。

固定正整数 $m$ 和 $\delta=2^{-m}$。每个二幂尺度 $R$ 取连续均匀平移网格，将各胞 $C$ 的 $v|_C$ 与半宽 $\delta R$ 的固定形状光滑概率窗卷积为 $v_{C,R}$。固定 $m$ 时，所有 $R\le R_0$、所有非空胞，均有
$$
      P_Y(v_{C,R})\ge(c_{\rm near}-o_{R_0\downarrow0}(1))P_X(v_{C,R}).
$$
若不然，取反例依胞中心平移、按 $R$ 定标，原中心权先归一至概率，再抽取弱极限及共同短距极限。卷积后是固定支撑上光滑概率窗的极限，三标按分离紧集传递，用全几何上盖和一致密度去近碰撞，得到矛盾。

对 $Z=X,Y$，前述同窗求和给
$$
 \frac1m\sum_R E\sum_C P_Z(v_{C,R})
                    =(1+o_{m\to\infty}(1))P_Z(v)
$$
一致于 $v$。逐三标看，直径 $D>0$ 时，$R<D$ 没有贡献，$D\le R\le D/\delta$ 的同胞概率为 $1-O(D/R)$，$\delta R\le \xi D$ 时的核扰动相对上盖随 $\xi\downarrow0$ 一致趋零，由共同重标度紧性和碰撞延拓。其余各项上盖为 $C K_Z(\max(D,\delta R))$，$R>D/\delta$ 的总和至多 $C K_Z(D)$。先送 $m$ 再送 $\xi$ 即可。只用最大范数的直径，欧氏直径与其固定倍可比。

给定 $R_0$，$R>R_0$ 的和至多 $C_m K_Z(R_0)|v|^3$，因为平滑后的核期望至多 $C K_Z(\delta R)$。当 $v$ 支撑直径至多 $a$，原式 $P_Z(v)\ge c' K_Z(a)|v|^3$。因此粗端相对费用随 $a\downarrow0$ 消失。依次取 $m$ 大、$R_0$ 小、$a$ 足够小，证得 (4)。

特别地，若 $x$ 支撑直径趋零、$\mathfrak e_X(x)\to0$ 且 $0\le y\le x/\sqrt{c_{\rm near}}$，则 (2) 可将 $c$ 换为 $c_{\rm near}$。直接在原分解中使用 $P_Y(\nu)\ge(c_{\rm near}-o(1))P_X(\nu)$，只增加 $o(1)A$ 的误差，不改 $F$ 的系数。这给出了人工源对在任意个微观小胞内同时适用的必要约束。

## 保留奇异端的下半连续性

设 $c=c_{\rm near}$。对每一列有限组胞，设每胞内的源 $x_i,y_i$ 满足上节最后一段的条件，支撑直径及 $\mathfrak e_X(x_i)$ 的组内最大值都趋零。写 $X_i=Q_X(x_i),\ Y_i=Q_Y(y_i)$。可取组内共同的 $\omega\downarrow0$，使
$$
       F_c\left(X_i,\frac{Y_i}{1+\omega}\right)\le F_c(x_i,y_i).    \tag{5}
$$
左边是[人工源对](pore.md)的标量透视函数。直接将 (2) 中的 $1+o(1)$ 收入左侧即可。这里不反解未经修正的 $F_c(X_i,Y_i)$。

若在固定紧集上取任意代表点 $z_i$，使 $\sum X_i\delta_{z_i},\sum Y_i\delta_{z_i}$ 弱收敛于有限测度 $\xi,\psi$，那么
$$
      F_c(\xi,\psi)\le\liminf \sum_i F_c(x_i,y_i).                 \tag{6}
$$
先按代表点汇总，(5) 左侧的和由透视函数的次可加性下盖聚合的费用。$Y_i/(1+\omega)$ 给同一个弱极限。取二幂细分网格，选共同平移避开 $\xi+\psi$ 在各层面的质量。每个固定层的聚合费用由有限维下半连续性传到极限，再按条件均值鞅及 Fatou 恢复全费用。也可直接使用凸齐次积分的弱下半连续性。

特别地，$y_i=t x_i,\ t\to0$ 且 $\sum |y_i|$ 有界时，右边为 $\liminf\sum |y_i|$。这允许各胞的 $Y_i/X_i$ 逼近奇异端。若 $\sum X_i$ 无统一上盖，(6) 不能直接使用。
