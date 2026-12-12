# 普通二点行和下的正源与反向三次

本稿沿用 t13s [极值稿](../../20261211-tangent-uniqueness/defect/extremum.md)、[稀疏稿](../../20261211-tangent-uniqueness/defect/sparse.md)与[远端稿](../../20261211-tangent-uniqueness/transport/charge.md)的候选输入。总结两个级别。用普通二点行和而不除任何发散函数，正下确界已经给出**所有非负源**的单侧比较。多要求一个近极值速率时，正反两侧的三次系数相等，结合首次退出即给 C。原格上的正下界与速率均待证。

## 原格假设

固定正整数 $m,n$，把两份自旋都按正号记，$T_i$ 同时在两层平移 $mi,ni$。取一枚有限、奇、分别递增且两枚磁荷皆正的读数 $V$。写 $Z_i=T_i V$。用 $g_d^2=G(\lfloor d\rfloor e_1)$，$g_0=1$，在有限指标集 $S$ 上要求
$$
             e(S)=\max_{i\in S}\sum_{j\in S\setminus\{i\}}
                          g_{|i-j|_\infty}^2 <\epsilon             \tag{1}
$$
其中 $\epsilon>0$ 固定。记 $W=F((Z_i)_{i\in S})$，$F$ 奇、递增，按第二层原格磁荷 $\beta(W)=1$ 归一。写 $r(W)=\alpha(W)$ 为第一层原格磁荷，$\rho=\inf_W r(W)$。取下确界时允许所有满足 (1) 的 $S$。若 $W$ 有不止一种支撑表示，下述条件只需使用所选的表示。

假设 $\rho>0$。沿任意 $R\to\infty$ 的子列设
$$
          X_{mR}\Rightarrow X,\quad Y_{nR}\Rightarrow Y,\quad
          u_{nR}/u_{mR}\to a,\qquad c=\rho a .
$$
这里 $X,Y$ 为独立的标准方差体切线。则
$$
                \boxed{\quad L_{cX}(f)\ge L_Y(f),\qquad f\ge0 .\quad} \tag{2}
$$
若再存在 $W_j$ 满足
$$
           \boxed{\quad (r(W_j)-\rho)
                  \left(1+
                 \frac{|S_j|\operatorname{Var}(W_j)}
                      {\epsilon-e(S_j)}\right)\longrightarrow0 ,
                      \quad}                                       \tag{3}
$$
则
$$
                    c=1,\qquad K_X=K_Y .                           \tag{4}
$$
这里 $f$ 为任意光滑紧支体窗，$L$ 是远端归一倾斜磁荷，$K$ 是二点核。若原读数未归一，(3) 中的方差除以 $\beta(W_j)^2$，$r$ 用两枚原格磁荷的比。若下确界取到，(3) 自动成立。

## 普通行和下的一次复制

固定 $W$，记 $r=r(W)$。先取 $\int f=1$，在宽度 $R$ 取中心概率 $a_i$ 为 $f$ 的格胞积分，$a_i\le C_f R^{-3}$。记
$$
         \bar W_R=\sum_i a_i T_i W,\qquad
         B_R=u_{nR}\bar W_R .
$$
按[极值稿 (3)](../../20261211-tangent-uniqueness/defect/extremum.md)，$B_R$ 在二阶范数下可换为 $r(u_{nR}/u_{mR}) X_{mR}(f)+Y_{nR}(f)$。此外 $B_R$ 有任意固定指数的一致指数矩。事实上 $W$ 在两层一共只读有限枚自旋，对一枚足够大的正线性式 $H$，$H-W$ 也递增且均值为零。对各自的平滑先乘同一非负常数，再用 FKG 及 Jensen，
$$
                   E e^{t B_R}\le E e^{t u_{nR}\bar H_R}\quad(t\ge0).
$$
翻号给负参数。右边由固定平移窗的二点行和及 Wick 一致有界。

设 $\delta=\epsilon-e(S)>0$，取
$$
                 N=\left\lceil \lambda/g_R^2\right\rceil,\qquad
                 \lambda=\frac{\delta}{C_f' |S|} .
$$
$C_f'$ 选为充分大的固定数。独立抽中心 $I_1,\ldots,I_N$，与场独立。令
$$
          Q_R=\frac{u_{nR}}N\sum_{\nu=1}^N T_{I_\nu}W,\qquad
          S^*=\bigcup_\nu(I_\nu+S).
$$
有
$$
                  \Pr_I\{e(S^*)\ge\epsilon\}=o_R(1).                \tag{5}
$$
这里不可将[稀疏稿 (3)](../../20261211-tangent-uniqueness/defect/sparse.md)中的小量直接改为同阶量再用二阶并集界。改取 $2<p\le3$ 满足 $2b_*p<3$，其中 $b_*<3/4$ 是滑动磁幂上端。给定一个中心，跨副本任意两个指标的权 $g_d^2$ 的 $q$ 阶矩至多 $C_f g_R^{2q}$，$q=1,2,p$。按距离二幂壳求和即可，碰撞权取一。常数不依赖已给中心及指标偏移，距离大于 $R$ 时用 $C g_R^2$。

给定中心及一行，跨副本行和条件均值至多 $(N-1)C_f |S|g_R^2\le\delta/2$。减均值后的 $p$ 阶矩至多 $C_{f,p,S} N^{p/2}g_R^{2p}$。确实可用独立副本对称化，再按条件独立符号取矩，以二次和的 $p/2$ 次幂上界，最后用凸性估计该幂。对 $N|S|$ 行作并集界即得 $O_{f,p,S,\delta}(g_R^{p-2})=o_R(1)$。行和按带重数的所有指标估计，即便有重合也上盖并集行和。这证 (5)。

## 抽样的指数因子

再取子列令 $u_{nR}^2/N\to v$，则 $v\le C_{n,f}|S|/\delta$。对任意固定复数 $z$，
$$
          E_I e^{z Q_R}
              =e^{z B_R}\exp\!\left(\tfrac12 z^2 \sigma^2\right)
                                     +o_{L^1}(1),\qquad
                \sigma^2=v\,\operatorname{Var}(W).                 \tag{6}
$$
事实上给定场，抽样为有放回独立抽样，先提取 $e^{z B_R}$。其余因子的对数在零点的分支上等于
$$
        \frac{z^2 u_{nR}^2}{2N}
             \left(\sum_i a_i (T_iW)^2-\bar W_R^2\right)
                          +O_{z,W}(u_{nR}^3/N^2).
$$
括号有界且依概率趋向 $\operatorname{Var}(W)$，由固定局部读数的混合及 $\bar W_R\to0$ 得出。余项趋零，前面的指数有一致二阶矩，故 (6) 成立。该计算也给 $E E_I |e^{zQ_R}|^2$ 一致有界，另有 $E E_I Q_R^2=O(1)$。由 (5)，在 (6) 或 $E_I Q_R=B_R$ 中只保留合规支撑的抽样，所改均为一阶范数小量。

在每个合规抽样中，对 $J(Q_R)$ 都有 $\alpha\ge\rho\beta$，只要 $J$ 递增。可取奇部，因为两磁荷都杀掉偶部。每个固定 $R$ 只用有限表。先按中心平均，再除以 $u_{mR}$。远端稿 (3) 的一阶范数上盖允许用上述小量代换，$B_R$ 的指数可按其二次逼近及一致指数矩传到 $B=ra X(f)+Y(f)$。定义
$$
         \Gamma(H)=\mathcal L_X E_Y H-c\mathcal L_Y E_X H .
$$
对 $J(x)=e^{t x}$，$t>0$，由 (6) 消掉共同正因子，得到
$$
                       \Gamma(e^{tB})\ge0 .
$$
令 $r\downarrow\rho$，没有要求 $\sigma^2$ 在此过程中有界。除以共同指数期望并用 $L_{cX}(tf)=c^{-1} L_X(ctf)$，即得 (2)。

## 反向三次只需一次方差代价

取 $J(x)=x\pm t^{-1}\sin(tx)$，$t>0$，两者都递增。由 (6) 和 $\Gamma(B)=a(r-\rho)$，
$$
     \boxed{\qquad |\Gamma(\sin(t B))|
                    \le t a(r-\rho)e^{t^2\sigma^2/2} .\qquad}       \tag{7}
$$
这一步保留了近极值的偏差，不能像实指数那样直接消去噪声量。

对 (3) 的序列记 $\eta_j=r(W_j)-\rho$。每个 $j$ 分别先送 $R\to\infty$，必要时沿原切线列再取子列，则 $\eta_j(1+\sigma_j^2)\to0$。取 $t_j\to0$ 使 $t_j^2\sigma_j^2\le1$ 且 $\eta_j/t_j^2\to0$，例如 $\eta_j>0$ 时取 $t_j^2=\sqrt{\eta_j/(1+\sigma_j^2)}$ 并忽略有限个初项。$\eta_j=0$ 时直接在 (7) 中送 $t\to0$。由一致五阶矩和远端一阶范数上盖，(7) 在减去线性项后除以 $t_j^3$，即给
$$
               \Gamma\big((cX(f)+Y(f))^3\big)=0 .
$$
除以两层指数期望的形式级数，其一次项本已相等，故 $D^3L_{cX}(0)=D^3L_Y(0)$，先在非负同窗上得出，再极化到任意窗。对[远端稿 (5)](../../20261211-tangent-uniqueness/transport/charge.md)取一次源系数，得
$$
 \lim_{h\downarrow0}\int b(x) D^3L_U(0)
                 [f,\phi_{h,x},\phi_{h,x}]\,dx
                    = -2 E[U(b)U(f)] .
$$
这也可在其证明中把指数换成一次项，用中心短平方的二阶自平均直接得到，无需交换解析极限。故 $cX,Y$ 二点相同。由标准方差窗在两条原切线上都为一，得 (4)。

## 两个倍率与全部结论

取 $(m,n)=(1,2),(1,3)$ 分别假设 $\rho>0$ 及 (3)，可各选不同的 $V,\epsilon$。则每条实际切线 $X$ 及 $k=2,3$ 满足
$$
                            L_X(f)\ge L_{D_k X}(f)
                                 \qquad(f\ge0).                     \tag{8}
$$
这里 $D_k$ 为体窗归一的尺度变换。由同一条原格子列的换元，$Y=D_k X$，故 (8) 由 (2)、(4) 得到。只需 (8) 即足以应用[首次退出](../hinge/exit.md)。

具体地，取能分离切线的可数非负光滑体窗 $f_j$，由远端恢复及紧度可选。置
$$
 H(X)=-\sum_{j\ge1}2^{-j}\arctan L_X(f_j),\qquad
 d_0(X)=\sum_{k=2,3}\int_0^{\log k} H(D_{e^t}X)\,dt .
$$
二者在切线集上连续。沿对数尺度求导，
$$
 \frac{d}{du}d_0(D_{e^u}X)
      =\sum_{k=2,3}\left(H(D_{ke^u}X)-H(D_{e^u}X)\right)\ge0 .
$$
等号迫使两倍率都逐窗取等，即该律在两倍率下都固定。由不可公度性及连续性，这恰为全尺度固定点。于是任何非固定轨道的 $d_0$ 严格递增，且两端各有极限。端点聚点的整条轨道上 $d_0$ 必为对应极限，故聚点都固定，且负端的值严格小于正端。用[首次退出 (1)](../hinge/exit.md)的候选结论，得 C 的全正格距弱收敛和全部混合矩收敛，任意正归一的非零弱切线只差正常数。

本稿未证明 (3) 对实际模型成立。单凭从定义取 $r(W_j)\downarrow\rho$，不能保证它乘上归一方差、支撑大小及行和余量的倒数以后仍趋零。若允许[稀疏稿](../../20261211-tangent-uniqueness/defect/sparse.md)的行和除以发散函数，固定 $W$ 时本稿的 $\lambda$ 可取任意大，(7) 的障碍正好消失。
