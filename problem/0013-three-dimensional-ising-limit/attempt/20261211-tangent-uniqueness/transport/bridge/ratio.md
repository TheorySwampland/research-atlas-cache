# 三次磁荷成比例时的联合下盖

采用同端 [skeleton 的标记投影 (1)–(7)](../skeleton/projection.md)、[一次复制 (1)–(10)](../skeleton/decision.md)、[二阶矩阵迭代 (5)](../skeleton/gram.md)与相应的原格工作输入。所有结论保留候选状态。关键是投影方向要随两份费用权变化。以下用两份权的实际比值决定每一步的下盖。与[对应上盖](escape.md)合用可确定近临界复制的指数阶。

## 磁荷匹配与表

固定 $k\ge2$，取一列三维最近邻单位耦合、零场无限自由精确临界的实际聚点对
$$
        X_R\Rightarrow X,\qquad X_{kR}\Rightarrow Y,\qquad
                      b_{kR}/b_R\to\lambda>0,
                            \quad b_R=1/u_R .
$$
固定立方并拉回到单位立方，仍以 $X,Y$ 表示。按[磁荷恢复](../charge.md)的规范记
$$
              Q_X(f)=\frac{\mathcal L_X(e^{X(f)})}{E e^{X(f)}},
                  \qquad Q_{\rho Y}(f)=Q_Y(\rho f)/\rho .
$$
给定整数 $m\ge2$ 与 $\rho>0$，假定在本立方上有
$$
        D^{2h+1}Q_X(0)=\rho^{2h}D^{2h+1}Q_Y(0),
                          \qquad 1\le h<m.                         \tag{1}
$$
一次项本来相同。$m=2$ 即三次磁荷张量成正比例。这里只要求匹配到指定阶，并不要求下一阶已不同。

起始取一张固定两标的真站表，下一节说明选择。先按复制强度比 $\delta$ 作一次规则中心复制，再按 $1+\delta$ 连续复制 $j$ 次，所得表记为 $E$。强度比是每步 $N b_R^2/b_{\rm old}^2$ 的极限，首步旧单位为一。最后按强度比一再作一次常权复制得 $E'$，记其标数为 $M'$，粗层半径为 $R'$。所有几何与[规则复制](../skeleton/score.md)相同，允许每个终深重选全部半径。

用 $\mathcal J_*(E)$ 表[无穷远微分同翻](../skeleton/infinitesimal.md)的最优值。$J_f(E')$ 表[有限体窗端点](walk.md)的真实最优同翻数，$f$ 为固定非零非负光滑紧支体窗，支撑与测量立方有正距。对 $\delta\downarrow0$，有固定 $c_1>0$，在
$$
                      j\delta^{m+2}\le c_1
$$
内，能同时选择实际表使
$$
 \boxed{\qquad
       \frac{J_f(E')}{M'b_{R'}}\asymp\mathcal J_*(E)
                    \ \ge\ c\exp(-C j\delta^{m+1}).
 \qquad}                                                            \tag{2}
$$
尤其当 $m=2$ 时，即使 $j\delta^2\to\infty$，只要 $j\delta^3$ 有上盖，仍有不退化的联合下盖。若五次项确实不同，[对应上盖](escape.md)说明一般不能再延到 $j\delta^4$ 有界的全区间。

## 两枚真标就可得到正定初始矩阵

选固定格步 $d$ 使 $G(d e_1)\ne G(kd e_1)$。这样的 $d$ 一定存在，否则沿 $k$ 的幂级数会与正二点趋零矛盾。起始表 $E_0=\{0,d e_1\}$，两层采用 $i\leftrightarrow ki$，写 $z_1,z_2$ 为两对的原站和。测量 $z_1$ 及 $z_1^2 z_2$，各自两份原格磁荷为
$$
          (1,1),\qquad 2(1+G(kd e_1),\,1+G(d e_1)).
$$
故[旧表磁荷分数](../skeleton/decision.md)的 Gram 矩阵 $J_0$ 正定。$\mathcal J_*(E_0)>0$ 由[有限表微分下盖 (3)](../skeleton/infinitesimal.md)，也可只给第一对作最优匹配后补回其余站。这个选择使所有后续投影一开始即有两维。没有对角度已经很小的矩阵取无控制的逆。

令 $P=\operatorname{diag}(1,\lambda)$，$D$ 为两层常权体窗方差组成的正对角阵。各次复制所用的报告矩阵在逐次极限中满足
$$
       H_1=\delta P J_0 P,\qquad
                  H_{i+1}=(1+\delta)\mathcal G(H_i).
$$
使用的是和表版本，与[乘积稿 (2)](../skeleton/product.md)相同。由[矩阵展开 (5)](../skeleton/gram.md)，对 $h=\|H\|$ 充分小，
$$
         \|\mathcal G(H)\|\le h-c h^2,\qquad
                   \mathcal G(H)^{-1}\preceq H^{-1}+D .
$$
于是 $c_0\delta I\preceq H_i\preceq C_0\delta I$。上界用 $h-c h^2$ 在小区间递增直接归纳，下界对逆矩阵归纳。给定终深后可按[旧表迭代](../skeleton/gram-table.md)将实际矩阵选到仍满足同样比较，只略调常数。首步 $\delta$ 及末步一的强度比已经单独计入。

## 在临界比值附近的两种标记

写 $\mathfrak J_E(a,b)$ 为[一次复制稿 (1)](../skeleton/decision.md)的正齐次凹费用，$\mathfrak J_E(1,1)=\mathcal J_*(E)$。以下 $a,b\ge0$ 且 $a+b>0$。令
$$
       u=\lambda a,\qquad v=\rho b,\qquad x=(u-v)/(u+v),
                        \qquad \eta=\delta^{m-1}.
$$
固定有限高阶 $p$ 和任意预选整数 $L>m+1$。由[标记投影 (3)](../skeleton/projection.md)，对每次旧表 $E_1$ 复制到新表 $E_2$，存在两概率密度 $P_X,P_Y$，可依赖权 $a,b$，使
$$
 \begin{aligned}
    \mathfrak J_{E_2}(a,b)
          &\ge E\,\mathfrak J_{E_1}(aP_X,bP_Y)
                                      -(a+b) C_L\delta^L ,\\
    \|P_i-1\|_p &\le C\delta,\qquad
         \|P_X-P_Y\|_p\le C\delta(|x|+\eta).                       \tag{3}
 \end{aligned}
$$
期望在位置与白噪声的共同参考律下。第二行的常数可先只依赖 $m,p$ 及固定输入选取，再依 $L$ 缩小允许的 $\delta$。

具体地，先在投影中作足够多阶，使第一行的加性误差有上述任意预定次数。实际有限表与极限间的误差也可对全部费用权同时压至所需精度。对 $|x|\le1/2$，投影中的比值 $r=(b_{kR}/b_R)a/b$ 落在一个固定正紧区间，且 $|r-\rho|\le C(|x|+\eta)$，只须把网格单位误差取到 $O(\eta)$。由 (1)，投影中的前 $m-1$ 个差张量在 $r=\rho$ 为零。它们在该区间内为有界次数多项式，关于 $r$ 的一阶导数在所需张量范数有上盖。近对角平方可积及强收敛见[Gram 稿](../skeleton/gram.md)。有限格误差也可取到 $O(\eta)$。所以第 $h<m$ 项二阶以上固定幂范数至多为 $C\delta^h(|x|+\eta)$，第 $m$ 项起只需 $O(\delta^m)$。更高阶和裁负误差可先固定 $L$ 再由小 $\delta$ 吸收。$|x|>1/2$ 直接用两密度离一的上盖。这样得到 (3)。这里的投影始终以当前 $a,b$ 作法向选择，不能把 $x=0$ 的好估计在后续步骤直接重复。

## 只在宽度 $\eta$ 内磨平

设 $s=\eta/4$，定义
$$
    f_s(x)=
      \begin{cases}
         1-|x|, & |x|\ge s,\\
         1-s/2-x^2/(2s), & |x|<s ,
      \end{cases}
      \qquad
      V_\eta(a,b)=(u+v) f_s(x).
$$
它一次齐次、凹，并与 $\min(a,b)$ 一致可比。对 (3) 的两密度，有
$$
       E V_\eta(aP_X,bP_Y)
                     \ge (1-C\delta^{m+1}) V_\eta(a,b).             \tag{4}
$$
证明。记
$$
     W=\tfrac12[(1+x)P_X+(1-x)P_Y],\qquad
     x'=\frac{(1+x)P_X-(1-x)P_Y}{2W}.
$$
当 $W=0$ 可任取 $x'=x$。则 $EW=1$、$E W x'=x$，且
$$
                   W(x'-x)=\tfrac12(1-x^2)(P_X-P_Y).
$$
若 $|x|\le2s$，$f_s(x)\ge1/2$。在 $W\ge1/2$ 上由 (3) 得 $E[W(x'-x)^2{\bf1}_{W\ge1/2}]\le C\delta^2\eta^2$。补集概率 $O(\delta^p)$，平方项有界。取 $p\ge2m+4$，用 $f_s'$ 的 Lipschitz 常数 $1/s$，一次项平均抵消后只损 $C\delta^2\eta=C\delta^{m+1}$。

若 $x>2s$，用右侧直线 $1-x$。它仅在 $x'<s$ 才会产生损失，绝对损失乘 $W$ 后至多为 $W(1-x')=(1-x)P_Y$。除去 $W<1/2$ 外，该事件要求 $|P_X-P_Y|\ge c x$。由 (3) 及 $\eta\le2x$，其概率仍为 $O(\delta^p)$。Hölder 给相对损失 $O(\delta^{p-1})$。$x<-2s$ 时交换两侧。端点 $x=\pm1$ 费用为零。得证 (4)。

## 连续复制

先说明怎样把 (3) 第一行的 $C_L\delta^L$ 换成 $C e^{-c/\delta}$，同时保持第二行所需的固定 $p$ 界。保留标记投影稿中的原标记高斯密度，只将第 $2$ 至 $2m$ 阶按该稿 (5)–(7) 作共同校正，**所有更高阶仍用原来的项**。因此在裁负以前，费用只产生有限阶对称替换的 $o_R(1)$。对每个固定 $\delta$ 可将它取到小于 $e^{-c/\delta}$。未改的高阶项在固定 $L^p$ 下为 $O(\delta^{m+1})$。

记未裁负的改动后密度为 $p_i^*$。它的高斯常数项为一。原密度按[一次复制稿 (11) 的 Wick 计算](../skeleton/decision.md)以及零场标记的翻号对称性，在每个固定位置 $z$ 的第 $2h$ 阶混沌二范数至多为 $(C\delta)^h$，常数可对 $h$ 一致。具体地，标记矩由普通零场矩支配，$2h$ 槽的 Wick 配对至多 $C^h\sqrt{(2h)!}$ 项，每项的张量二范数用 $h$ 份二点平方积分支付，混沌范数中的 $\sqrt{(2h)!}$ 正好消去。前 $m$ 项的有限校正亦有同一形式，常数允许依赖 $m$，由该稿的逐位置 Wick 上盖及[标记投影 (7)](../skeleton/projection.md)。故由高斯超收缩，对 $r=c_2/\delta$，$c_2$ 固定充分小，有
$$
     \|p_i^*-1\|_{L^r(dz\,d\Gamma)}
              \le \sum_{h\ge1}(C_m(r-1)\delta)^h\le1/4 .
$$
负值集概率至多为 $4^{-r}$，在该集上的一次及任意预定固定 $p$ 次范数均为 $O(e^{-c/\delta})$，用 Hölder 并令 $r\ge2p$。取正部再归一化，只付同阶费用。这就给出所需误差。若仅用原 (3)，同一论证可保留任意固定 $B$ 下的 $j\delta^{m+1}\le B\log(1/\delta)$ 区间。

在两标初始表上 $\mathfrak J_{E_0}(a,b)\ge c V_\eta(a,b)$。把改进后的 (3) 与 (4) 合用，若旧下盖为 $c' V_\eta-e(a+b)$，新下盖即为
$$
           c'(1-C\delta^{m+1})V_\eta
                        -(e+C e^{-c/\delta})(a+b),
$$
因为 $E P_X=E P_Y=1$。在 $a=b=1$ 代入，得到 $c' e^{-C'j\delta^{m+1}}-C''(j+1)e^{-c/\delta}$。在 (2) 所述范围，先取 $C'c_1<c/2$，再让 $\delta$ 足够小，加性项可吸收。最后常权复制按[一次复制 (3)](../skeleton/decision.md)把这一数值传回真实体窗。具体地每张终表先有 $\mathcal J_*(E)>0$，故实际末半径可以取到误差小于任意预定的相对量。得到 (2)。

## 固定一串增幅，独立速度累积的二次费用可以发散

还有不需每个终深改变增幅的版本。取 $1/(m+1)<\nu\le1/2$ 及充分小的固定 $d>0$。首步强度比取 $d$，随后取
$$
         q_i=1+\delta_i,\qquad
                  \delta_i=d(1+i d^2)^{-\nu}\quad(i\ge1).
$$
则 $\sum_i\delta_i^{m+1}\le C_\nu d^{m-1}$，但 $\sum_i\delta_i^2=\infty$。每个终深都可在上述同一增幅规则下取实际半径，使
$$
 \boxed{\qquad
        \mathcal J_*(E)\ge c,\qquad J_f(E')/(M' b_{R'})\ge c .
 \qquad}                                                           \tag{5}
$$
仍只要求有限张表各自存在，没有把全部终深取在同一无限半径列上。

核对变化的三个位置。首先 $\delta_{i-1}/\delta_i=1+O(\delta_i^2)$，故矩阵上盖的归纳中，若 $\|H_i\|\le C_0\delta_i$，下一步上盖 $(1+\delta_i)(C_0\delta_i-c C_0^2\delta_i^2)$ 仍不超过 $C_0\delta_{i+1}$，只要 $C_0$ 充分大且 $d$ 充分小。逆矩阵用 $\delta_i$ 非增直接归纳。其次若 $\eta_i=\delta_i^{m-1}$，则
$$
        V_{\eta_{i-1}}\ge
                 (1-C(\eta_{i-1}-\eta_i))V_{\eta_i}.
$$
差异只在 $|x|<\eta_{i-1}/4$ 的区间，那里 $f_s$ 对 $s$ 的导数有界，函数值有统一下盖。故额外相对损失的和至多 $C d^{m-1}$。最后 $L\ge m+2$ 时加性损失和为 $O_L(d^{L-2})$。先固定 $L$ 再取 $d$ 充分小即可得 (5)。该规则的行和比例 $\alpha_i=T_i/\sum_{r\le i}T_r$ 与 $\delta_i$ 渐近相同，因 $\delta_{i-1}/\delta_i=1+o(\delta_i)$。故[单层 Fisher 积分](../skeleton/fisher.md)中的二次项在此增幅上发散。其几何平均下盖随之变小，(5) 给出了不同的联合控制。

(1) 是真实磁荷张量的同一比例匹配条件。若两点核已经不同，通常不能在所需大立方上使用它，本页未据此断言一般固定倍率具有正下盖。
