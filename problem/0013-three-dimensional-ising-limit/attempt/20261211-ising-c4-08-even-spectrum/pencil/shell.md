# 横频移位给出的五分之六阶法向壳

本端 Lacia。使用[横频消项 (2)–(4)](modulation.md)及全部上游。这里保留误差的量级。固定实际切线的有限轨道窗及原点推进 Gaussian 族中的 $x$。$a,b,k,M,Y,N,H_f$ 的约定同前，$Z=N/a$ 在 $a=0$ 补零。常数可以依赖 $x$ 的测试表示。

## 一致的二阶导数上盖

对每个固定紧区间 $K$，$f\in C_c^\infty(K)$，$A\ge1$，有
$$
 \boxed{\quad
    \|\mathbf1_{\{A\le a\le2A\}} H_f x\|
                   \le C_{x,K} A^{-5/6}\|f''\|_2 .
       \quad}                                                       \tag{1}
$$
对 $f$ 的更高阶导数无一致条件。按谱带求平方和即可得 $H_f x\in\operatorname{Dom}a^s$，$0\le s<5/6$。对 $b^n x$ 亦成立，故 (1) 允许在输出加 $b^n$，其中 $n$ 为任意固定自然数。

以下用 $A=\delta^{-1}$，取 $\delta$ 足够小。先固定一枚积分一的紧支 Gevrey 窗 $\rho$，把支撑取得足够靠近零，使 $\widehat\lambda(s)=-s^2\widehat\rho(s)$ 在 $[1,2]$ 上离零，$\lambda=\rho''$。再固定 $\chi\in C_c^\infty(0,\infty)$，在 $[1,2]$ 为一。写
$$
     V_\delta(f)=\delta^{-3/4}\chi(\delta a)
                               \widehat\lambda(\delta a)H_f x,\qquad
     W_\delta(g)=\chi(\delta a) j_\delta(g).
$$

## 先在外端截断法向能量

在[横频消项 (3)](modulation.md#两次法向分部)允许的横窗族上，
$$
                  V_\delta(f)=R_x W_\delta(f'')+O(\delta^{1/4}).
                                                                    \tag{2}
$$
此处保留未投 $b$ 的 Hilbert 范数。确实该稿 (2) 中两份纵向边项及第一项不分片的真空范数都直接是 $O(\delta^{1/4})$。从扩楔回原点的误差用该稿 (4) 第二行，是 $O(\delta^{3/4})$。局部流换回荷的误差为 $O(\delta^{1/4})$。以上均不用纵向图权。最后将 $\chi(\delta a)$ 送过 $R_x$ 时，只多花费
$$
   \|[\chi(\delta a),R_x]\|\,\|j_\delta(f'')\|
             \le C_\chi\delta\|[a,R_x]\|\,\delta^{-1/4}\|f''\|_2 .
$$
这是 $\chi$ 的 Fourier 积分与一次的群对易估计。因而取真空波的高 $a$ 截断不会把其低 $a$ 端当成可除以 $a$ 的向量。

## 真空波的一致平移模

对任意 $p\ge1$，$g\in C_c^\infty(\mathbb R)$，有
$$
 \left\|R_x W_\delta(e^{ipy}g)-
                      e^{ipZ}R_x W_\delta(g)\right\|
   \le C_x\left[\delta^{1/4}\sqrt p
            +\delta^{3/4}(1+p)\right]
                         \left(\|g\|_2+\|y g\|_2\right).
                                                                    \tag{3}
$$
这里采用与[真空应力稿](../parabola.md#三类独立的质量波)互换 $u,v$ 的适配静止轴。在 $a,k,M$ 上，保持 $v$ 的零旋转仅移 $k$，$N=ia\partial_k$。具体地取 $u$ 向量 $n'$，使动量在 $n'$ 上的值为 $a$，再把 $e$ 换成 $e+(k/a)n'$。后者与动量正交，且随保持 $v$ 的零旋转搬运。$n'$ 投影到静止平面后为 $(a/M)e_z'$，于是 $e$ 的投影是 $e_i'-(k/M)e_z'$。协变搬运三份静止标签时没有剩余旋转，$T_{yy}$ 的系数仍为 $M^2 U+Mk V+k^2 W$。$U,V,W$ 是固定的标签系数，允许分别在各质量谱上读，以下用有限轨道窗给出的 $dM$ 上盖。这也可由原适配轴与互换后轴间的正交变换直接得到，不使用实际网的额外反射。

令
$$
 m_\delta(b)=b\int e^{ibv}\theta(v/\delta)\zeta(\delta v)\,dv .
$$
一次分部后可见 $|m_\delta(b)|+|b m_\delta'(b)|\le C$。在上述坐标中 $b=(M^2+k^2)/(2a)$，$db/b$ 的积分换为 $da/a$。忽略固定归一因子，$W_\delta(g)$ 的各系数等于
$$
  \delta^{1/4}\chi(\delta a)\,\delta a\,\widehat\rho(\delta a)
               \widehat g(k)\, Q_\delta(a,M,k),\qquad
   Q_\delta=m_\delta(b)\frac{M^2 U+Mk V+k^2 W}{M^2+k^2}.
$$
因此
$$
     |Q_\delta|\le C,\qquad |\partial_k Q_\delta|\le C/M .
$$
平移后取两份在同一 $k$ 上的系数，$\widehat g(k)$ 不变，$Q_\delta$ 的差至多 $C\min(1,p/M)$。对 $M>0$ 积分该上盖的平方仅付 $C p$，对 $a$ 的 $da/a$ 积分局限在固定倍率壳。这给 (3) 中的第一项。

为把 $e^{ipZ}$ 移过 $R_x$，先从 $W_\delta(g)$ 去掉 $M<1$。所去范数至多 $C\delta^{1/4}\|g\|_2$，这里只用 $Q_\delta$ 一致有界。余下记作 $w$，则
$$
       \|w\|+\|Zw\|
                \le C\delta^{-1/4}(\|g\|_2+\|yg\|_2).
$$
确实对 $\widehat g$ 的导数用[横频消项 (4)](modulation.md#两次法向分部)的未加权估计，对 $Q_\delta$ 的导数可直接积 $M^{-2}$。$w,Zw$ 都支在 $c/\delta\le a\le C/\delta$。由[高法向动量的换位](modulation.md#高法向动量的换位)中高带的 Duhamel 积分和低带的隔带界，
$$
      \|[e^{ipZ},R_x]w\|
          \le C_x\delta(1+p)(\|w\|+\|Zw\|).
$$
这就证得 (3)。特别是此处只对真空输入使用静止标签，输出可有任意自旋。

## 只按二次范数付一阶图

对任意光滑紧支 $r$，
$$
        \|\sqrt a H_r x\|\le C_x(\|r'\|_2+\|r\|_\infty).
                                                                    \tag{4}
$$
实 $r$ 时用[法向图的乘子估计](../../20261211-ising-c4-03-even-channel/segment/normal.md#高推进谱)中同一二重对易子等式，
$$
 \|\sqrt a H_r x\|^2
       =\Re\langle ax,H_r^2 x\rangle
                +\tfrac12\langle x,bG_{(r')^2}x\rangle .
$$
前项由 $\|r\|_\infty^2\|ax\|\|b^2 x\|$ 控制。后项在 $b>0$ 上将 $Y$ 和内部位置概率同时对角化。在内部共同谱固定时，将 $\sqrt b x$ 对 $Y$ 的平方范数密度取上确界，可由其 $H^1(dY)$ 范数平方控制。其余变量积分后至多为 $C(\|\sqrt b x\|^2+\|k\sqrt b x\|^2)$。这就能把位置概率中的 $(r')^2$ 按 Lebesgue 积分，给 (4)。复窗取实虚两部即可。

## 在横频低带上精确取两次原函数

归一化 $\|f''\|_2=1$，则 $\|f'\|_2+\|f\|_2+\|f\|_\infty\le C_K$。取
$$
                   P=\delta^{-1/3},\qquad p=3P .
$$
取 $\beta\in C_c^\infty(-1,1)$ 在零附近为一，$D=-i\partial_y$。令 $r=\beta(D/P)f$，$g=r''$，取 $r_+$ 满足
$$
        \widehat r_+(k)=-k^{-2}\widehat g(k-p).
$$
因右侧支在 $2P\le k\le4P$，这给 $r_+''=e^{ipy}g$。两份 $r_+,f-r$ 都满足
$$
     \|\,\cdot\,\|_2\le CP^{-2},\qquad
     \|(\,\cdot\,)'\|_2\le CP^{-1},\qquad
     \|\,\cdot\,\|_\infty\le CP^{-3/2}.
$$
最后一项用一维插值。两份 $r,r_+$ 在 $K$ 的任一固定正邻域外，任意固定阶导数的 $L^2$ 与一致范数均为 $O_n(P^{-n})$，$n$ 任意。第一份用 $\beta(D/P)$ 的迅降卷积核，第二份先提取 $e^{ipy}$，再用尺度一乘子 $-\beta(s)/(3+s)^2$ 的卷积作用在 $P^{-2}f''$ 上即可。

取固定紧支光滑 $\gamma$ 在 $K$ 的一枚正邻域为一。于是 $r_0=\gamma r,\ r_1=\gamma r_+$ 属于 (2) 允许的有界族，各阶导数上盖只花固定的 $P$ 幂，且
$$
         \|r_1''-e^{ipy}r_0''\|_2=O_n(P^{-n}).
$$
由 (4)，$\|V_\delta(f-r_0)\|+\|V_\delta(r_1)\|\le C\delta^{-1/4}/P$。现将 (2) 用于 $r_0,r_1$，再用 (3) 和 $\|W_\delta\|_{L^2\to\mathcal H}\le C\delta^{-1/4}$。由于 $e^{ipZ}$ 是幺正的，得到
$$
    \|V_\delta(f)\|
       \le C_{x,K}\left(
          \delta^{-1/4}/P+\delta^{1/4}\sqrt P+
                   \delta^{3/4}P+\delta^{1/4}\right)
       \le C_{x,K}\delta^{1/12}.
$$
恢复 $\delta^{3/4}$ 并在所取壳上除去法向窗，证 (1)。证明中只在 $r_0,r_1$ 使用紧流的高阶涂抹半范数。

## 质量和位置的读数

在固定正紧 $b$ 带 $I$ 上，记 $z=\mathbf1_{\{b\in I\}}x$，$K_*=\sqrt{2ab}$。对支在 $K$ 且 $\|f''\|_2\le p^2$ 的剖面，$p\ge2$，由 (1) 在 $a$ 上求壳尾，
$$
    \boxed{\quad
       p^{-1}\|\mathbf1_{\{K_*>R p^{3/2}\}}K_* G_f z\|
                         \le C_{z,K}R^{-2/3}
                           \qquad(R\ge1).
      \quad}                                                       \tag{5}
$$
门槛是 $p^{3/2}$。这批 $z$ 的复张成在带内稠密，与[对数 Gaussian 稿](../../20261211-ising-c4-03-even-channel/segment/power.md#带推进乘子的单壳估计)相同。

例如在内部位置的共同谱中，几乎每个标量概率 $\nu$ 满足
$$
        \nu(J)>0\quad\Longrightarrow\quad
           \nu|_J\ \text{不能有 }L^2_{\rm loc}(J)\text{ 密度}
                          \qquad(J\text{ 开区间}).                  \tag{6}
$$
具体用[短集合稿 (1)–(4)](../../20261211-ising-c4-03-even-channel/segment/small.md#短集合)的实原函数论证。固定实光滑紧窗 $h$，取 $f$ 为 $h(y)e^{ipy}$ 的实部或虚部，常数允许依赖 $h$。以 $A_f=G_f,\ \Gamma_f=G_{(f')^2}$，令
$$
         X=p^{-2}\langle z,\psi'(A_f)\Gamma_f z\rangle ,
       \qquad 0\le\psi'\le1,\qquad \|\psi\|_\infty\le2t/\sqrt p .
$$
用 (5) 的门槛拆开能量内积，低带付 $C Rt$，高带用 (5)，得到
$$
              X\le C_{z,h}\left(Rt+
                           R^{-2/3}(X^{1/2}+t/p^{3/2})\right).
$$
取 $R=t^{-3/7}$ 并吸收 $X^{1/2}$，即 $X\le C_{z,h}t^{4/7}$。令 $\psi'$ 在任一长 $t/\sqrt p$ 的区间为一。对实虚部应用上述估计，再用两份 $\Gamma_f$ 的和不小于 $p^2G_{h^2}$，得完整位置读数 $m_p=G_{h e^{ipy}}$ 满足
$$
  \langle z,\mathbf1_{\{|m_p|\le t/\sqrt p\}}G_{h^2}z\rangle
                     \le C_{z,h} t^{4/7}\qquad(0<t<1/2).
$$
常数吸收区间长度中的二。对任意固定带内向量，稠密性给该上盖在 $t\downarrow0$ 时一致趋零。对 $2^j\le p\le2^{j+1}$ 用 $dp/p$ 平均，如短集合稿 (4)，推出在 $G_{h^2}>0$ 处
$\int_{2^j}^{2^{j+1}}|m_p|^2\,dp$ 几乎处处不趋零。对可数覆盖窗同时使用，完整位置的任何正质量开区间都不可能有局部平方可积密度，否则 Plancherel 给出矛盾。存在这样区间的事件在平移下不变，由完整位置 $Y+x$ 传回内部位置即得 (6)。

**范围。** (6) 没有排除奇异连续的读数或不局部平方可积的绝对连续读数。到达壳幂一还须消去 (3) 中 $M\lesssim p$ 对真空移频模的贡献。

## 平移频带的一致性

实际上 (1)、(5) 中的支撑 $K$ 可换成 $c+K$，常数独立于 $c\in\mathbb R$。因此可任意固定光滑紧窗 $h$，对
$$
    h(y-c)e^{ip(y-c)},\qquad
    h(y-c)\cos(p(y-c)),\qquad h(y-c)\sin(p(y-c))
$$
在全部 $p\ge2$、全部 $c$ 上一致用 (5)。固定实 $h$ 时后两项的 $\Gamma$ 之和正是完整位置概率 $\rho_{\rm pos}$ 对
$|h'(\,\cdot-c)|^2+p^2|h(\,\cdot-c)|^2$ 的读数。这一处等号只需有限窗的 $K_*^2$ 二重对易子。稠密族可取[对数 Gaussian 稿](../../20261211-ising-c4-03-even-channel/segment/power.md#带推进乘子的单壳估计)的全部 $z$ 之有限复张成，并允许有界中心乘子。不要求其常数在单位球一致。

证明如下。先将分频构造中的 $\gamma$ 也随 $c$ 平移。所有范数上盖和 (4) 都不变，(2) 的代价也不变。后一点是因为纵向尾和各真空波上盖只用横向 Fourier 模，推进不微分横窗。紧流的能量图界中横向若从原点移到 $c$，先用真实横向平移作幺正共轭，该群与平移能量强对易，因此固定阶涂抹半范数可始终在移回后的测试上取。

记 $\eta=1/48$。若 $|c|>\delta^{-1/2-\eta}$，在原点推进积分内截至 $|r|\le\eta\log(1/\delta)$。截后的局域算子 $A_0$ 支在 $|u|+|v|\le C\delta^{-\eta}$，横向位置有固定上盖。截去部分的任意固定平移图范数是 $O_n(\delta^n)$，任意 $n$。由
$$
           2|\Delta u\,\Delta v|\le C\delta^{-1-\eta}
                      \ <\ |\Delta y|^2
$$
可知 $A_0$ 与横窗 $r_0$ 对应的整枚紧流 $A_\delta(r_0,\lambda)$ 类空。将该流通过 $A_0$ 后只需真空估计
$\|A_\delta(r_0,\lambda)\Omega\|\le C\delta$，由 $T_{vv}$ 的 $b^2$ 因子及 $b=\delta B$ 换元即得。截尾支付同一紧流平移图界，故[局域性 (5)](../normal/local.md#小尺度的局部流)给 $\|V_\delta(r_0)\|\le C\delta^{1/4}$。还余的横向高带仍用 (4)。

设 $|c|\le\delta^{-1/2-\eta}$。要在 (3) 中避免支付 $|c|\delta^{3/4}p$，用 $D_0=\delta^{-\eta}$，$\Pi_d=\mathbf1_{\{b\le d\}}$。因 $b$ 与 $H_f,a$ 强对易，$x$ 在 $b$ 的各次域中，
$$
      \|(1-\Pi_{D_0})V_\delta(r_0)\|
           \le C_n \delta^{-3/4}D_0^{-n},
$$
取 $n$ 充分大即可。沿用 (3) 的 $w$，此处 $g=r_0''$，且 $p=3\delta^{-1/3}$。仍记 $E=\mathbf1_{\{a\ge c_*/(2\delta)\}}$，其中 $c_*>0$ 是 $\chi$ 支撑下界。对 $|t|\le p$，在 $E$ 上 $e^{itZ}$ 保持 $a$，只将 $\sqrt b$ 改动至多 $|t|\sqrt{\delta/c_*}$。所以
$$
      \Pi_{2D_0} E e^{itZ}
              =\Pi_{2D_0} E e^{itZ}\Pi_{4D_0},\qquad
      \|(1+b)^{-1} e^{itZ} E u\|
                     \le C\|(1+b)^{-1} E u\|.
$$
这里的第一个恒等式在 $\delta$ 充分小时使用。

由[真空两种权 (4)](modulation.md#两次法向分部)与 $Q_\delta$ 导数界，
$$
         \|(1+b)^{-1} w\|+\|(1+b)^{-1}Zw\|
                              \le C(1+|c|).
$$
$[N,R_x]$、$[a,R_x]$ 与 $b$ 的交换子均有界，因而在 $(1+b)^{-1}$ 权下有界。在上述高带对易式中先把 $E e^{i(p-t)Z}$ 放在 $\Pi_{2D_0}$ 之后，再在 $\Pi_{4D_0}$ 上支付权。Duhamel 积分就给
$$
     \|\Pi_{2D_0} E[e^{ipZ},R_x]w\|
            \le C_x\delta p D_0(1+|c|)
                     \le C_x\delta^{1/8}.
$$
$M<1$ 和 $Q_\delta$ 平移差本来就只用 $\|g\|_2$。于是用 (2) 两次，结合
$\|\Pi_{D_0} V_\delta(r_0)\|\le
  \|\Pi_{2D_0} E e^{ipZ} V_\delta(r_0)\|$
即可照前证得 (1)。再求壳尾得 (5)，平移一致性成立。

## 中心标签可变的横窗

在 $0\le t\le1$ 的中心窗上，取可测的 $t\mapsto f_t\in C_c^\infty(K)$，$L=\operatorname{ess\,sup}_t\|f_t''\|_2<\infty$，以 $H_{f_\bullet}$ 表逐截面的荷。则
$$
          \boxed{\quad
            \|\mathbf1_{\{A\le a\le2A\}} H_{f_\bullet}x\|
                       \le C_{x,K} A^{-5/6} L .
                    \quad}                                         \tag{7}
$$
特别允许 $f_t(y)=f(e^t y)$，此时 $L\le e^{3/2}\|f''\|_2$，支撑用各 $e^{-t}K$ 的共同紧包。相应的 (5) 与[奇异性稿 (3)](../normal/singular.md#单窗的能量估计)直接按壳求和。

先取有限值简单族，归一化 $L\le1$。所有分频、涂抹和两次原函数都在各中心片内实施。有限窗通量对含中心乘子的两端成立，所以简单族仍满足同样的实交换恒等式。Tomita 关系和两种代表在整窗上使用一次。推进不动中心标签，Gevrey 估计只要在涂抹时有统一的支撑及固定阶导数界，分频后的 $r_0,r_1$ 已满足。对局部流的能量图界用各中心片限制后的算子范数上确界，各片作用的输入是 $x$ 在该片的分量，正交相加不会出现片数代价。对 (4) 在 $Y$ 的 Sobolev 上盖中先逐截面付 $\|r_t'\|_2^2$，再取该量的上确界。

须另说明所有**真空波**的二次范数。按[有限窗质量稿 (3) 之前的累积上盖](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)，在每一截面及每种偏振 $i$ 都有 $\rho_{i,X_t}([0,T])\le CT$。故任意非负递减上盖 $d$ 满足
$$
             \int d(M)\,d\rho_{i,X_t}(M)
                         \le C\int_0^\infty d(M)\,dM ,
$$
由层饼积分即得。在 $db\,dk\,d\rho_{i,X_t}(M)/b$ 上，先以 $(1+\delta a)^{-n}$ 吸收应力系数中的 $\delta a$ 幂，再用 $(1+\delta M^2/(2b))^{-n'}$ 的递减界。这样 [消项稿 (2)–(4)](modulation.md#两次法向分部)的边项、未分片真空波、带权与未加权真空波和局域化的 $T_{vv}$ 远尾仍逐截面成立。各份 $k$ 积分只付该截面的横窗二次范数。紧流恢复中的粗略定阶估计也可如此处理，所需固定高导数上盖仅用于 $r_0,r_1$。改为 $da\,dk\,d\rho_{i,X_t}(M)/a$ 后，(3) 中平移差的平方上盖是 $C\min(1,p/M)^2$，$M<1$ 用指标，余下 $\partial_k Q_\delta$ 的平方用 $C\min(1,M^{-2})$。三者均递减，仍可**先**对质量积分，再逐截面对 $k$ 用 Plancherel，最后对 $t$ 积分。这里没有用 $\sup_t|\widehat f_t(k)|$ 的二次范数，也没有给单截面假定质量密度。

故 (7) 在简单族上有与片数无关的常数。共同紧支与 $L$ 上盖使横窗在一致范数下全有界，可从原非例外值域内选有限网，按最近点得到简单族，保持同一二阶导数上盖。由 $\|H_g w\|\le\|g\|_\infty\|b w\|$ 对固定 $A$ 取极限即得 (7)。
