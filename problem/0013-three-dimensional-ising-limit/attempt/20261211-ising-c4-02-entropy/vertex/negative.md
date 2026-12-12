# 固定盘的模对数负端

Lacia，ising-max-02。三维最近邻单位耦合、精确临界、零场无限自由态 Ising 的实际磁切线，增广网。使用[反向条带 (2)](strip.md)（14551fb6）、[盘与两荷 (1)–(4)](window.md)的坐标、[反向零旋转 (1)–(5)](tilt.md)、[每段非零 (1)–(4)](shell.md)（3ff18ddbb704）和[正磁权 (1)–(2)](weight.md)（06409bcd094c）所列候选前提。先给一个单向支撑结论。它不要求相切盘与截锥交相等，不需让盘半径趋于无穷。

## 反向荷的下端给出盘模能量的负端

$W,D=D_1$ 取切楔和固定直径一相切盘，$B$ 取反向二次荷，均按[两个投影](hankel.md)。记 $K_O=-\log\Delta_O/(2\pi)$，$U_O(s)=e^{is K_O}$。固定 $0<\lambda<b_*$。对任意正整数 $N$，$l=2N+3$，若 $\mathbf1_{B\ge b_*}w=w$，则
$$
 \boxed{\quad
    \|\mathbf1_{K_D\ge-\lambda e^s} U_W(s)w\|
            \le C_{\lambda,b_*,N}e^{-Ns}\|(1+|K_W|)^l w\|,
                 \qquad s\ge1 .
  \quad}                                                            \tag{1}
$$
方向由 $\Delta_D^{1/2}=e^{-\pi K_D}$ 固定。无需对 $w$ 取盘模图范数。实际上可用 $B$ 的任意有正下端的闭谱段。

取任意单位向量 $v$，其 $K_D$ 谱在 $[-\lambda e^s,\infty)$。令 $L=\lambda e^s$，在下条带作
$$
 F(z)=\langle w,U_{W,D}(z)e^{-iz K_D}v\rangle,\qquad
       U_{W,D}(z)=e^{-iz K_W}e^{iz K_D}
$$
后式按嵌套乘子读。若 $z=t-iu$，第二因子作用在 $v$ 上至多 $e^{Lu}$，真实边上 $F(t)=\langle w,U_W(-t)v\rangle$。因此由反向条带的左因子
$$
        |F(t-iu)|\le \|w\|\exp\{Lu-b_*e^t\sin u\}.                  \tag{2}
$$
选一个只依赖 $\lambda,b_*$ 的 $\delta\in(0,1)$，使 $b_*e^{-\delta}\sin(\delta)/\delta>\lambda$。在 $|t-s|\le\delta,\ 0<u\le\delta$，(2) 给 $\|w\|e^{-c e^s u}$。实边界导数至 $l$ 阶只需 $w$ 的楔图，因第二槽的两个盘酉已相消。在小一半的矩形中至 $l-1$ 阶导数有同一图上盖。沿用条带稿的 Cauchy 证明即可，此处围矩形，实边积分分部时端点离开所用区域，竖边也有 (2) 的界。在 $s-i e^{-s/2}$ 取半径 $e^{-s/2}/2$ 的圆，Cauchy 给各固定阶导数任意幂小。向 $s$ 作 Taylor 得 (1)，因 $v$ 可取遍指定谱带。小的有界 $s$ 段用普通范数。证明没有在谱上施用任意阶 $K_D$。

## 一枚与判别尺度无关的波

固定每条切线的同一份构造
$$
  \psi_X=e^{-a}\Pi_X\,\sqrt2 A_X e^{-a-b}\Phi_X,\qquad
  2ab=k^2+M^2,\qquad A_X=b(Y_+^2+\Lambda^2)/\sqrt2 .
$$
$\Pi_X$ 是整份物理单磁投影。这里的 $Y_+$ 为横质心。令 $K_D^-=(-K_D)_+$，仅为自伴谱演算，不表示相反的盘。给任意 $R_i\to\infty,\ X_i$ 可变，若 $(X_i)_{R_i}\to Y$，则
$$
 \boxed{\quad
     \liminf_i
       \frac{\|\mathbf1_{K_D^->\lambda R_i^2}\psi_{X_i}\|^2}
            {K_{X_i}(R_i)}
          \ \ge
     \mathcal Q_\lambda(Y):=\int_{n^2>\sqrt2\lambda a}
                       |\widehat F_Y(a,n,m)|^2\,da\,dn\,d\rho_Y(m).
       \quad}                                                       \tag{3}
$$
$F_Y$ 是[每段稿 (3)](shell.md)的无截止磁振幅，$n$ 为 $k/a$ 的 Fourier 频率。每个固定 $\lambda>0$，$\mathcal Q_\lambda(Y)$ 为零等价于 $Y$ **全场律**伸缩固定。右侧按正内盒取上确界，允许无穷。这里的左侧是先作磁投影再取盘模能量，未交换二者。

证明。把 $Y_i=(X_i)_{R_i}$ 上固定的单磁测试 $w(a,n,m)$ 搬到 $X_i$。令 $W_i$ 为[盘误差稿](window.md)在 $c=1/R_i$ 的酉。取 $w$ 光滑紧支于 $a,m>0,\ n^2>\sqrt2 b_* a$；为记号方便在每份磁谱上用同一测试函数。$W_i w$ 的 $n$ 被放大 $R_i$，$a$ 不变。令 $s=2\log R_i$，则
$$
           \widetilde w_i=U_W(-s)W_i w,\qquad
           \mathbf1_{B\ge b_*}\widetilde w_i=\widetilde w_i .
$$
事实上 $W_i w$ 由 $B\ge n^2/(\sqrt2 a)$ 得 $B\ge b_* R_i^2$，且 $U_W(s)B U_W(-s)=e^{-s}B$。楔图范数等于原测试的楔图范数，因单位换元和推进保持 $K_W$。所有这些范数一致有界。用 (1) 得
$$
      \|\mathbf1_{K_D^-\le\lambda R_i^2}W_i w\|=O_N(R_i^{-2N}).
$$
盘在各 $X_i$ 上都取直径一。这一步不把盘随 $W_i$ 变换。由[全带稿的换元与变化切线](shell.md#变化切线)，
$$
   \frac{\langle W_i w,\psi_{X_i}\rangle}{g_{X_i}(R_i)}
                         \longrightarrow\langle w,\widehat F_Y\rangle .
$$
等价地，搬回得到 $e^{-b/R_i^2} F_{Y_i}$。在 $a,m$ 正紧、$n$ 离零的测试上，大 $b$ 尾由 $k/a$ 的快降吸收，有限带用热波和长度乘子的传递。由 $g_{X_i}(R_i)\gtrsim R_i^{-\beta}$，低盘谱误差可略。又 $\|W_i w\|\to\|w\|_Y$，故取测试上确界并令 $b_*\downarrow\lambda$ 得 (3)。若 $\mathcal Q_\lambda(Y)=0$，在 $a,m$ 的每枚正紧盒上，$|n|$ 足够大时 $\widehat F_Y$ 为零。由每段稿的逐盒解析性，所有 $n\ne0$ 消失，故 $Y$ 固定；反向由固定时 $F_Y$ 与 $k/a$ 无关即得。

## 以分数阶测试

任取[正磁权](../weight.md) $\pi$，指数 $d\in(1/2,3/4)$。对所有 $\lambda>0$ 有
$$
 \boxed{\quad
    \liminf_{R\to\infty}
        R^{2d}\int\|\mathbf1_{K_D^->\lambda R^2}\psi_X\|^2\,d\pi(X)
                       \ \ge\ \int\mathcal Q_\lambda\,d\pi .
     \quad}                                                         \tag{4}
$$
对 $X=Y_{1/R}$ 用 (3)，由正磁权换元和 Fatou 得证。右侧的下半连续性由测试上确界给出。左侧按各中心上的可测谱族，模谱投影可由图投影的 Borel 演算读取。若该权支撑未全固定，对直积分的 $K_D^-$ 和 $\psi$ 有
$$
     \liminf_{T\to\infty}
       \frac{\|(\min(K_D^-,T))^{d/2}\psi\|^2}{\log T}>0 .
                                                                    \tag{5}
$$
这是 (4) 取 $\lambda=1$，再对 $d\,t^{d-1}\mathbf1_{K_D^->t}$ 作层积分。因而只须有 $o(\log T)$ 的一列上盖即可固定该权支撑。未覆盖此支撑以外的切线。

对全族，更直接的充分条件为某条 $R_i\to\infty$ 上
$$
   \sup_X\|\mathbf1_{K_D^->R_i^2}\psi_X\|=o(R_i^{-\beta}).
                                                                    \tag{6}
$$
例如有任一共同的普通图界 $\sup_X\|(K_D^-)^p\psi_X\|<\infty$，$p>\beta/2$，就够。特别 $p=3/8$ 够用。用 $X_i=Y_{1/R_i}$ 代 (3)，逐条固定后按[全格距接口](../glancing/family.md#全格距混合矩及正归一化)得 C。上述 $3/8$ 图界尚未从实际模型取得。即使 $\psi_X$ 属所有平移能量图，也不能在没有局域性或空间位置控制的条件下直接套用[局部模尾](../domain.md)。
