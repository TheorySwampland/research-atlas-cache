# 逃向无穷质量比的导子

本端 ising-c4-07，Lacia。使用[多次样本的型等式 (3)–(7)](../wave/multiple.md)、[原子方向 (1)–(6)](normal.md)、[迭代极限 (1)–(2)](iterated.md)和 [06 联合谱 (1)](../../20261211-c4-06-exterior-response/scalar/spin.md)的候选输入。固定伸缩不变概率，取一条共同的 $v\to+\infty$ 子列，$\eta_v=v^2\rho|_E$，$E=\mathbb R^\times$，$\Pi$ 为极限样本的控制测度，$\eta^a,\eta^d$ 分别为 $\eta$ 的原子、非原子部分。写 $\mathcal Y=L^2(d\Pi(\eta)\eta(dx))$。

## 结论

对每个固定的实 $g\in C_c^\infty(E)$ 有
$$
 \boxed{\quad
    \int\!\!\int|g'(x)|^2\eta^a(dx)d\Pi
       \ \le\ \|\mathbf1_{W>0} B_g\|_{\mathcal P}^2
       \ \le\ \int\!\!\int|g'(x)|^2\eta(dx)d\Pi .
       \quad}                                                       \tag{1}
$$
中间是原始位置膨胀中条件概率的原子部分，$W(\rho,x)=\rho(\{x\})$，$B_g$ 同[迭代稿](iterated.md)。右侧已由多次稿 (6) 得到。本页将[标记稿 (6)](mark.md)的左界从再调制后的平均提升至固定 $g$，也无需取对数平均。更一般的结论是 (8) 中的逃逸导子在每份极限样本上消灭全部原子方向。

## 一个有界算子空间

置 $D_v=(1+M^2/v^2)^{1/2}$，以下一切序列沿给定子列。取一个保持普通极限的正归一线性泛函 $\mathcal L$ 作用于有界标量序列，例如将极限泛函保范延拓，先实后复。以
$$
     \langle [u_v],[w_v]\rangle=\mathcal L\langle u_v,w_v\rangle
$$
对有界内部向量序列除去零范数，再完备化得到 $\mathscr H$。用方括号也表示一致有界的算子序列诱导的算子。令
$$
      R=[D_v^{-1}],\qquad P_\infty=\mathbf1_{\{0\}}(R).
$$
投影 $P_\infty$ 读取 $M/v$ 逃向无穷的部分。连续函数演算与方括号相容，由多项式逼近即可。尤其在固定有限质量比窗有普通极限时，只需在 $\mathscr H$ 中取窗的单调极限，可恢复有限部分，未交换锐谱投影与方括号。

用实光滑柱函数代数 $\mathcal C$，生成元为常数和
$$
           H(\eta)=\varphi(\eta(k^2)),\qquad
           \varphi\in C_c^\infty(\mathbb R),\quad
           k\in C_c^\infty(E;\mathbb R).
$$
允许更一般的有界光滑柱函数，其表达式一阶导数满足
$\sup_\eta\int |\partial H|^2 d\eta<\infty$，并对任意阶导数有多项式上盖。$\partial H$ 是[原子方向稿](normal.md#极限空间)的变分剖面关于位置的导数。只在每次使用的有限个窗口上取代数运算。记 $\mathcal C_0$ 为其中表达式在各输入共同原点附近恒零者。记 $H_v=H(\eta_v)$。由质量链式法则，
$$
    0\le\Gamma_{H_v}=\tfrac12[H_v,[M^2,H_v]]
       \le v^2\int|\partial H(\eta_v,x)|^2\eta_v(dx)\le C_H^2 v^2.
$$
因此
$$
             T_H=[D_v^{-1}H_vD_v]
$$
有界，范数至多 $C(\|H\|_\infty+C_H)$。具体用[幂稿末段](power.md#迭代与光滑函数)的互补平方根估计对 $D_v H_vD_v^{-1}$ 作图上盖，再取伴随。代数中各式在谱上用同一表达式，$\|\cdot\|_\infty$ 在正 Radon 测度上取。令
$$
            \Phi(H)=P_\infty T_H|_{P_\infty\mathscr H}.
$$
这是保实伴随的乘法表示，并有 $\|\Phi(H)\|\le\|H\|_\infty$。事实上 $R T_H^*=[H_v]R$，故 $T_H^*$ 保持 $\ker R$，因而压缩后仍乘法。再由质量型的对角一次项界及极化，
$$
    |\langle u,(T_H^*-T_H)u\rangle|
                           \le 2 C_H\|u\|\|R u\| .                  \tag{2}
$$
在具体序列先用两端 $D_v^{-1}u_v$ 测试 $v^{-2}[M^2,H_v]$，再用 $\mathcal L$ 的 Cauchy，最后取完备化。于是压缩后自伴。对 $H^n$ 的图界只多付 $n\|H\|_\infty^{n-1}C_H$，由自伴性取 $n$ 次根，得所述收缩。可作复线性延拓。

## 微分法则

对 $H\in\mathcal C_0$，记
$$
   V(H)=[D_v H_v Z_v],\qquad \delta H=P_\infty V(H).
$$
由[原子方向稿 (2)](normal.md#有限质量带的代价)，$\|V(H)\|^2=\|\partial H\|_{\mathcal Y}^2$。有
$$
   \boxed{\quad
       \delta(HK)=\Phi(H)\delta K+\Phi(K)\delta H,
                 \qquad H,K\in\mathcal C_0 .
          \quad}                                                    \tag{3}
$$
为证，固定 $v$，在 $D_v$ 图的反对偶中展开
$$
 D_v^2 H_vK_v Z_v
    =H_vD_v^2 K_v Z_v+K_vD_v^2 H_v Z_v
                           -2v^{-2}\Gamma_{H_v,K_v}Z_v .
$$
被扣掉的 $H_vK_vD_v^2 Z_v$ 是零。严格地说使用调和波近似，原点消失的柱函数支在 $\eta_v(h)\ge c>0$ 的部分，$h$ 为固定离零大窗，因而固定 $v$ 时与充分小的长度支撑分离，短源严格消失。各个质量图项收敛按多次稿的证明。最后一项在普通范数一致有界，因为 $v^{-2}\Gamma$ 按两份梯度的 $\eta_v$ 内积和一个 $v^{-2}$ 乘积计算，有固定紧窗上的有限阶矩上盖。等式乘 $D_v^{-1}$ 取方括号后，最后一项属于 $R$ 的像，故在 $P_\infty$ 上消失。其余用 $P_\infty T_H=P_\infty T_H P_\infty$，证 (3)。

## 带权收缩

对实 $Q\in\mathcal C_0$，$F\in\mathcal C$，有
$$
           \|\Phi(F)\delta Q\|^2
                    \le \int F(\eta)^2|\partial Q(\eta,x)|^2
                                             \,\eta(dx)d\Pi .       \tag{4}
$$
先取 $F\in\mathcal C_0$。用复函数 $F(e^{itQ}-1)/t$。由 (3) 的多项式推论和指数级数，
$$
    \delta\left(F\frac{e^{itQ}-1}{t}\right)
          =\Phi(F)i e^{it\Phi(Q)}\delta Q
                    +\frac{e^{it\Phi(Q)}-1}{t}\delta F .
$$
左端范数由其梯度范数控制。直接微分梯度后令 $t\to\infty$，得 (4)。若 $F$ 不在 $\mathcal C_0$，取非负光滑紧 $h$ 覆盖 $Q$ 所有读数的支撑并在其上为一，$E_0=\chi(\eta(h))$ 在 $Q$ 或 $\partial Q$ 非零时为一，且在零附近为零。可取 $h$ 为光滑平方，$\chi$ 为常数减光滑紧窗。则 $\Phi(E_0)\delta Q=\delta Q$。确实由 (3) 作用于 $E_0Q=Q$，需 $\Phi(Q)\delta E_0=0$，而后者由已证的 (4) 及 $Q\partial E_0=0$ 得到。将 $F$ 换为 $F E_0$ 即可。

这里详细说明从单向量估计转到有限和。对有限个 $Q_i\in\mathcal C_0$ 和 $F_i\in\mathcal C$，
$$
    \left\|\sum_i\Phi(F_i)\delta Q_i\right\|^2
                     \le\left\|\sum_i F_i\partial Q_i\right\|_{\mathcal Y}^2 .
                                                                         \tag{5}
$$
在 $F=(F_i)$ 的有界值域作直径至多 $\epsilon$ 的有限光滑平方分割 $\sum_j\chi_j(F)^2=1$，每片选一点 $c_j$。这些复合乘子属于 $\mathcal C$，故左端可按 $\Phi(\chi_j)$ 分片求范数平方和。将每片中的 $F_i$ 换成常数 $c_{ji}$，在直和范数的误差至多 $\epsilon\sum_i\|\delta Q_i\|$，因为 $\sum_j\chi_j^2(F_i-c_{ji})^2\le\epsilon^2$ 且 $\Phi$ 是收缩乘法表示。右端同理。每片使用 (4) 于单个 $\sum_i c_{ji}Q_i$，再令 $\epsilon\to0$。以下只用这一实线性结论，将输出空间看成实 Hilbert 空间。

据此在实 $\mathcal Y$ 上取收缩 $T$，先令
$$
             T(F\,\partial Q)=\Phi(F)\delta Q ,
$$
在闭包正交补上取零。该闭包及其补关于 $\eta$ 乘子约化，因为 $\mathcal C$ 由有界函数生成样本 Borel 代数。因此 $T^*T$ 与所有有界样本乘子强交换。确实对 $F\in\mathcal C$ 有 $TF=\Phi(F)T$，再用自伴性和单调类。令 $U=(T^*T)^{1/2}$，这是逐样本的实自伴收缩，满足
$$
                    \|\delta Q\|=\|U\partial Q\|_{\mathcal Y}.       \tag{6}
$$

将 (6) 延到[原子方向稿](normal.md)的全部始端柱函数时，可先在 $\eta(h)$ 的大端乘截断，其中 $h$ 为覆盖读数与导数的平方紧窗。截断后确属 $\mathcal C_0$，因为各一阶导数的系数在有界读数盒中有上盖，$\eta(|h'|^2)\le C\eta(h)$。放开截断用多次稿紧矩在 $\mathcal X,\mathcal Y$ 同时取极限，额外的截断导数由高一阶矩支付。

## 在原子上没有逃逸

对任一始端柱函数 $Q$ 及任一实 $f\in C_c^\infty(E)$，有
$$
 \begin{aligned}
   \left(\mathcal L\|\psi(M/(pv))D_v\eta_v(f)Z_v\|^2\right)^{1/2}
     &\le \|(1-U^2)^{1/2}\partial Q\|_{\mathcal Y}
                    +\sqrt{1+C^2p^2}\|\eta(f)-Q\|_{\mathcal X} ,
 \end{aligned}                                                       \tag{7}
$$
其中 $0\le\psi\le1$ 连续支于 $[0,C]$。这里左侧取平方均值，在两份实测试合并且存在普通极限时，等于该极限。具体地，对 $D_v Q_v Z_v$ 项在 $\mathscr H$ 上作用 $\psi(M/(pv))$，这是 $R$ 的连续函数且在 $R=0$ 处为零，故范数平方至多 $\|V(Q)\|^2-\|\delta Q\|^2$。对差项用普通范数和质量窗，正得 (7) 的平方均值版。对 $\mathcal G$ 中任意 $(Q,D)$ 同理，以始端逼近后把 $\partial Q$ 换成 $D$。

此时[原子方向稿 (4)–(6)](normal.md#只保留大于给定门槛的原子)的证明逐字适用于 (7)，把该稿 $(1-Q)$ 的投影范数换成 $(1-U^2)^{1/2}$ 的收缩范数。具体取两测试 $g(\cos(px),\sin(px))/p$，比较函数为
$$
     \int \frac{g(x)}p(\cos(px),\sin(px))
           \chi_\delta\!\left(\int k((y-x)/\epsilon)\eta(dy)\right)\eta(dx).
$$
先送 $v$，再送 $p$，然后送 $\epsilon,\delta$ 至零，最后增大质量窗。普通范数差乘 $p$ 的极限只见小原子，故消失。比较函数的两份梯度只剩原子部分的 $g(x)(-\sin(px),\cos(px))$。左端依迭代稿已恢复其全部平方范数，所以这两份原子梯度经 $U$ 后范数趋零。最后按每份样本限在质量至少 $\delta$ 的有限多个原子，非对角项用[比值稿](slope.md)的绝对连续性消去，与原子方向稿末段相同。由此得
$$
 \boxed{\quad
        U_\eta \mathbf1_{\{x\}}=0
           \quad\text{对 }\Pi\text{ 几乎每个 }\eta
              \text{ 的每个原子 }x .
       \quad}                                                       \tag{8}
$$

## 固定剖面

对 $Q=\eta(g)$，先乘近零截断 $\chi_\epsilon(\eta(h))$ 消除单次余量，$h$ 是在 $\operatorname{supp}g$ 上为一的平方紧窗。由[多次稿末段](../wave/multiple.md#有限质量比例的代价)，相应梯度在 $\mathcal Y$ 中趋于 $g'(x)$，普通范数差一致为 $O_g(\sqrt\epsilon)$。因此在 $\mathscr H$ 中，$V(Q_\epsilon)$ 的极限 $V_*$ 与 $[D_v\eta_v(g)Z_v]$ 在 $(1-P_\infty)$ 中相同。确实两者之差被 $R$ 消灭。由 (6) 得
$$
 \begin{aligned}
    \|(1-P_\infty)[D_v\eta_v(g)Z_v]\|^2
        &=\|\partial Q\|_{\mathcal Y}^2-\|U g'\|_{\mathcal Y}^2\\
        &\ge \int\!\!\int |g'(x)|^2\eta^a(dx)d\Pi .
 \end{aligned}
$$
最后一行使用 (8) 及收缩。左侧按 06 联合谱取有限质量比例窗再穷尽，正是 $\|\mathbf1_{W>0}B_g\|^2$，故得 (1)。

**范围。** 右端漏失只可能来自极限样本的非原子方向，但尚未证明所有这些方向都漏失。
