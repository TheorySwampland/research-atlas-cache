# 普通等速热浴与物理层平移的同一放大

ising-03，Lacia。依赖[可逆梯度](edge.md)和其中各条件输入，另用 07 端 `278afd08` 的[披露核 (1)](../../20261211-ising-c4-07-radial-comparison/shell/reveal.md)、[双后验 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/shell/metric.md)、[有号标定 (2)–(5)](../../20261211-ising-c4-07-radial-comparison/shell/calibration.md)，05 端[局部重权 (2)](../../20261211-ising-c4-05/evolution/tilt.md)与所列原格候选输入。以下为条件数学证明。本页只用一般读数的一阶梯度及真实层的双后验表示，不对任意测试假设二阶混合差有额外一幂。

## 结论

沿用[可逆梯度](edge.md)的 $L,D,m_i,\mathcal H,\nu,\mathcal W_s$。原格热浴 $L$ 在每个面站以速率一更新。存在一个只由原格模型确定的 $0<c<\infty$，对任何 $0<t_0<t_1<\infty$ 有
\[
 \boxed{\quad
 \sup_{t_0\le t\le t_1}\ \sup_{|f|\le1,\ \operatorname{supp} f\subset Q_R^P}
 \|e^{-ctRL/2}f-T^{\lfloor tR\rfloor} f\|_{L^2(\pi)}
       \longrightarrow0\qquad (R\to\infty).
 \quad}
 \tag{1}
\]
这里的内层上确界允许读取整块原格面自旋。07 端[放大稿 (1)](../../20261211-ising-c4-07-radial-comparison/shell/heat.md)选择依赖环境的速率，给出了幂误差。本页选择普通等速热浴，未取得误差幂。两者均在同一份原格面边际上。下文还得到光滑以后梯度的强逼近，供[信息比较](information.md)使用。

## 用远预测代替固定根试验

记 $B=I-T^2$。令 $u_R$ 为对高度至少 $R$、水平投影在 $Q_{C_0 R}^P$ 的有界读数所作零层预测，读数绝对值至多一。读数可以随 $R$ 改变。写
\[
 x_i=D_i u_R,\quad d_i=R+\operatorname{dist}(i,Q_{C_0 R}^P),\quad
 n_i=\lfloor a d_i\rfloor,\quad H_i=h_{n_i}(i)/g_{n_i},\quad A_i=x_i/H_i,
\]
$a$ 固定充分小，$g_n$ 是原格轴二点的平方根。以下 $R$ 足够大。由[有号标定 (2)–(5)](../../20261211-ising-c4-07-radial-comparison/shell/calibration.md)及 05 端[同层比值](../../20261211-ising-c4-05/evolution/ratio.md)，有
\[
\begin{aligned}
 |A_i|&\le C,\qquad E_\pi H_i^2\le C d_i^{-3},\qquad
                \sum_i E_\pi H_i^2\le C/R ,\\
 \sum_{k\ne i}\|\operatorname{osc}_k A_i\|_\infty^2&\le C R^{-\epsilon},\qquad
 \left|\frac{x_j}{H_i}-\frac{h_{n_i}(j)}{h_{n_i}(i)}A_i\right|
             \le C_l R^{-\epsilon}\quad (|i-j|\le l).
\end{aligned}
\tag{2}
\]
第二行首式在 $i$ 旁半径 $R^\theta$ 内用所引标定稿 (3) 证明中的整片改动上盖 $C(R^\theta/d_i)^\lambda$，外部用该稿 (4) 的 $C((1+|k-i|)^{-p}+d_k^{-p})$，$p>1$。末式先用该稿 (5) 共用远点，再按同层比值将远点平移 $j-i$。半差在根站不变，因此 (2) 亦可在 $i$ 填成任一符号后使用。

对固定连续 $\phi$，记 $X_R(\phi)_i=\sqrt R x_i\phi_i$。有
\[
 \|X_R(\phi)\|_{\mathcal H}^2
       =C_R\|\phi\|_{L^2(\nu)}^2+o(1),\qquad
 C_R=\|X_R(1)\|_{\mathcal H}^2/\nu(1)=O(1).
 \tag{3}
\]
确实 $x_i$ 是第一层根与远读数在给定底面后的协方差乘单站系数 $\kappa_i$，连续且上下有正界，由[单站表示](../../20261211-ising-c4-05/evolution/calibration.md)。用[根重权 (2)](../../20261211-ising-c4-05/evolution/tilt.md)对局部乘子分别取 $m_i\kappa_i^2\phi_i^2,m_i\kappa_i^2$，后用连续函数的一致局部逼近。每个固定局部乘子的误差是 $o(d_i^{-3})$，一致到 $d_i\ge R$，故求和后乘 $R$ 仍趋零。两均值之比按[实幂交换 (1)](../../20261211-ising-c4-05/evolution/balance.md)正是 $\nu(\phi^2)/\nu(1)$。以下多处只用 $C_R$ 有界。所有小量均对上述 $u_R$ 一致。

把[可逆梯度 (5)](edge.md)中的 $\mathcal I_n$ 换成 $X_R$，对应关系的结论仍成立。精确地说，固定连续 $\phi$ 和 $s>0$，任取连续 $\phi_l\to\mathcal W_s\phi$ 于 $L^2(\nu)$，则
\[
 \lim_{l\to\infty}\limsup_{R\to\infty}
         \|W_s X_R(\phi)-X_R(\phi_l)\|_{\mathcal H}=0 .
 \tag{4}
\]
对固定根半群，先按[可逆梯度 (6)](edge.md)的第二式把 $A_i$ 从半群中移出，每行代价至多 $C_s R^{-\epsilon/2}\sqrt{R E H_i^2}\|\phi\|_\infty$。同页第一式将 $h_{n_i}(i)$ 换成同一固定高度的比值。对有限跳转应用 (2) 末式，误差在 $\mathcal H$ 中趋零。故对固定根半群、空间跳转都可用原对应函数。近似之间的二次误差由 (3) 控制，有限乘积及有界扰动展开即得 (4)。

## 双后验的边算子

用 07 端[双后验 (1)](../../20261211-ising-c4-07-radial-comparison/shell/metric.md)的 $\mathcal B_{ij}$，记两份终图样为 $\eta,\zeta$，共同前层为 $\xi$。在 $\mathcal H$ 上令
\[
 \langle v,\mathcal B w\rangle_m
   =\sum_{i,j}\mathcal B_{ij}(v_i(\eta)w_j(\zeta)).
\]
该算子有界、自伴、非负且保正。确实，[披露核 (1)](../../20261211-ising-c4-07-radial-comparison/shell/reveal.md)给 $W_{ki}^s\le Ce^{-2s} H_{ki}$，$p_k(s)^{-1}\lesssim e^{2s}$，此处双下标 $H_{ki}$ 沿用[可逆梯度 (1)](edge.md)。两份终图样各自给定 $\xi$ 后的边际是 $T(\xi,\cdot)$，于是
\[
 \mathcal B_{ij}(|v_i(\eta)w_j(\zeta)|)
      \le C H_{ij}\|v_i\|_{L^2(\pi)}\|w_j\|_{L^2(\pi)} .
\]
用 $H^2\le C H$ 的卷积上盖和 $m_i$ 上下界即可。特别舍去 $|j-i|>l$ 只花 $O(l^{2-2p})$ 的算子范数。对所有 $f,g\in\operatorname{Dom}D$，
\[
                    \langle f,Bg\rangle=\langle D f,\mathcal B Dg\rangle_m .
 \tag{5}
\]
为说明从有界柱到最大型域的延拓，等速热浴半群将局部柱送到振荡绝对可和的连续函数，由[可逆梯度稿](edge.md)对 $K_0$ 的有限系统耦合证明改用 $c_j$ 及 (1) 即得。这样的函数以远处填定作柱逼近，在型范数收敛，因单站差逐一趋近且有原振荡上盖。一般 $f$ 用 $e^{-sL}f$ 逼近，固定 $s>0$ 时 $L^{1/2}e^{-sL}$ 有界，可先把输入在二次空间以柱逼近。这就给型核及 (5)。

存在只由模型确定的 $Z\in L^2(\nu)$，任取连续 $Z_l\to Z$ 于 $L^2(\nu)$，有
\[
 \boxed{\quad
 \lim_{l\to\infty}\limsup_{R\to\infty}
       \|\mathcal B X_R(1)-X_R(Z_l)\|_{\mathcal H}=0 .
 \quad}
 \tag{6}
\]
证明只需固定距离 $b$ 的两根，不用预设无限位移的梯度核可逆。先将 $\mathcal B$ 限制为 $|i-j|\le b$。给定 $\xi$，记 $\eta,\zeta$ 为任一具有边际 $T(\xi,\cdot)$ 的耦合，允许是时钟披露的同一历史后两次独立补表。对 $n\ge l$，有
\[
 \left\|\frac{h_n(j,\zeta)}{h_n(i,\eta)}
       -\frac{h_l(j,\zeta)}{h_l(i,\eta)}\right\|_{L^4\mid\xi}
           \le C_b l^{-\epsilon}.
\]
将分子根改到 $i$，代价用[同层比值 (2)](../../20261211-ising-c4-05/evolution/ratio.md)的一致收敛，对同根两份图样各除同一条件均值，再用该稿 (1) 的正负矩和 Hölder。另有 $\|H_i(\eta)\|_{4\mid\xi}+\|H_i(\zeta)\|_{4\mid\xi}\le C (E[H_i(\eta)^2\mid\xi])^{1/2}$。由 (2) 和[层 Poincaré](../../20261211-ising-c4-05/layer.md)，有 $\operatorname{Var}(A_i(\eta)\mid\xi)\le C R^{-\epsilon}$，又 $A_i$ 一致有界。故当 $R$ 足够大使 $n_i\ge l$ 时，
\[
 E\left[\left|x_j(\zeta)-\frac{h_l(j,\zeta)}{h_l(i,\eta)}x_i(\eta)\right|^2
                      \middle|\xi\right]
       \le C_b(l^{-\epsilon'}+R^{-\epsilon'}) E[H_i(\eta)^2\mid\xi].
 \tag{7}
\]
具体先将 $x_j(\zeta)/H_i(\zeta)$ 换为同层根比乘 $A_i(\zeta)$，再将后者换为 $A_i(\eta)$，最后在跨图样比上换高度。没有要求该耦合在给出历史后仍有未披露时的条件边际。

按披露核上盖，(7) 在 $\mathcal B_{ij}$ 下仍可用，乘固定常数并去掉 $\xi$ 的条件即可。由 (2) 求和，再与单位范数边场作 Cauchy，知 $\mathcal B_{\le b}X_R(1)$ 可用 $X_R(Z_{b,l})$ 代替，误差的上极限为 $O_b(l^{-\epsilon'/2})$。这里
\[
 m_i Z_{b,l;i}
   = E_\pi\left[
         \sum_{|j-i|\le b}
           \mathcal B_{ij}\left(
             \frac{h_l(j,\zeta)}{h_l(i,\eta)}\ \middle|\ \eta\right)
                      \,\middle|\,\eta_{\ne i}\right],
\]
内条件符号指第一边际相对 $\pi$ 的密度，包括总质量。乘子不依赖 $R$。在固定 $b,l$ 下连续有界。确实固定两根与高度时比值连续且上界有限，披露积分的远站尾和大时间尾由 $e^{-2s}H_{ki}H_{kj}$ 控制，余下的有限段按[双后验 (2) 后的连续性](../../20261211-ising-c4-07-radial-comparison/shell/metric.md)取极限。该稿采用 $h_l(j;i,\zeta)$，此处改用同为固定高度连续函数的 $h_l(j,\zeta)$，不改证明。最后给定根外取两点平均，条件概率连续。

为使这些固定乘子在 $L^2(\nu)$ 确实 Cauchy，可取一个见证族 $u_R= T^{\lfloor 2R\rfloor}\eta_0/g_{\lfloor2R\rfloor}$。该读数在原格清洁小盒壁上取有界预测即可，至多增大共同上界和 $C_0$。按谱与轴向凸性，
\[
 R\langle u_R,Bu_R\rangle=
 \frac{R(q_{2n}-q_{2n+2})}{q_n}\asymp1,\quad
 n=\lfloor2R\rfloor,\quad q_n=g_n^2 .
\]
下界也可将 $q_{2n}$ 与固定大倍远点比较后用单调凸性。由 (5) 得 (3) 的 $C_R$ 有正下界。对该族用 (3) 和三角不等式，先固定 $b$ 送 $l\to\infty$，再送 $b\to\infty$，由算子范数尾和得到 $Z$。对一般预测 (3) 的一致上盖给 (6)。

## 只剩一个常数

令 $\Pi$ 为 $\mathcal W_s$ 的共同不动投影，由非负生成元谱定理，$\mathcal W_s\to\Pi$ 强收敛。对刚才的见证族和固定 $s$，
\[
\begin{aligned}
 \langle W_s X_R(1),\mathcal B X_R(1)\rangle_m
       &= R\langle e^{-sL}u_R,Bu_R\rangle\\
       &= R\langle u_R,Bu_R\rangle+o(1).
\end{aligned}
\]
前式用 (2) 的梯度交织，此处指[可逆梯度 (2)](edge.md)。后式用 $\|(I-e^{-sL})u_R\|_2\le \sqrt{s}\|D u_R\|=O_s(R^{-1/2})$ 与 $\|B u_R\|_2\le C/R$。后一个上盖可先在高度 $R$ 处预测，预测有界，再用 $T$ 的正压缩谱。由 (3)、(4)、(6) 和 $C_R$ 有正下界，
\[
 \langle \mathcal W_s 1,Z\rangle_\nu=\langle1,Z\rangle_\nu>0 .
\]
送 $s\to\infty$ 并用[固定空间 (7)](edge.md)，得到
\[
 \Pi1\ne0,\qquad \Pi Z=c\Pi1,\qquad
        c=\langle1,Z\rangle_\nu/\|\Pi1\|_\nu^2>0 .
 \tag{8}
\]

于是对任意 $u_R$ 和一族 $w_R\in\operatorname{Dom}L$ 满足
$\sqrt R\|D w_R\|+R\|Lw_R\|\le C$，有
\[
 \boxed{\quad R\langle w_R,Bu_R\rangle
             -cR\langle D w_R,D u_R\rangle_m=o(1).\quad}
 \tag{9}
\]
确实 (5) 把左侧写成 $\sqrt R D w_R$ 与 $(\mathcal B-c) X_R(1)$ 的内积。把前者换成 $W_s\sqrt R D w_R$ 只花 $O_C(\sqrt{s/R})$ 的范数，由交织和 $\|D(I-e^{-sL})w_R\|\le\sqrt{s}\|Lw_R\|$。将 $W_s$ 移到另一端，按 (4)、(6) 和 (3)，后者范数上极限至多 $C'\|\mathcal W_s(Z-c)\|_\nu$。由 (8) 送 $s\to\infty$ 即得。所有上界只依赖固定几何和规定范数。

## 宏观时间

先比较 $e^{-ctRL/2}T f$ 和 $e^{-tRB/2}T f$。对 $\|g\|_2\le1$，$0<s<t$，令
\[
 w_R=e^{-c(t-s)R L/2} g,\qquad u_R=e^{-sRB/2} T f .
\]
由[层比较 (1)](../../20261211-ising-c4-05/layer.md)和谱定理，
\[
 \|D w_R\|\lesssim ((t-s)R)^{-1/2},\qquad
 \|D u_R\|\lesssim (sR)^{-1/2}.
\]
第二式用 $\|D T v\|^2\lesssim\langle v,Bv\rangle$。因此沿参数微分 $\langle w_R,u_R\rangle$ 所得的 (9) 左侧乘 $-1/2$，绝对值至多 $C/\sqrt{s(t-s)}$。若 $s,t-s\ge\delta>0$，则 $w_R$ 满足 (9) 的范数条件。对 $u_R$ 用 $T^{2k+1}f$ 按参数 $sR/2$ 的 Poisson 权平均。只保留 $k$ 在 $\delta R/4$ 至 $2t_1 R$ 之间，其余概率指数小，梯度用 $\|D T v\|\lesssim\|v\|_2$ 即可。其余各项满足 (9) 的共同几何条件，允许把基准长度换为 $\delta R/4$。故微分在内区一致趋零，端部由可积上盖处理。对 $g$ 取上确界，得两向量强差趋零。

最后 $\|e^{-ctRL/2}(I-T)\|_{2\to2}\lesssim(tR)^{-1/2}$，先转置，用 $(I-T)^2\preceq B\preceq C L$ 的型序即可。$B$ 版本同理。由 $0\le T\le I$ 和[放大稿末端谱比较](../../20261211-ising-c4-07-radial-comparison/shell/heat.md)，$e^{-tRB/2}$ 可换成 $T^{\lfloor tR\rfloor}$，费用 $O(1/(tR))$。这就证明 (1)。同一稿 (4)–(5) 的强收敛与 Mosco 结论因而适用于 $cL$ 替代 $L_U$。此处没有取得不同格距的唯一极限。
