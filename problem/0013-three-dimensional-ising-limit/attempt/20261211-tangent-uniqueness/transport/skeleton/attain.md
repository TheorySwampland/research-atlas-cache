# 逐次选表时的一维主值可以达到

使用[主值下盖 (1)–(7)](principal.md)、[连续读数的起始表](switch.md)、[有限空间胞的驻点更新](saddle.md)、[一次磁荷校准](curve.md)及其上游候选输入。本篇为条件数学推导，未形式化。它确定了一类**可逐次选择的试验**的指数常数。没有由此得到三维精确临界单位最近邻零场无限自由 Ising 的 Comparator C。

## 结论

固定正整数倍率 $k$ 和共同聚点列
$$
     (X_R,X_{kR})\Rightarrow(X,Y),\qquad b_{kR}/b_R\to\lambda>0.
$$
两份原格独立实现。固定足够大测量立方，假定拉回单位立方后的两张负三次磁荷张量 $T_X,T_Y$ 不成比例。取各自常窗平均方差 $d_X,d_Y$，写
$$
 \begin{split}
        v(s)&=\frac1{18}
           \left\|\frac{T_X-e^{2s}T_Y}{d_X+e^{2s}d_Y}\right\|_2^2,\\
    \Lambda(v)&=\inf_{0\ne u\in C_c^\infty(\mathbb R)}
               \frac{\int_\mathbb R(u'^2+u^2/4)\,ds}
                              {2\int_\mathbb R u^2/v\,ds}.
 \end{split}
$$
于是 $v$ 有统一正下界，$\Lambda(v)>0$。

从单对真站起，按[原格规则中心](score.md)作一次强度比 $\delta$ 的复制，再作 $j$ 次强度比 $1+\delta$ 的复制得 $E$，最后作一次强度比一的复制得 $E'$。给任意预先指定的 $C_0>0$，有一列 $\delta\downarrow0$、$j\to\infty$，满足 $j\delta^2\to\infty,\ j\delta^2\le C_0\log(1/\delta)$，可以选择每个终深的真实原格半径，得到
$$
 \boxed{\quad
       \frac{-\log\mathcal J_*(E)}{j\delta^2}\longrightarrow\Lambda(v),
      \qquad
       \frac{-\log[J_f(E')/(M' b_{R'})]}{j\delta^2}
                                      \longrightarrow\Lambda(v).
 \quad}                                                            \tag{1}
$$
$J_f$ 为[固定非零正体窗的真实原站同翻](decision.md)，该窗与测量立方相距严格正，$M',R'$ 为最后一次复制后的标数与粗格尺度，$\mathcal J_*$ 用[一次远端微分流](infinitesimal.md)的定义。两种费用的最优者可能不同。(1) 不要求两边在同一对底层样本上取到。所有半径可要求相对旧表增长任意快。这里用一列可选择的 $j,\delta$，并未声称任意联合极限或不重新选择早期半径时都有同一值。

## 在固定时间内安排两种磁荷

取任意小的 $\varepsilon_0\in(0,1/2)$，大数 $T>2$，令 $s_0=\log\lambda$。先选足够大的 $L_0>|s_0|+1$，使
$$
               e^{-L_0/2}\le e^{-(\Lambda(v)+1)T}.
$$
以 $I=[-L_0-3,L_0+3]$ 为参数范围，按[一步校准 (2)](curve.md)取紧支于其内部的 $w$，在 $|s|\le L_0$ 满足 $(1-\varepsilon_0)v\le w\le v$，在整条轴上有光滑有界平方根。按[初始标签 (4)](switch.md)取 $\alpha(0,s),\beta(0,s)$，在整条实轴上为光滑概率右尾，且对每个 $s$
$$
                       \lambda\beta_s=e^s\alpha_s .
$$
负导数在 $I$ 上有固定正下界。下标 $s,t$ 表偏导数。

考虑时间 $0\le t\le T$ 上的两条演化，
$$
       \alpha_t=\tfrac12[(w\alpha_s)_s+w\alpha_s],\qquad
       \beta_t=\tfrac12[(w\beta_s)_s-w\beta_s].                     \tag{2}
$$
这里所有常数可先依赖 $T,L_0,\varepsilon_0$。所需光滑解可用生成元 $\frac12 w\partial_s^2+\frac12(w'\pm w)\partial_s$ 的一维扩散给出。为说明退化区间的正则性，写 $b=(w'\pm w)/2$，$\sigma=\sqrt w$ 取上述光滑平方根，求
$$
               dS_t=b(S_t)\,dt+\sigma(S_t)\,dW_t,\quad S_0=s.
$$
系数全局 Lipschitz、各阶导数有界。按迭代解的平方差估计有唯一连续强解。对同一噪声取初值差商，极限的一阶导数满足
$$
         dJ_t=b'(S_t)J_t\,dt+\sigma'(S_t)J_t\,dW_t,\qquad J_0=1 .
$$
这是一枚指数，严格正，有限时间的正负任意固定幂有一致期望上盖。具体地，两个起点的差商本身满足同型线性方程，将 $b',\sigma'$ 换成两轨间的平均导数即可。它们在初值差趋零时于各有限幂下趋于上述 $J$，由有界导数、指数鞅及解的连续依赖给出。重复差商时，每个更高导数满足同样的线性方程加有限个低阶导数乘积的非齐次项，用偶次幂 Itô 公式、Hölder 和 Gronwall 逐阶得固定高矩上盖及差商收敛。故作用在初始光滑右尾上的期望具有所需的有界空间导数，按半群小时间增量的 Itô 公式即满足 (2)，再由方程得各所需时间导数。相同公式反向作用于任意有界光滑解给唯一性。$\sigma=0$ 的区间不需椭圆性。

由 $J_t>0$，初始右尾沿演化保持非增。在 $I$ 内的起点不会离开 $I$，因为端点邻域中两系数为零，路径连续且停住。故负导数在有限时间内于 $I$ 保持固定正下盖。区间外两右尾不动。又若设 $f=-\alpha_s$，则
$$
              f_t=\tfrac12[(wf)_{ss}+(wf)_s].
$$
直接求导可见 $e^s f/\lambda$ 满足第二种密度方程，即将上式一阶导数前改为负号。它的总质量不随时间变，这是紧支的 $w$ 与两次分部积分。向右积分后以唯一性识别即得 $\lambda\beta_s=e^s\alpha_s$ 在整个演化保持。以上核验给[一步校准 (1)–(3)](curve.md)的全部确定性曲线条件。

## 估计目标费用

令
$$
            a(s)=e^{s/2}/\sqrt\lambda,\qquad
            b(s)=\sqrt\lambda\,e^{-s/2},\qquad
        U(t,s)=a(s)\alpha(t,s)+b(s)(1-\beta(t,s)).
$$
由导数比例 $a\alpha_s=b\beta_s$，有
$$
       U_{ss}-U/4=a\alpha_s,\qquad
             U_t=\tfrac12 w(s)\big(U_{ss}-U/4\big)\le0 .          \tag{3}
$$
实际上 $0\le U\le 2\min(a,b)$。当 $s\ge s_0$，由两密度关系在 $[s,\infty)$ 上积分，$\alpha\le\lambda e^{-s}\beta$；另一边在 $(-\infty,s]$ 上积分即可。这个界与起始表及 $L_0$ 无关。

在 $[-L_0,L_0]$ 上取 $H=(U-C_\lambda e^{-L_0/2})_+$，常数使两个端点值为零。由 (3) 和一次分部积分，
$$
       \partial_t\int \frac{H^2}{w}\,ds
               \le-\int (H_s^2+H^2/4)\,ds
               \le-2(1-\varepsilon_0)\Lambda(v)
                                       \int \frac{H^2}{w}\,ds .     \tag{4}
$$
后一步由 $H$ 的零延拓和 $\Lambda$ 的定义，用光滑核逼近即可。正部可按 Lipschitz 链式法则或光滑逼近处理。初始右端积分由 $v$ 的下盖及 $2\min(a,b)$ 控制，对 $T,L_0$ 一致。零延拓函数满足 $H(t,s)^2\le\int(H_s^2+H^2/4)$，由在 $s$ 两侧配方。把 (4) 从 $T-1$ 积至 $T$，用 $H$ 关于时间非增，得到
$$
       U(T,s_0)\le
        C_\lambda e^{-L_0/2}
           + C_{X,Y,\lambda}\,e^{-(1-\varepsilon_0)\Lambda(v)(T-1)} .
                                                                    \tag{5}
$$
这里不需要全实轴上有本征函数，也没有要求在远端退化处穿越。

## 将演化实现为真实原格费用上盖

按[起始表](switch.md)作初始弱复制，然后至多 $C\delta^{-2}+C_{T,\varepsilon_0}\delta^{-1}$ 次 $1+\delta$ 复制，得到初始曲线及[一步校准稿](curve.md)所需的 $H$ 和 $M$。第一项常数与 $T,L_0,\varepsilon_0$ 无关，来自整数标签的起始游走，第二项为常权校准，可对固定 $T,\varepsilon_0$ 重新选择。初始的二阶导数方差上盖可先纳入 $M$ 所要求的下限。

作 $n=\lfloor T/\delta^2\rfloor$ 次新的 $1+\delta$ 复制。记
$$
                t_l=l\delta^2,\qquad r_l=(1-\delta^{5/2})^l .
$$
在第 $l$ 步之前使用曲线
$$
         \tfrac12+r_l(\alpha(t_l,\cdot)-\tfrac12),
             \qquad
         \tfrac12+r_l(\beta(t_l,\cdot)-\tfrac12).
$$
初始为 $l=0$。在[校准稿 (3)](curve.md)中取下一时刻 $t_{l+1}$ 的两条右尾以同一个 $r_l$ 变换。由方程 (2) 和固定有限时间的光滑性，误差至多 $C_{T,\varepsilon_0}\delta^4$。校准稿 (4) 使新读数恰为按 $r_{l+1}$ 的两条曲线，保持比例和所需协方差条件。$1-r_n\le T\sqrt\delta$，故全部确定性曲线的界可按 $r_l\in[1/2,1]$ 一致预选。步骤虽多，均使用同一组常数，下一步只需要已保持的光滑界、两枚固定辅助读数和已规定的方差条件。

取最终 $s=s_0$ 的一个读数，先平均所有私有随机数。由[参数读数 (1)](switch.md)，其真实磁荷可沿原格逐次实现至任意精度，因而
$$
            \mathcal J_*(E)\le U(T,s_0)+o_{\delta\downarrow0}(1)
                             \qquad(T,\varepsilon_0\text{ 固定}).  \tag{6}
$$
这里 $a(s_0)=b(s_0)=1$。可在作[主值下盖 (2)](principal.md)全部选表要求的同时实现 (6)。两边都只需固定终深后，按有限组迭代极限与给定误差取任意充分大的各步半径。末次 $q=1$ 再用[一次复制 (3)](decision.md)。

先取 $T\to\infty$ 和 $\varepsilon_0\to0$ 两个预选数列。对每个固定成员取足够小的 $\delta$，使 (6) 误差低于 $e^{-(\Lambda(v)+1)T}$，且
$$
          T-o(1)\le j\delta^2\le T+C+o(1)
                                  \le C_0\log(1/\delta).
$$
这在预热步数的首常数与 $T$ 无关时总可做到。由 (5)–(6) 取得费率下极限至少 $\Lambda(v)$，而[主值稿 (2)](principal.md)给同一列上的上极限不超过它。得到 (1)。

## 含义与待证

* 在上述试验的选取次序内，单靠全部梯度的联合对称性修正后所得的一维主值已经可达。得到同一类读数在全部小剂量表上**严格低于**该费率的输运上盖，会直接排除所假设的三次失配。当前没有这种严格改善。
* 本文没有证明两点相同就有全律相同。若三次磁荷成比例，$v$ 有零点，上述正下盖和统一的梯度选择不再可用。参见[临界比值的联合下盖](../bridge/ratio.md)与[反射分支上盖](../bridge/escape.md)。
* t17r 的[跳转概率延拓](../../../20261211-ising-c4-10-replica-coupling/stochastic/flux.md)及[噪声方差闭合](../../../20261211-ising-c4-10-replica-coupling/stochastic/variance.md)是同时期的另一条候选路线。本文只在起始游走中使用离散标签，主体用参数连续的单一读数、鞍点移动及确定性磨光。没有用到对方的全表实现结论。
