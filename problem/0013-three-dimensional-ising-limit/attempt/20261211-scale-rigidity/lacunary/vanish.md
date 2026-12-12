# 权重变化作用在磁端的零长度源上

固定题定模型任一实际切线 $X$。采用[放大剖面 (1)–(6)](growing.md)、[交换子差 (1)–(5)](reweight.md)、02 [角除法和远位置加强 (1)–(5)][angular]、06 [远位置尾 (2)][far]、t16w [非零横频 (2)][spin]及各自上游。后两节再用 07 [局部推进的内部表达][boost]、t16w [内部表达 (9) 后][turn]和[负转移 (1)、(5)][negative]的候选输入。这里取有理预解近似，先读单条切线的质量负图，再读任意一份严格降纵动量的磁场作用后的配对。

## 单磁源

记 $D=(1+M^2)^{1/2}$，$\delta=\beta-1/2<1/4$，$h_X(B)^2=K_X(1/B)/B$。对 $g$ 实光滑紧支、$\int g=0$，仍用[纯权重稿](reweight.md)的 $L_g$。设
$$
          \Phi_B=I[B^2/(m^2+B^2)],\qquad B\ge2 .
$$
对每个 $\delta<r<1$ 有某个 $\nu>0$ 使
$$
       \boxed{\qquad
          \|D^{-r} L_g\Phi_B\|\le C_{r,g} B^{-\nu}.
         \qquad}                                                     \tag{1}
$$
这里 $r$ 可取在 $(\delta,1-\beta)$，后续正是用这段。常数在固定横窗盒中只需有限阶测试半范数。未把 $I1$ 当作两个未正则化生成元的共同域向量。

## 小质量侧

以下先只用独立于[放大稿](growing.md)的估计。设 $U_y=I[(m^2+y^2)^{-1}]$，$y$ 留在正紧段，各结论也可用于 $\partial_y^k U_y$，$k$ 任意固定。用 02 [远位置加强 (5)][angular]及 06 [远位置尾 (2)][far]，取
$$
            1/4<\gamma<\gamma_1<
                   (\gamma_{\rm far}-2)/2 .
$$
记 $P=|S|/D^2$，此处不再用 $P$ 表应力质量。则
$$
 \boxed{\quad
   \|D^{-2}\mathcal J (G_q-1)U_y\|
               \le C |q|^{1+\gamma},\quad 0<|q|\le1,\qquad
     G_q=\mu(e^{iqx}) .
       \quad}                                                       \tag{2}
$$
只需估计 $P D(G_q-1)U_y$。取 $0<q<1/2$，负号由反射。所引角稿给
$$
      \|D(G_q-1+q^2\Lambda^2/2)U_y\|\le C q^{2+\gamma_1},
           \qquad \|D P^{\gamma_1}\Lambda^2 U_y\|\le C .
$$
第二式先把该稿 (2) 的尾幂取到严格大于 $\gamma_1$ 再积分。在 $P\le L_q=C_0\log(2/q)/q$ 上用这两项，得
$$
    \|\mathbf1_{P\le L_q}P D(G_q-1)U_y\|
         \le C(L_q q^{2+\gamma_1}+q^2 L_q^{1-\gamma_1}).
$$
余下 $P\ge L_q$，用同稿 (3) 以后的除法，任一 $T\ge L_q$ 在 $P\ge T$ 的 $D(G_q-1)U_y$ 尾至多 $C q^{-K}e^{-c T q}$。固定 $C_0$ 足够大，二幂求和得任意预定小量 $O(q^3)$。$q$ 离零的余段及 $q\ge1$ 由 t16w [非零横频 (2)][spin]给固定多项式上盖。其大端指数可对所有固定阶 $y$ 导数取同一值，因该稿用共同复盘的 Cauchy 估计。证 (2)。

记 $g_B=B^2g(\cdot/B)$ 和 $T_B=B^3T_g(\cdot/B)$。$\mathcal J U_y=0$，故将 (2) 对 $B^3\widehat g(Bq)$ 积分给
$$
                 \|D^{-2}\mathcal J \mu(g_B)U_y\|
                                           \le C B^{1-\gamma}.
$$
又 $T_B''(0)=0$，由同一份 $D$ 图上的二阶小 $q$ 式对 $B^4\widehat T_g(Bq)$ 积分得
$$
         \|D(\mu(T_B)-T_B(0))U_y\|\le C B^{1-\gamma}.
$$
因此
$$
           \|D^{-2} L_{g_B}U_y\|\le C B^{1-\gamma} ,                \tag{3}
$$
其中质量平方交换子用
$[M^2,\mu(T_B)]U_y=(M^2+y^2)(\mu(T_B)-T_B(0))U_y$。
上式的导数版也给[放大剖面末段](growing.md#较大应力质量)用的粗幂界，不依赖该稿 (1)。

## 两段拼接

在 $X^{[B]}=X_{[1/B]}$ 的单位，内部质量、长度分别变为 $M/B,\ B\Lambda$，静止自旋不变，单磁嵌入为 $I^{[B]}f=I[f(\cdot/B)]/h_X(B)$，由磁二点换元。故将向量搬到新单位后，
$$
        \Phi_B=h_X(B)U_1^{[B]},\qquad
        L_g\Phi_B=B^{-1}h_X(B)\,L_{g_B}^{[B]}U_1^{[B]} .
$$
第二式中 $\mathcal J$ 换回原单位付 $B$，$M^2$ 付 $B^2$，而两枚剖面分别取出 $B^{-2},B^{-3}$。以下省略新单位上标，保留原负图 $(1+B^2M^2)^{-r/2}$。取 $0<2\sigma_0<\gamma-\delta$。在 $M\le2B^{\sigma_0}$ 用 (3)，连同 $h_X(B)\le C B^\delta$，原 (1) 左端这一段至多 $CB^{\delta-\gamma+2\sigma_0}$。在 $M\asymp L\ge B^{\sigma_0}$ 按[放大稿 (1)](growing.md)，每段至多
$$
                 C_\epsilon B^{\delta-r+\epsilon}
                                       L^{\delta-r+\epsilon}.
$$
取 $0<\epsilon<r-\delta$ 后可和且有严格的负幂，得 (1)。

## 外部速度及降频配对

取 $2du\,dv-dY^2$，平移相位 $au+bv-kY$，$2ab=M^2+k^2$，$Y=i\partial_k$。在 $Y$ 表示有 $k=-i\partial_Y$。写 $E=1+a+b,\ H_g=b G_g(Y)$，其中
$G_g(Y)=\mu(g(Y+x))$。$N$ 在本节是反向零旋转，$B_{\rm L}=-ib\partial_b$。取
$$
        \mathcal D_g=[N,H_g]-[a,H_{T_g}],\qquad
        \psi\in C_c^\infty((0,\infty)\times\mathbb R),\qquad
        W_B(b,Y)=\psi(b,Y)\Phi_B .
$$
此处 $\mathcal D_g$ 只按 07 [内部展开][boost]和 t16w [反向旋转][turn]，将各项求导移到平滑槽后取分布。无需 $W_B$ 在 $a$ 的算子域中。对 $\delta<r<1$ 有
$$
  \boxed{\qquad
       \mathcal D_g W_B
             \ \longrightarrow\
             b g'(Y)(\partial_b\psi)(b,Y)\,I1
                        \qquad\text{于 }(\operatorname{Dom}E^{r/2})^* .
        \qquad}                                                      \tag{4}
$$
两端按 $E^{-r/2}$ 乘后取通常二次范数。收敛有严格幂速率。

核对公式。令 $g_Y(x)=g(Y+x)$，$T_{g_Y}(x)=T_g(Y+x)-Yg(Y+x)$。07 的
$$
   [\mathcal J,G_g(Y)]+\tfrac12[M^2+k^2,YG_g(Y)-G_{T_g}(Y)]
                   +i\{k,G_g(Y)\}+i G_{g'}(Y) B_{\rm L}
$$
是 $\mathcal D_g$。把 $k^2$ 的交换子用乘法求导展开，得
$$
 \begin{aligned}
     \mathcal D_g W_B
      ={}&\psi L_{g_Y}\Phi_B+b(\partial_b\psi)G_{g'}(Y)\Phi_B\\
          &+(\partial_Y\psi)\mu(xg'(Y+x))\Phi_B
              +\tfrac12\psi\,\mu(xg''(Y+x))\Phi_B .
 \end{aligned}                                                       \tag{5}
$$
此式也可先以紧 $b,k$、正紧质量带和有限自旋上的测试作分部。剖面在内部质量图连续，$\Phi_B$ 在一阶质量图中，未移槽的 $\mathcal J G_g$ 项由 02 [任意横窗][profile]或 (2) 在相应负图读。因而在这些测试上分离变量、平移横窗、再取强导数均合法。右边按下列估计给出负图连续延拓。

在 $b$ 正紧带中 $E\ge c D^2$，且 $E,D$ 强对易，故首项由 (1) 对紧集 $Y$ 的平移一致趋零。第二项将 $G_{g'}(Y)$ 换成 $g'(Y)$ 的误差和最后两项在普通范数中均由 $C\|\Lambda^2\Phi_B\|\le C B^{-2+\delta}$ 支付，使用质心零与二阶 Taylor 界。最后 $D^{-r}\Phi_B\to D^{-r} I1$，在高质量段按磁谱累计幂、低段按 $|1-B^2/(B^2+m^2)|\le m^2/B^2$ 求和即得严格幂。这证明 (4)。

现在取 $r\in(\delta,1-\beta)$。若 $T_l$ 为 t16w [严格降纵动量磁窗 (1)、(5)][negative]，$\mathbf1_{b\le R_0}\xi=\xi$，$\xi\in\operatorname{Dom} E^{1/2}$，则
$$
 \boxed{\qquad
       \langle T_l\xi,\mathcal D_g W_B\rangle
                   \longrightarrow
               \langle T_l\xi,b g'(Y)(\partial_b\psi)\,I1\rangle .
       \qquad}                                                       \tag{6}
$$
误差由 $C B^{-\nu'}\|E^{1/2}\xi\|$ 控制，某个 $\nu'>0$。确实 $r/2<(1-\beta)/2$，故 $E^{r/2}T_l\xi$ 有该图上盖。这里保留严格负的转移与有限的 $R_0$，不要求先给 $\xi$ 施加热核。

**限制**　上式把权重变化放在单磁一侧。未将 $\mathcal D_g$ 穿过 $T_l$，也没有对一般输入证明自伴或反自伴实现。若另一端为逆质量迹真空波，应先留其质量窗或按 t16w [内段负转移][inside]所允许的长度截断使用。

[angular]: ../../20261211-ising-c4-02-entropy/front/angular.md
[far]: ../../20261211-c4-06-exterior-response/recovery/far.md
[spin]: ../../20261211-conformal-locality/marginal/rotation.md#乘子波的自旋图
[boost]: ../../20261211-ising-c4-07-radial-comparison/wave/boost.md
[turn]: ../../20261211-conformal-locality/shellflux/turn.md#内部表达
[negative]: ../../20261211-conformal-locality/marginal/negative.md
[profile]: ../../20261211-ising-c4-02-entropy/pencil/profile.md
[inside]: ../../20261211-conformal-locality/marginal/binary.md#把调和波放在输入槽
