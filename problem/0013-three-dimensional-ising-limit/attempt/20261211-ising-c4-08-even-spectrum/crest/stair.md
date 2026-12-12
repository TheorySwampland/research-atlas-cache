# 紧应力真空波的扩盒有界展开

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。用[单侧频率及局域态 (1)–(6)](shore.md)、[非对称截断 (1)–(5)](ramp.md) 及其上游。在一枚实际磁切线的物理局域网工作，不要求该网自身有伸缩协变性。

## 结论与限制

固定一段纵向开区间 $I$ 和紧含于其中的闭区间 $I_0$，两者有界。取
$$
     w=B\Omega,\qquad B=T_{\alpha\beta}(F),
$$
其中 $F$ 支在 $|u|\le1,\ v\in I_0,\ |y|\le2$，法向和纵向为固定 Gevrey $d$ 阶紧窗，$d>1$，横向为任一光滑紧窗，一次范数至多一。允许有限和以及固定阶横向分布导数。所用常数可对共同紧支和共同 Gevrey 常数的窗一致。记 $\mathcal N(Q,I)$ 为开盒
$$
                |u|<4Q,\qquad v\in I,\qquad |y|<4\sqrt Q
$$
内各紧含小菱形的局域代数生成的 von Neumann 代数。

给定任意 $0<p<1/9$，有充分大的固定正整数 $m,J$，置
$$
               Q_0=1,\qquad Q_j=\prod_{i=1}^j(J+i)^m
                                      \quad(j\ge1).
$$
存在局域有界算子 $C_j\in\mathcal N(Q_j,I)$ 满足
$$
 \boxed{\quad
            w=\sum_{j\ge1} C_j\Omega,\qquad
                     \sum_{j\ge1} Q_j^p\|C_j\|\le C_p .
       \quad}                                                       \tag{1}
$$
横纵法三坐标中只在法向完全扩展，横向增长为法向的平方根，纵向始终留在 $I$。$I$ 可以取在正半轴或负半轴。本式只给单侧展开。若同一份真空波先后在两侧展开，两份和相同不蕴含各级真空向量也相同。

## 起始图及尺度

时间能量 $D=(a+b)/\sqrt2$。由 [08 点型 (4)](../operator.md#正间隙上的型) 在通常单位能带上分部，如 [03 高矩稿 (11)](../../20261211-ising-c4-03-even-channel/segment/gevrey.md#高矩中共享能带损失)，
$$
 \begin{split}
      &\|B(1+D)^{-l}\|+\|B^\dagger(1+D)^{-l}\|\le C,\\
      &\|\mathbf1_{\{D>t\}}B\Omega\|+
       \|\mathbf1_{\{D>t\}}B^\dagger\Omega\|+
       \|\mathbf1_{\{D>t\}}B^\dagger B\Omega\|
                                  \le C\exp(-c t^{1/d}) .
 \end{split}                                                        \tag{2}
$$
这里 $l$ 充分大且固定。横向导数用横动量交换子移到两腿，因 $|k|\le D$，只多固定幂。两个因子的真空尾可在中间插入时间能带，两次带差至少一次不小于总带差的一半。各固定阶图也有此类上盖。先用固定标量把 $\|w\|\le1$，末尾再乘回。

选 $p<p_0<1/9$。下文
$$
          N_j=J+j,\qquad e_0=1,\qquad
              e_j=(Q_{j+1}/Q_1)^{-p_0}\quad(j\ge1).
$$
所以 $e_{j-1}/e_j=N_{j+1}^{mp_0}$。固定 $b_0>10(d+2)$ 为整数，之后才取 $m$ 足够大，再取 $J$ 大。用下列正端、余量、负端及磨光宽度
$$
       B_j=N_j^{b_0+2},\qquad H_j=N_j^{b_0},\qquad
       A_j=10 B_j N_{j+1}^{mp_0},\qquad \delta_j=N_j^{-2} .
                                                                    \tag{3}
$$
其中 $A_j,B_j$ 是频率端点，不作算子。第 $j$ 步先用开盒
$$
       |u|<3Q_j,\qquad v\in I_j,\qquad |y|<3\sqrt{Q_j} .
$$
$I_j$ 从 $I_0$ 起逐次向外扩张，先留一份固定余量，再在每步两端留出 $4\delta_j$，使下一步严格包含上一步磨光后的纵向支撑。$J$ 增大即可始终紧含于 $I$。因此对于所有旧步 $i<j$ 的支撑，法向位移 $|s|\le Q_j/4$ 后仍在该开盒内。记该步开盒生成的代数为 $\mathcal M_j$。

## 归纳中的列

在有限直和内作列运算。初始残量 $\eta_0=B\Omega$。若 $\|\eta_{j-1}\|<e_{j-1}$，则在进入第 $j$ 步前追加一槽
$$
          \sqrt{e_{j-1}^2-\|\eta_{j-1}\|^2}\ \Omega .
$$
记补后列为 $\xi_{j-1}$。这个补槽只校准总范数，居中后的态差不变。各旧列在新槽均补零。目标是在第 $j$ 步产生局域有界列 $V_j$，令
$$
               \eta_j=\xi_{j-1}-V_j\Omega ,
$$
使
$$
 \begin{split}
        \|V_j\|&\le C_m(1+\log N_j)^2 e_{j-1},&
             \|\eta_j\|&\le e_j,\\
       \|(V_j^*V_j-e_{j-1}^2)\Omega\|
             &\le C_m(1+\log N_j)^2 e_{j-1} e_j .
 \end{split}                                                        \tag{4}
$$
还要求 $V_j$ 为[非对称截断稿](ramp.md)用 (3) 参数所得的列，故有该稿 (4) 的双向频率转移逼近以及各固定阶平移图上盖。各列的第一槽将给出 (1)。

把 $\eta_i=Y_i\Omega$ 写成局域列的真空向量，其中 $Y_i$ 由最初的 $B$、补入的常数槽和 $-V_l,\ l\le i$ 相加得到。对 $i\ge1$ 定义标量局域词
$$
           Z_i=V_i^* Y_i,\qquad
           W_i=V_i^*V_i-e_{i-1}^2,\qquad
                      Z_0=B^\dagger B .
$$
对自伴 $P$ 取
$$
  \mathcal D(\eta;P)=\langle\eta,P\eta\rangle-
                        \|\eta\|^2\langle\Omega,P\Omega\rangle,
       \qquad [Z]_0=Z-\langle\Omega,Z\Omega\rangle.
$$
当 $P\in\mathcal M_j'$ 且 $i<j$ 时，$P$ 与 $V_i$ 逐槽交换。由 $\xi_{i-1}=\eta_i+V_i\Omega$，得到
$$
 \begin{split}
    \mathcal D(\xi_{j-1};P)
       ={}&\langle[Z_0]_0\Omega,P\Omega\rangle\\
         &-\sum_{i=1}^{j-1}\Big(
           2\Re\langle[Z_i]_0\Omega,P\Omega\rangle+
                     \langle[W_i]_0\Omega,P\Omega\rangle\Big).
 \end{split}                                                        \tag{5}
$$
初项用 $B$ 与 $P$ 的强对易及 (2)。$Z_i$ 一定取 $V_i^*Y_i$ 的方向，由 (4) 可用
$$
       \|[Z_i]_0\Omega\|+\|[W_i]_0\Omega\|
           \le C_m(1+\log N_i)^2 e_{i-1} e_i .                      \tag{6}
$$
反向的 $Y_i^\dagger V_i\Omega$ 只需粗图上盖。补槽保证 $e_{i-1}$ 真是本次使用的列范数，无须假定实际误差有同阶的下界。

## 图与频率余项

下面各式均是归纳假设的后果，只使用 $i<j$ 的列。取 $R=Q_j$，固定足够大的 $N$，例如 $N=10$。对 $Z_i,W_i$ 及形式伴随的真空向量，一阶时间图范数至多 $R^M$，某个固定 $M$。确实按 (3) 的频率窗上盖及[非对称截断的平移磨光](ramp.md#局域磨光与真空的高端)，每份 $V_l$ 及伴随的任意预定有限个平移交换子均只花 $C_m N_l^{C_m}$。应力一项用 (2) 以及相同的高阶平移图版本。所有列只含 $j+1$ 个以下的槽，$(J+i)^{C_m}$ 和固定次数的 $j$ 幂均可被 $R^M$ 控制。初项同理。与远平移的乘积式只须用从属性移过 $P$，形式伴随在真空上的读数由共同平移光滑域给出。

两类高端上盖如下。固定 $K_0=10(d+2)$，必要时向上取整。取
$$
            C_{i,j}=C_m N_j^{K_0}+4 A_i\quad(1\le i<j),
                   \qquad C_{0,j}=C_m N_j^{K_0}.
$$
则
$$
 \begin{aligned}
    \|\mathbf1_{\{b>C_{i,j}\}} Z_i\Omega\|+
    \|\mathbf1_{\{b>C_{i,j}\}} W_i\Omega\|&\le C_m R^{-N},\\
         \|(1-E_{B_j-H_j})\xi_{j-1}\|&\le C_m R^{-N}.
 \end{aligned}                                                       \tag{7}
$$
首行 $i=0$ 略去 $W_0$。核算时，对全部 $V_l,\ l<j$ 用非对称截断稿 (4)，取频率放大量 $D_1=C_m N_j^{K_0}$。误差不超过
$$
             C_m(1+\log N_j)^2\exp(-c\sqrt{\delta_l D_1}) .
$$
由 $\delta_l\ge N_j^{-2}$、$\log R\le m N_j\log N_j$，可小于 $R^{-N-3}$。对 $B\Omega$ 也可在 $E_{D_1}$ 外付同样误差，由 (2)。于是 $V_l\Omega$ 只需正端 $B_l+D_1$，在 $Y_i\Omega$ 上再作用 $V_i^*$，正端至多 $B_i+2A_i+2D_1$。增大 $C_m$ 得 (7) 首行。次行用
$$
        B_j-H_j \ge B_{j-1}+C_m N_j^{K_0}
$$
于 $j>1$，因为 $b_0\ge K_0$ 且 $B_j-B_{j-1}$ 的阶为 $N_j^{b_0+1}$。$j=1$ 只用 (2)。频率辅助截断对列范数的误差均可求和，未要求它们自身局域。

## 远端配对与迭代闭合

对 $\|P\Omega\|$ 留作因子。在 (5) 每项应用[单侧配对 (3)](shore.md#与远处自伴元的配对)，取 $q=Q_i,\ H=C_{i,j}, R=Q_j$。上盖 $u_0$ 用 (6)，初项取固定常数。因为 $i<j$，这些上盖均不小于 $R^{-M}$，可事先增大 $M$。于是
$$
     |\mathcal D(\xi_{j-1};P)|\le\rho_j\|P\Omega\|,
$$
其中可取
$$
 \rho_j=C_m N_j^{C_2}
      \left[
        \sum_{i=0}^{j-1}
        \left(\frac{Q_i}{Q_j}\right)^{1/4}
                        N_j^{mp_0/4} e_{i-1} e_i + R^{-N}
      \right],\qquad e_{-1}=1 .                                     \tag{8}
$$
$C_2$ 可仅依赖 $d,b_0$，独立于 $m$。确实 $(1+\log R)^5\le C_m N_j^{10}$，(7) 中 $H^{1/4}\le C_m N_j^{mp_0/4+(b_0+K_0+3)/4}$，(6) 的额外因子也只是一份固定对数幂。式 (8) 的 $R^{-N}$ 可在 (7) 和单侧配对中先多选两阶以付求和。

以 $Q_i^{1/4}e_{i-1}e_i$ 为和项。对于 $i\ge2$，前一项除以当前项是
$$
      N_i^{-m/4} N_i^{mp_0}N_{i+1}^{mp_0}.
$$
$i=1$ 时少掉 $N_i^{mp_0}$。因 $2p_0<1/4$，增大 $J$ 后可按几何和只取末项的两倍。从而除以 $e_{j-1}e_j$ 得
$$
     \frac{\rho_j}{e_{j-1}e_j}
      \le C_m N_j^{C_2+m(-1/4+p_0/4+2p_0)}
                     +C_m N_j^{C_2}R^{-N+2p_0}
      \le \tfrac18 .                                                 \tag{9}
$$
最后一步先利用 $9p_0<1$ 取 $m$ 充分大，再取 $J$ 充分大。对 $j=1$，分子没有旧列，只用初始项，仍有该界。

现在[局域列逼近 (5)](shore.md#以局域有界列逼近一枚向量)用于 $\mathcal M_j,\xi_{j-1}$ 给出原始列。用[非对称截断 (1)–(4)](ramp.md)的第二版，取 $e=e_{j-1}, f=e_j,\ T=B_j-H_j$，其余正是 (3)。$(1-E_T)\xi_{j-1}$ 由 (7) 控制，$A_j\ge T e/f$。$\delta_j H_j=N_j^{b_0-2}$，故 (2) 的指数条件对全部步骤成立。频率比的对数为 $O_m(1+\log N_j)$。遂有 (4)，并保留所需的频率逼近与开盒余量。归纳完毕。

取每一列 $V_j$ 的第一槽为 $C_j$。$\|\eta_j\|\le e_j\to0$，给出真空和式。由 $e_{j-1}=Q_1^{p_0}Q_j^{-p_0}$，
$$
       \sum_{j\ge1} Q_j^p(1+\log N_j)^2 e_{j-1}<\infty .
$$
这证明 (1)。若列随中心标签变化，(1) 可先在每枚实际切线上作为存在结论，最终只读上盖时不需选取可测的逼近算子。

**范围。** 扩大区域的代数随 $j$ 改变。结论没有将原紧局域的无界应力本身改成同一紧盒内的有界算子。
