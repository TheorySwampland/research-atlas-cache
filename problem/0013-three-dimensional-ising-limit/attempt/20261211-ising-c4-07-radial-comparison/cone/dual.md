# 固定格宽带的对偶

采用[无限带循环性 (1)](line.md) 和[移动截面分解 (1)–(2)](cut.md)。设 $E\subset\{|x|\le W\}$，格宽 $W$ 有限，$F=E^c$。在原格平方根表示中有
$$
                  \boxed{\ \mathcal N(F)'=\mathcal N(E).\ }        \tag{1}
$$
以下是候选数学推导，依赖上述原格估计。没有把条件互信息对长带的一般一致极限当作已知。

## 把交换子压到有限头部

用[截面稿](cut.md)的 $u,v,h,t,e,\nu_R$。将原 Hilbert 空间以乘 $\sqrt{d\pi/d\nu_R}$ 搬到 $L^2(\nu_R)$，再用 $\sqrt{\pi(u\mid h)}$ 把 $u$ 搬到计数测度。得到
$$
   \int^\oplus
       \ell^2(\{-1,1\}^u)\otimes L^2(\pi(dv\mid t))\,
                  \pi_h(dh)\pi_t(dt)\pi(de\mid h,t).
$$
有限头部 $\mathcal N(u)$ 恰是第一份的全部矩阵。任意 $T\in\mathcal N(F)'$ 与 $h,t,e$ 乘法对易，因此逐纤维作用，且只依赖 $t$，记作 $T_t$。最后这一步的理由是，任一有限组 $h,e$ 的翻号矩阵酉在此表示中只改底空间相应坐标，并乘底空间的平方根密度比。变换时与 $u$ 有关的平方根比被计数测度变换抵消，$v$ 的律只依赖 $t$。故 $T$ 的有界矩阵元可略去任意有限组 $h,e$，逐纤维取 $v$ 的可数柱函数稠密族即足够。底空间律与 $\pi_{h,t,e}$ 等价，[条件尾 (3)](taper.md#条件尾的消失) 去掉所有 $h,e$。

以 $1_t\in L^2(\pi(dv\mid t))$ 表常数一，令
$$
          T_R=\int (1\otimes\langle1_t|)\,T_t\,
                             (1\otimes|1_t\rangle)\,\pi_t(dt)
                         \ \in\mathcal N(u).
$$
有 $\|T_R\|\le\|T\|$。记 $\Psi_R=\sqrt{d\nu_R/d\pi}$ 为原空间中的单位向量。对所有只读 $u,h$ 的有界乘法 $a,b$，在新表示中 $\Psi_R$ 对应于 $\sqrt{\pi(u\mid h)}\otimes1_t$，故
$$
                \langle a\Psi_R,T_R b\Psi_R\rangle
                     =\langle a\Psi_R,T b\Psi_R\rangle.             \tag{2}
$$
$h$ 越来越宽，故任意固定的零时面柱函数 $A,B$ 最终只读 $u,h$。

## 截面向量测试固定算子

设 $q_R$ 是绝对值一致有界的任意截面柱函数，支持在 $J_R(M)$，$M$ 固定。则
$$
 \begin{split}
     &\langle A q_R\Psi_R,T B q_R\Psi_R\rangle\\
     &\hspace{3em}
            -\|q_R\Psi_R\|^2\langle A\Omega,T B\Omega\rangle
                              \longrightarrow0.                  \tag{3}
 \end{split}
$$
这里 $T$ 固定，$q_R$ 可随 $R$ 任意改变。

先证 $q_R\Psi_R$ 在任意预定精度下，都可用 $C_R\Omega$ 一致逼近，$C_R$ 是带外的局部算子，支持在固定放大的截面窗口内，算子范数有只依赖精度和原有界参数的上盖。由[截面分解 (2)](cut.md#分区和结论) 先用 $q_R g_R\Omega$ 逼近，再把其柱函数写成两截面的图样指示乘积之和。各自平移回原点后只涉及有限多个指示。对每一指示 $P$，由[循环性 (1)](line.md) 对**整条** $|x|\le W$ 的带成立，故 $P\Omega$ 可由带外局部算子作用于 $\Omega$ 逼近。这里可先在带外代数中逼近，再以局部矩阵强逼近。用格上纵向平移不变性把这些算子平移到各自截面。对两截面的乘积，先选右截面精度，再按右截面所用算子范数选择左截面精度，因为对充分大的 $R$，
$$
 \|(P_-P_+-C_-C_+)\Omega\|
       \le \|P_-\|\|(P_+-C_+)\Omega\|
                   +\|C_+\|\|(P_--C_-)\Omega\| .
$$
两截面支撑最终不交。求有限和即得所需 $C_R$。

现在 $C_R$ 与 $T$ 对易，也与固定的 $A,B$ 最终对易。对固定逼近精度，$C_R^*C_R$ 一致有界且支撑逃离每个固定有限集。因此
$$
              C_R^*C_R-\|C_R\Omega\|^2 1
                              \longrightarrow0
                     \quad\text{弱算子拓扑}.
$$
确实每个弱聚点都与全部局部矩阵对易，由[原格纯性](plane.md#原格的输入)必为标量，其真空期望为零。这给 (3) 的 $C_R\Omega$ 版本。最后令逼近误差趋零。由于是单位向量的有界倍，比较向量矩阵元只用向量范数的统一上盖，无须 $C_R$ 的范数对精度一致。

## 用乘积态恢复真实头部配对

要证明 $T_R\to T$ 弱收敛。不能直接把 (3) 中的固定 $T$ 换成 $T_R$。改从所求 $\langle A\Omega,T_R B\Omega\rangle$ 的左侧处理。

取 $\epsilon>0$，由[截面分解 (2)](cut.md#分区和结论) 以 $f_R\Psi_R$ 代 $\Omega$，两者的向量距离至多 $\epsilon$。$f_R$ 是一致有界的截面柱函数，设它只读 $u_0,h_0,v_0,t_0,e_0$，各是相应记录在一个固定大小的截面窗口中的部分。在 (1) 所用表示中，$T_R$ 是只在 $u$ 上作用的矩阵，故可将配对展开成对 $v_0,t_0,e_0$ 图样的有限和。唯一还依赖其余 $t$ 及 $h$ 的权重是
$$
                  p_{e_0}(h,t)=\pi(e_0\mid h,t).
$$
这里 $e_0$ 也指所选图样。因为此概率与 $u$ 无关，可把平方根直接分入配对两侧。按[条件赔率比较](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)，将 $h,t$ 各截到一个更大的固定窗口，所得 $p_{e_0}^*(h_1,t_1)$ 的对数误差至多 $\epsilon$。固定前一窗口后，扩大这一窗口对全部图样一致可行。

记 $\ell=(v_0,t_1,e_0)$，$b_\ell=\pi(v_0,t_1)$ 取对应图样概率。置
$$
              q_{\ell,R}(u,h)=
                     f_R(u_0,h_0,v_0,t_0,e_0)
                              \sqrt{p^*_{e_0}(h_1,t_1)} .
$$
于是
$$
 \begin{gathered}
   \langle A\Omega,T_R B\Omega\rangle
     =\sum_\ell b_\ell
          \langle A q_{\ell,R}\Psi_R,T_R B q_{\ell,R}\Psi_R\rangle
          + O_{A,B,T}(\epsilon),\\
               \sum_\ell b_\ell \|q_{\ell,R}\Psi_R\|^2
                                      =1+O(\epsilon).               \tag{4}
 \end{gathered}
$$
第二式是第一式展开取三个算子都为恒等的情形。具体地，最初以 $f_R\Psi_R$ 替换两向量之误差至多 $\epsilon(2+\epsilon)\|A\|\|B\|\|T\|$。随后在按 $h,v,t,e_0$ 分解的每个 $u$ 纤维上更改权重，绝对误差至多 $e^\epsilon-1$ 倍的旧权重乘纤维向量范数平方和算子范数，积回去只花 $\|f_R\Psi_R\|^2\le(1+\epsilon)^2$。替换后积分掉其余 $v,t$ 得 $b_\ell$。再次在每项引入不受约束的 $v,t,e$ 积分即是 (4) 的写法。它利用了 (1) 的底空间中 $h,t$ 为独立边际。

现在每个 $q_{\ell,R}$ 只读 $u,h$，故由 (2) 可将 (4) 右侧的 $T_R$ 换成固定的 $T$。对固定 $\epsilon$，项数和各截面窗口、柱函数范数有与 $R$ 无关的界，故逐项用 (3)，再用 (4) 第二式。令 $R\to\infty$ 后取 $\epsilon\to0$，即得
$$
                 \langle A\Omega,T_R B\Omega\rangle
                     \longrightarrow\langle A\Omega,T B\Omega\rangle .
$$
乘法柱函数作用于 $\Omega$ 已稠密，且 $\|T_R\|\le\|T\|$，证得所需弱收敛。每个 $T_R\in\mathcal N(E)$，反向包含由不同格站矩阵对易而得，(1) 证毕。

## 一处条件信息后果

在[渐宽臂 (6)](taper.md#一种条件互信息的消失) 的设定中，条件区 $B$ 现在可以取任意轴向固定格宽整带的格站子集，沿用该处的其余假定。只须用本页 (1) 代替其一般参数对偶 (5)。对格宽趋无穷和距离趋无穷同时进行的极限，本证明没有提供一致速率。
