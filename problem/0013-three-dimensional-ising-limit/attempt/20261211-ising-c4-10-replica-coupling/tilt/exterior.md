# 弱正源中增添一块时的相对梯度损失

ising-10 内部 tilt，Lacia。三维最近邻、单位耦合、精确临界、零场无限自由态，固定任一实际磁切线 $X$ 的任一正单位。以下是依赖 09 端各候选输入的推导，未独立复核上游。目的为[带代价的三次幂](cubic.md)。本页的源在三维体内。

$Q$ 为远端磁荷，$b_i(h)=D_iQ(h)$ 为梯度密度，$g(s)=\sqrt{K_X(s)}$。以最大范数取球。$h$ 及子源均为非负、有界紧支密度。记
$$
 m_h(E)=Q(h\mathbf1_E),\qquad
 d\mu_h(i)=h(i)\int_0^1 b_i(th)\,dt\,di,\qquad |\mu_h|=Q(h).
$$
$0\le b_i\le1$，随源增加而非增，$\mu_{h|E}\ge\mu_h|_E$，删去部分源改变分配的全变差至多为所删部分独算磁荷的二倍。参见[分配 (1)](../../20261211-ising-c4-09/cosine/packet.md)。

取 $1/2<\alpha\le\beta<3/4$ 为[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)的下、上端。固定小 $p>0$，依下文几何和选定，比 $\alpha/4,1/20$ 还小。假定有 $r>0$, $0<\theta\le e\ll1$ 使
$$
      g(s)m_h(B_s(x))\le w_s:=\min(e,a_s),\qquad
                          a_s=\theta(r/s)^p \qquad (s>0,\ x\in\mathbb R^3).
$$
写 $m=\theta/g(r)$，$m_s=a_s/g(s)$。所有子表继承这一条件。令 $U+V\le h$，$V$ 距 $i$ 至少 $d>0$。记
$$
         I_i(U,V)=\log \frac{b_i(U)}{b_i(U+V)} .
$$
允许 $U$ 在 $i$ 附近任意强，无需 $b_i(U)$ 的事先下盖。对每张固定有界密度表，以下各对数有意义。

## 两条上盖

有只依模型的常数，$p$ 计入模型常数，使
$$
 \begin{aligned}
   0\le I_i(U,V)
        &\le C\min\{a_d^2,\ \theta^2+e^2\log_+(r/d)\},\\
   I_i(U,V)&\le C a_d\,g(d)Q(V)
         \qquad(d\ge r,\ \operatorname{supp}V\subset B_{4d}(i)).
 \end{aligned}                                                        \tag{1}
$$
第一行由[逐环 (6)](../../20261211-ising-c4-09/cosine/increment.md#弱幂包络)和[切口 (4)](../../20261211-ising-c4-09/cosine/fringe.md#外部的删减)的同一求和。删去 $d$ 以外所有场后相对损失只增。对每个从内向外的二幂环，逐环费用至多 $Cw_s^2$，从 $d$ 起累加即可。固定有界密度下，最内层亦可按质量乘 $g(s)$ 作几何求和，故 $b_i(h)>0$。例如将 $s\to0$ 时的 $O_h(s^{3-\beta})$ 环上盖带入逐环稿 (6) 中可单独减小的包络常数，逐一截到当前环。最内空源的梯度是一。

### 分离时的两份误差

记 $u=U|_{B_l(i)}$、$v$ 支在 $B_{D s}(i)\setminus B_s(i)$，$l\ll s$，$D$ 固定，$u+v\le h$。有
$$
 \left|\frac{b_i(u+v)}{b_i(u)}-b_i(v)\right|
       \le C_D(l/s)^\gamma a_s\,g(s)Q(v)                            \tag{2}
$$
其中 $\gamma>0$ 可缩小。此处 $a_s$ 无须改成全表的 $e$。

核对这一步。先在原格引用[逐环稿 (2)–(4)](../../20261211-ising-c4-09/cosine/increment.md)及[同根稿 (5)](../../20261211-ising-c4-09/cosine/pairloss.md#两枚窄环)的投影。以 $W_u$ 表归一实指数，$F_u=W_u(\sigma_i-E_u\sigma_i)$，$\Pi$ 为到半径 $s/2$ 的投影，写 $M=\Pi\sigma_i$。磁单位暂取原格。则
$$
   \|\Pi W_u-1\|_\infty\le C (l/s)^{\alpha-p} a_s,\quad
   \|\Pi F_u/b_i(u)-M\|_\infty\le Cg(s)(l/s)^\gamma a_s.
$$
第一式用 $g(s)Q(u)$。第二式按逐环稿 (4) 的证明将内侧中心化读数逐环加回。半径 $z\lesssim l$ 的一项在除去 $g(s)b_i(u)$ 后至多为
$C(z/s)^{\gamma_0} a_z\,(l/z)^{C e^2}$，其中 $\gamma_0$ 为有号首项指数，最后因子用逐环稿 (1)。取 $p<\gamma_0/4$，再取 $e$ 小，几何和即得。可令 $l$ 为二幂半径，或在最后一环只加入该环的子源。原格先令本站场为零，固定有界体窗传递时此一站影响消失。

在距 $v$ 为固定比例 $s$ 的内外两界面上把 $W_v-1$ 投成 $Z$，有 $\|Z\|_\infty\le C_D g(s)Q(v)$，见[小组投影 (5)](../../20261211-ising-c4-09/cosine/packet.md)。写 $P=\Pi W_u-1,\ F=\Pi F_u/b_i(u)$ 与 $c=1+E PZ$。中心化得
$$
     \frac{b_i(u+v)}{b_i(u)}
            =\frac{\ell(F(1+Z))}{c}
                  -\frac{E[F Z]\ell((1+P)(1+Z))}{c^2},
$$
$\ell$ 为原格磁荷泛函。以 $P=0,F=M$ 代入恰得 $b_i(v)$。$\ell(F-M)=0$，各剩余项都有 $Z$ 和至少一个内侧偏差因子。$\ell$ 的代价至多 $C_D/g(s)$。$c$ 有正下盖，由两区相对密度，或用 $e$ 小和上述投影。代回即得 (2)。

另在[同根稿 (1)](../../20261211-ising-c4-09/cosine/pairloss.md)的共同删根律下，令 $Y(u)=e^{-2(P_G(u)-P_D(u))}$，$P$ 为零场归一对数配分，$G,D$ 分别是原图、删根图。$Y$ 随正场增加而非增，$E_*Y(u)=b_i(u)$。由该稿 (2) 的两鬼估计，
$$
     |E_*[Y(u)Y(v)]/b_i(u)- b_i(v)|
             \le C_D(l/s)^\gamma a_s\,g(s)Q(v).                   \tag{3}
$$
事实上两个图上的交叉压强均至多 $C_D g(s)^2Q(u)Q(v)$，故 $Y(u+v)$ 与 $Y(u)Y(v)$ 相差此量级的相对误差。这里 $l/s$ 已小，$g(s)Q(u)\lesssim(l/s)^{\alpha-p}a_s$，并有独立的小量上盖 $C(l/s)^\alpha e$，所以相对误差可直接积分。再用 (2)。

### 给远处小块加上任意背景

为证 (1) 第二行，取 $l$ 为 $d$ 的充分小固定倍，$u=U|_{B_l(i)}$。按 (2) 及 $1-b_i(V)\le C(g(d)Q(V))^2$，有
$$
              b_i(u)-b_i(u+V)\le C b_i(u)a_d\,g(d)Q(V).
$$
后者的单环界用[同根稿 (4) 后](../../20261211-ising-c4-09/cosine/pairloss.md#两枚窄环)。写 $U-u=w_0+w_1$，$w_0$ 在 $B_{16d}(i)$ 内，$w_1$ 在外。按[条件跨项 (1)](../../20261211-ising-c4-09/cosine/conditional.md)保留基场 $u$ 的同一证明，
$$
\begin{aligned}
    b_i(U)-b_i(U+V)
         &\le b_i(u)-b_i(u+V)\\
         &\quad+2[m_{u+V}(i)-m_u(i)]Q(w_0)
                  +2 b_i(u)\,\mathcal I(V,w_1).
\end{aligned}
$$
这里 $m_u(i)$ 表点磁化，$\mathcal I(v,w)=P_G(v+w)-P_G(v)-P_G(w)$。具体沿 $U=u+\lambda(w_0+w_1)$ 与 $sV$ 积分，四点项 $-\kappa_4(i,V,w_0,\ell)$ 由两倍的 $\Gamma_{u+sV}(i,V)b_{\lambda w_0}(w_0)$ 上盖，$w_1$ 项由两倍的 $b_i(u)\Gamma_{sV+\lambda w_1}(V,w_1)$ 上盖。这里用四点不等式后按 GHS 撤去各协方差中不需要的非负源。对 $s,\lambda\in[0,1]$ 积分。点探针可先以小正窗代替。

[双向相对传递 (1)](../../20261211-ising-c4-09/cosine/relative.md)给 $m_{u+V}(i)-m_u(i)\le C b_i(u)g(d)^2 Q(V)$，又 $Q(w_0)\le C a_d/g(d)$。由 GHS 分环及同根稿的交叉压强，$\mathcal I(V,w_1)\le C Q(V)\sum_{s\gtrsim d}g(s)a_s\le C Q(V)g(d)a_d$，此处和按二幂。由 (1) 第一行 $b_i(u)/b_i(U+V)\le\exp(C a_d^2)$，$d\ge r$。这就给第二行。这个估计也适用于 $U,V$ 同时截在任一球内。

## 保留混合三标的系数一

固定 $0<c<1<D$，$U,V$ 支在 $B_{Dr}(i)$，$V$ 在 $B_{cr}(i)$ 外。令 $\rho(i,y,z)=-D^3 Q(0)[\delta_i,\delta_y,\delta_z]$ 表[连续三标核](../../20261211-ising-c4-09/cosine/stretch.md)，重合点只按离开三重对角的连续延拓。核非负，和 $g(\operatorname{diam})^2$ 双向可比。设 $U,V$ 是 $H=U+V\le h$ 的互补限制，写 $T$ 为 $V$ 的那一部分空间。则
$$
 \boxed{\quad
       I_i(U,V)\le \frac12\iint\mathbf1_{\{y\in T\ {\rm 或}\ z\in T\}}
                     \rho(i,y,z)\,d\mu_H(y)d\mu_H(z)
                             +o_{c,D}(\theta^2) .\quad}             \tag{4}
$$
$\theta\downarrow0$，全局 $e$ **只需小到一份固定模型常数**。不要求所有更细层也小到 $\theta$。没有把 $b_i(U)$ 当作常数量级。

取 $0<l\ll s\ll cr$，暂固定两者相对于 $r$ 的比。分 $U=u+g_0+v$，其中 $u$ 在 $B_l(i)$，$g_0$ 在其外至 $B_s(i)$，$v$ 为剩余。按上述共同删根标记，逐根有
$$
 Y(U)-Y(U+V)
 \le (1+C\delta_1)\,Y(u)[Y(v)-Y(v+V)]
                       + C\delta_2 Y(U),                           \tag{5}
$$
其中
$$
 \delta_1=C_{s/r,c,D}(l/s)^{\alpha-p}\theta^2,\qquad
 \delta_2=C_{c,D}(s/r)^{\alpha-p}\theta^2 .
$$
确实 $\log(Y(U+V)/Y(U))-\log(Y(v+V)/Y(v))$ 是两图中 $u+g_0,V$ 在背景 $v$ 下的交叉压强之差乘 $-2$。单图交叉量介于零和无背景同量之间，后者由两鬼及分离上盖至 $C\delta_2$，删图同样适用。于是先提出 $Y(U)$，余下用 $1-Y(v+V)/Y(v)+C\delta_2$ 上盖。$Y(U)\le Y(u+v)\le(1+C\delta_1)Y(u)Y(v)$，由 $u,v$ 的交叉压强界。这就证明 (5)。这里只在有限图、有限场时作除法。

在 (5) 取均值，第一项对 $v,v+V$ 分别用 (3)，再用 $b_i(u)/b_i(U)=1+O_{l/r}(\theta^2)$，见 (1)。同时 $I_i(U,V)=O_c(\theta^2)$，故
$$
 I_i(U,V)
   \le b_i(v)-b_i(v+V)
       + C_{s/r,c,D}(l/s)^\gamma\theta^2
       + C_{c,D}(s/r)^{\alpha-p}\theta^2 + O_{l/r,s/r,c,D}(\theta^4).
$$
在前两项使用[小磁荷组 (2)](../../20261211-ising-c4-09/cosine/packet.md)。由于 $v$ 与 $v+V$ 都在固定宽比的环带，归一磁荷 $O_{s/r,c,D}(\theta)$，可将 $1-b_i$ 换为对应分配的二次式，误差 $o_{s/r,c,D}(\theta^2)$。$\mu_v\ge\mu_{v+V}$ 在 $v$ 上，故相减后只须保留含 $T$ 的混合项，方向为上盖。把 $\mu_{v+V}$ 换回 $\mu_H$ 在这些项中至多付 $C_{c,D}(s/r)^{\alpha-p}\theta^2$，因为删去 $B_s(i)$ 的场只改动 $O((s/r)^{\alpha-p}m)$ 的总变差，混合核至多 $C_c g(r)^2$。依次令 $\theta\downarrow0,\ l/s\downarrow0,\ s/r\downarrow0$ 即得 (4)。

## 连续传递口径

上述有限图步骤可对每个固定有界紧支密度，先用格胞质量乘体磁单位，送自由耗尽、远端、格距极限。$Q$ 按该单位的倒数传递，单点梯度按原格无量纲比传递，$g$ 按体磁单位传递。点梯度也可用[局部代表与逐点近似](../../20261211-ising-c4-09/polar/shell.md)或[奇异源稿 (2)](../../20261211-ising-kac-fold/filament/charge.md)的 $d=3$ 情形。投影与 $E_*Y$ 无须各自在连续体上有指定极限，只需传递上述确定量不等式。对任一固定几何区间内的球，格上的归一磁荷有同一包络乘固定倍，由中心和半径的紧性、球边界零体积和磁荷 $L^1$ 连续。剩余近尺度对每个固定有界密度用 $\|h\|_\infty s^3g(s)$ 及原格滑动幂，远尺度用 $Q(h)g(s)$，都可使两份包络 $e$ 和 $a_s$ 同时保持到固定倍。应用逐环稿时可用格上两倍或四倍截断兼容取整及二幂层。$\theta\to0$ 前这些传递逐表完成，故不要求原格收敛速度。所有上盖与小量均保留所引上游的候选状态。
