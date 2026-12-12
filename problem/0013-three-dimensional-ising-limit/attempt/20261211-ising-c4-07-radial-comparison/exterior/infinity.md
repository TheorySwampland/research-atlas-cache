# 无穷远磁点作为二次时钟的谱向量

Lacia，ising-07。采用[远点热流 (1)–(2)](far.md)、[任意低谱窗 (1)–(2)](band.md)、t16v [有号首项 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)及各自候选输入。固定任一实际切线 $X$，$K(R)=g(R)^2$，$B=A+Q$，$T_t=e^{-tB}$，$P_E=\mathbf1_{(0,E]}(B)$。真面去常数二次空间记 $\mathscr H$。以下给原点磁点之外的另一个谱向量。

## 结论

存在唯一的分布向量 $\Lambda_X$，对每个 $\delta>\beta$，
$$
   \boxed{\quad
      \left\| B^{-\delta}
           \left(\frac{\xi(x)}{K(|x|)}-\Lambda_X\right)\right\|_\infty
                     \ \longrightarrow\ 0
                  \qquad (|x|\to\infty).
        \quad}                                                       \tag{1}
$$
分布向量的意思是 $\operatorname{Dom} B^\delta$ 的连续线性泛函。$\Lambda_X$ 是翻号奇、水平正交不变的，$\mathcal U_X=B^{-1}\Lambda_X$ 有界、递增。极限与方向无关，收敛一致于所有实际切线。仍沿用 $u_s^z=P_s\xi(z)$ 表示物理高度磁点。则
$$
 \boxed{\begin{aligned}
  \Lambda_X(u_s^z)&=1,\qquad s>0,\ z\in\mathbb R^2,\\
  \|T_t\Lambda_X\|_\infty
             &\le C/g(1/t) &&(0<t\le1),\\
  \|T_t\Lambda_X\|_2
             &\asymp 1/g(1/t) &&(0<t\le1),\\
  \|P_E\Lambda_X\|_2
             &\asymp 1/g(E) &&(E\ge E_0).
 \end{aligned}}                                                     \tag{2}
$$
与[中心点的谱质量 (2)](point.md)对照，两端都是同一张 $B$ 谱表上的分布，但上盖分别使用大距离和小距离的磁单位。无须假定它们相同。尤其 $\mathcal U_X$ 不在 $\operatorname{Dom}\sqrt B$，因 $\alpha>1/2$。

## 局部远磁系数

若 $F$ 仅读中心三维半宽 $s\ge1$ 的盒，允许同区真面记录，存在真实线性系数 $\ell_X(F)$，满足
$$
 \begin{aligned}
      |\ell_X(F)|&\le C\|F\|_1/g(s),\\
     \left| E[F\,u_1^x]-\ell_X(F)K(|x|)\right|
        &\le C K(|x|)(s/|x|)^\eta \|F\|_1/g(s)
                 \qquad (|x|\ge C_*s) .                           \tag{3}
 \end{aligned}
$$
第二式取 $F$ 为真面读数。若 $F$ 读到体场，改用正高度实际磁点作右槽，其与 $F$ 的配对由壳投影定义。这里 $\eta>0$ 可缩小到一以下。

核对 (3) 的单位。先在每单位 $n$ 格距的原格取有界柱 $F_n$，其原格远磁系数乘 $g_n$。外磁站位于 $(x,1)$ 附近，先给以其为中心半宽约 $|x|n/4$ 的三维盒壁，换成对壁的预测，以原格 $g_n$ 为单位，故一次范数至多 $C g_{\lfloor |x|n\rfloor}/g_n$。[有号首项 (2)](../../20261211-tangent-uniqueness/higher/signed.md)用于 $F_n$ 和该预测，右槽所配原点站与预测的相关恰是两点除以 $g_n$。于是误差按固定倍率常数至多
$$
   C\left(\frac{g_{\lfloor |x|n\rfloor}}{g_n}\right)^2
             (s/|x|)^\eta\,\frac{g_n\|F_n\|_1}{g_{\lfloor sn\rfloor}} .
$$
正高度点可先用小固定概率窗代替，每个站各按此式，传格极限后按[清洁壳缩点](../../20261211-conformal-locality/local/point.md)送窗宽趋零。两点为 $K(\sqrt{|x|^2+1})$，与 $K(|x|)$ 之差至多 $C K(|x|)/|x|^2$，由正谱及滑动幂。系数先取任一聚点，(3) 对任意 $|x|\ge C_*s$ 同时成立，故该系数必为 $|x|\to\infty$ 的配对极限，独立于格实现和包含支撑的盒。对一般一次读数用局部柱在一次中逼近，原点系数上盖和固定分离壳的有界性允许通过极限。

## 整个谱段中的极限

对 $u=P_Eu$、$\|u\|=1$，记 $\Pi_s$ 为半宽 $s$ 的真面方片投影。取 $0<\varepsilon<1-\beta$，按[低谱段 (1)](band.md)有
$$
       \|u-\Pi_su\|_1\le C_{E,\varepsilon}s^{-1+\varepsilon}g(s).
$$
由 (3)，$\ell_X(\Pi_su)$ 在二幂 $s$ 上有极限 $\ell_X(u)$，尾部至多 $C_{E,\varepsilon}s^{-1+\varepsilon}$。确实每一次差可看作半宽 $2s$ 的局部读数，其一次范数至多 $C_{E,\varepsilon}s^{-1+\varepsilon}g(s)$。对 $R=|x|$ 取不超过 $R/C_*$ 的最大二幂 $s$。同样逐次把 (3) 用于 $\Pi_1u$ 和投影差，$\eta<1-\varepsilon$ 时求和给 $O_E(R^{-\eta})$ 的相对单位误差。最外剩余项直接用 $\|u_1^x\|_\infty\le C$，其与 $u-\Pi_su$ 的配对除以 $K(R)$ 后至多 $C_{E,\varepsilon}R^{-1+\varepsilon}/g(R)$。因此对某个 $\nu>0$，
$$
     \left|\frac{E[u\,u_1^x]}{K(R)}-\ell_X(u)\right|
                                           \le C_E R^{-\nu}.
$$
把 $x$ 换为[远点比较 (2)](far.md)的 $x_1$，$K(|x_1|)/K(R)=1+O(R^{-2})$。再将 $u_1^{x_1}$ 换成 $\xi(x)$，在该式左边最多增加 $CE R^{-2}/K(R)$。由此
$$
           \left\|P_E\left(\frac{\xi(x)}{K(R)}-\Lambda_X\right)
                                                       \right\|_2
                                      \le C_E R^{-\nu} ,           \tag{4}
$$
其中 $\Lambda_X$ 暂在各有限谱段上由 $\ell_X$ 的 Riesz 向量定义。缩小 $\nu$ 可使它与 $E$ 无关。未令原始点与一般二次读数直接配对。

由[远点热流 (1)](far.md)及在 $t=1/E$ 处的谱上盖，有
$$
            \left\|P_E\,\frac{\xi(x)}{K(R)}\right\|_2
                                   \le C E^\beta\quad(E,R\ge1).
$$
故 $\Lambda_X$ 各谱段上的相容向量定义 $\operatorname{Dom} B^\delta$ 上的连续泛函，每个 $\delta>\beta$ 均可，按二幂在高谱求和。同时 (4) 使 $T_t\xi(x)/K(R)$ 在任一固定 $t>0$ 二次强趋 $T_t\Lambda_X$，一致于实际切线，再留半份时间用[上确界热流 (1)](ultracontract.md)得上确界范数版本。由远点稿 (1) 在 $R\to\infty$ 时取第二行得 (2) 的上确界上盖。所有 $R\ge1$ 下则在 $t\le1$ 用 $C t^{-\beta}$，$t\ge1$ 用 $C e^{-ct}$。对 $t^{\delta-1}/\Gamma(\delta)$ 积分即证 (1)。水平正交与翻号性质直接由点极限，递增性由任意固定正时间的原格逼近和热积分。

## 谱质量的下盖

$u_s^z$ 在 $\operatorname{Dom} B$，由[磁点通量](point.md#缩点和短时间)和刚体式。它与 $\xi(x)$ 的配对为 $K(\sqrt{|x-z|^2+s^2})$，故 (1) 给 (2) 首式。取 $L\ge1$，$u=u_L^0$，则
$$
                  \|Bu\|_2\le C L g(L),\qquad \|u\|_2=g(2L).
$$
前式用 $\|Q u_L^0\|\le C L g(L)$ 及物理正时间谱上盖。于是 $0<t\le1/L$ 时
$$
 \begin{aligned}
       |1-\langle T_t\Lambda_X,u\rangle|
          &\le C L g(L)\int_0^t\frac{ds}{g(1/s)}
             \le C'(tL)^{1-\beta}.
 \end{aligned}
$$
第一步可先从正时间 $\epsilon$ 积分再送零，因 $u$ 在 $B$ 图内。(2) 第三行的下盖在小时间由取 $L=c_*/t$ 得到，$c_*>0$ 固定充分小。对任一剩余正紧时间段，先在固定小时间处用此下盖，将足够高的谱去掉，所余有限段的二次质量有共同正下盖，演化到所需时刻至多损失固定倍。

最后按[原点谱质量 (2)](point.md#磁点谱质量)同理，在 $t=1/E$ 读上盖，在 $t=L_0/E$ 用 $\|T_t\Lambda_X\|_2-e^{-L_0/2}\|T_{t/2}\Lambda_X\|_2$ 读下盖，$L_0$ 固定充分大。这给 (2) 末行。由 $\|B^{-1/2}\Lambda_X\|^2\ge E^{-1}\|P_E\Lambda_X\|^2\gtrsim E^{2\alpha-1}$ 得到前述非型域结论。

在 $\ell(X)$ 表[单位首态的无穷远振幅](power.md)时，$\Lambda_X(v_1)=\ell(X)$。确实 (4) 对单位首态给 $E[v_1\,\xi(x)]/K(|x|)$ 的极限，按远处一枚固定相对宽度的正窗积分，再用[未平均点的磁配对 (1)](dipole.md)即为同一数。
