# 纯实加权热波确定高斯压力

本端 ising-03，Lacia。2026-12-12 UTC。采用本端[高斯压力 (1)–(4)](../support/gaussian.md)、[临界热核 (1)–(8)](analytic.md)、[反相位 (1)–(2)](mirror.md)及 t16w [磁质量与长度 (1)–(2)](../../20261211-conformal-locality/light/scalar.md)的候选条件。只在一枚指定实际磁切线的内菱形增广网上工作。不要求整锥标准、模期望有限、质量密度或伸缩平均。若插入位置概率，另用[二次代价 (6)](cost.md#去掉无穷截口前的识别)。

## 纯实读数

记 $H=M^2$，$\kappa=\Lambda^2$，$G_r=J[e^{-r m^2}]$，$\Re r>0$，$N(a)=\|G_a\|^2$，$a>0$。记 $E$ 为整锥标准投影，$D$ 为该项的内部模生成元。取两个完全独立的正参数 $p,q$。实数 $S$ 足够大时定义
$$
       V_{a,S}(p)=e^{p\kappa/S}G_{S/(4p)-a/p^2},\qquad S>4a/p .
$$
则存在实对称半正定核
$$
 \boxed{\qquad
       K_a(p,q)=\lim_{S\to\infty}
                         \langle V_{a,S}(p),V_{a,S}(q)\rangle .
       \qquad}                                                       \tag{1}
$$
两槽的高斯参数均为实正数。$K_a$ 在正象限实解析，对角极限是从上方单调趋近。

该核在 $(1,1)$ 的全部 Taylor 数据和原磁二点确定允许正无穷的
$$
           L_X(a)=\lim_{t\to\infty}
          \left(t\|MG_a\|^2-\frac{\|\Lambda e^{-itH}G_a\|^2}{4t}\right).
$$
具体取抽象 Hilbert 向量 $c_n$，$n\ge0$，其 Gram 矩阵由下式在 $(u,v)=(0,0)$ 的实 Taylor 系数给出，
$$
          K_a\left(\frac{1+u}{1-u},\frac{1+v}{1-v}\right)
            =\sum_{j,k\ge0}\langle c_j,c_k\rangle u^j v^k .
$$
置 $\omega=-i$，$c_*=\lim_{h\uparrow1}\sum_{n\ge0}c_n(h\omega)^n$，范数极限存在。则
$$
 \boxed{\begin{aligned}
   \|c_*\|^2<N(a)&\quad\Longrightarrow\quad L_X(a)=+\infty,\\
   \|c_*\|^2=N(a)&\quad\Longrightarrow\quad
    L_X(a)=J_a+\sum_{n=0}^\infty
                \left\|c_*-\sum_{j=0}^n\omega^j c_j\right\|^2,\\
   J_a&=\frac1{2\pi}\operatorname{pv}\int_\mathbb R
                \frac{N(a)-N(a/b^2)}{(b-1)^2}\,db .
 \end{aligned}}                                                     \tag{2}
$$
没有第三种可能。抽象实现只差闭张成间的等距，故等号右边由实核唯一确定。

若该切线的二点是纯幂 $K_X(r)=r^{-1-2\delta}$，则有更短的判据
$$
 \boxed{\quad
        K_a(1,1)\le N(a),\qquad
          K_a(1,1)=N(a)\quad\Longleftrightarrow\quad L_X(a)=0 .
        \quad}                                                       \tag{3}
$$
此时总有 $L_X(a)\ge0$。这里的 $K_X$ 是二点函数，$K_a$ 为 (1) 的新核。一般二点下，若在每一枚实际切线上取 $a=1$ 得 $\|c_*\|^2=N(1)$ 且 (2) 的平方和不超过 $-J_1$，则按高斯压力稿得到完整 Comparator C。所需上界尚未证明。

## 长度指数域

对 $\Re r>0$，有
$$
        G_r\in\operatorname{Dom} e^{d\kappa},
                      \qquad 0\le d<\Re(1/(4r)).
                                                                    \tag{4}
$$
确实偶高斯的 Fourier 变换为常数乘 $r^{-1/2}e^{-\ell^2/(4r)}$。对 $|\ell|$ 用单位间隔的光滑偶分割，支在 $[n-1,n+1]$ 的分片逆变换在质量 $m$ 上至多为
$$
        C_{r,N}(1+n)^{C_N}e^{-\Re(1/(4r))(n-1)^2}(1+m)^{-N}
$$
于 $n\ge1$，由分部积分即可。用 t16w 的质量多项式上盖后，长度支撑给 $e^{d\kappa}$ 的代价至多 $e^{d(n+1)^2}$。求和并用闭图得到 (4)。严格余量在参数紧集内一致时，带权波在相应的复参数内全纯，由同一分割得到局部正规收敛。若对 $G_{r/R^2}$ 使用 $e^{dR^2\kappa}$，在 $m/R$ 的变量作同样分割，长度上端改成 $(n+1)/R$。故在 $(r,d)$ 的任一严格余量紧集上，
$$
       \|e^{dR^2\kappa} G_{r/R^2}\|
                  \le C(R^{\delta_-}+R^{\delta_+}),\qquad R>0 ,
                                                                    \tag{5}
$$
其中 $0<\delta_-\le\delta_+<1/4$ 来自质量上盖。

## 同一个全纯向量

对开上半平面的 $z$ 及 $S>4a\Im z/|z|^2$，置
$$
 \begin{gathered}
        r_S(z)=a/z^2+iS/(4z),\qquad
        Y_{a,S}(z)=e^{-iz\kappa/S}G_{r_S(z)},\\
        W_a(z)=A_S(z)Y_{a,S}(z).
 \end{gathered}
$$
此处 $A_S$ 用临界热核稿的定义。检验
$$
          S\Re r_S-4(\Im z)|r_S|^2
                =a(S|z|^2-4a\Im z)/|z|^4>0 ,
$$
故 (4) 同时保证 $\Re r_S>0$ 和长度指数域。若 $T>S$，则由该稿 (1)–(2)，
$$
            B_{T,S}(z)Y_{a,S}(z)=Y_{a,T}(z),\qquad
            A_T(z)B_{T,S}(z)=A_S(z).
$$
因此 $W_a$ 与 $S$ 无关，在上半平面全纯，且
$$
      \|Y_{a,S}(z)\|^2\searrow\|W_a(z)\|^2,\qquad
      \|Y_{a,S}(z)-A_S(z)^*W_a(z)\|\longrightarrow0 .
                                                                    \tag{6}
$$
第二式的平方至多为第一式两边的差。由反相位稿 (2)，对任何两个内点 $z,w$ 及任意固定标准向量 $v$，$A_S(z)^*v-A_S(w)^*v\to0$，只须在 $1<b<2$ 比较两份 Poisson 平均。两项范数都趋于 $\|v\|$。故两槽可取不同内点，
$$
       \lim_{S\to\infty}\langle Y_{a,S}(z),Y_{a,S}(w)\rangle
                         =\langle W_a(z),W_a(w)\rangle .
                                                                    \tag{7}
$$
若两槽之间另插入 $F(\mu_S)$，$F$ 为有界 $W_2$ 连续函数，则右端相应插入 $F(\mu_\infty)$，由二次代价稿 (6) 得到。这里 $\mu_S=(2/S)\mu$ 是整份内部位置概率的缩放，$\mu_\infty$ 是静止角概率的质量缩放。

取 $z=ip,w=iq$ 即得 (1)。由 $C_W G_r=G_{\bar r}$ 及[反相位 (1)](mirror.md#结论)，
$$
        W_a(-\bar z)=-i C_+ W_a(z),\qquad
        W_a(b)=e^{i\log b\,D} E G_{a/b^2}\qquad (b>0).
                                                                    \tag{8}
$$
第一式给实 Gram，第二式是正实边值的两份相位相消。两边界在零点外强连续。对 $R=|z|$，选 $S=8a/R$ 应用 (5)，此时 $r=R^2 r_S(z)$ 和 $d=(\Im z)/(SR^2)$ 处在严格余量紧集，因为上式的正差在缩放后有固定正下界。故
$$
             \|W_a(z)\|\le C_a(|z|^{\delta_-}+|z|^{\delta_+}).
                                                                    \tag{9}
$$

## 压力是法向损失

先证不依赖任何模矩前提的公式
$$
 \boxed{\quad
       L_X(a)=\lim_{\theta\downarrow0}
              \frac{N(a)-\|W_a(e^{i\theta})\|^2}{2\theta}.
        \quad}                                                      \tag{10}
$$
在 $|\arg z|<\pi/4$ 的上半平面部分，也可把 $r_S$ 换成 $\widetilde r_S=a+iS/(4z)$。确实
$$
     S\Re\widetilde r_S-4(\Im z)|\widetilde r_S|^2
             =a S\,\Re(z^2)/|z|^2-4a^2\Im z>0
$$
在 $S$ 充分大时成立。由同一链式给出的向量 $\widetilde W_a(z)$，在正边上为 $e^{i\log b\,D} E G_a$。投到每个紧 $D$ 谱窗后由解析唯一性得到
$$
        \widetilde W_a(z)= e^{i\log z\,D} E G_a .
$$
这里先用紧谱窗上的有界全纯延拓，再以谱定理放开，故同时得到 $E G_a\in\operatorname{Dom}e^{-\theta D}$，$0<\theta<\pi/4$。整锥伸缩放大 $H$ 的倍率为 $b^2$，从而
$$
 \begin{aligned}
     W_a(z)&=e^{a(z^2-1)H}\widetilde W_a(z),\\
     \widetilde W_a(z)&=e^{-(a/2)z^2 H}\widetilde W_{a/2}(z).
 \end{aligned}
$$
逐个紧 $H$ 谱段在正轴验证再解析延拓即可。第二式在 $z=e^{i\theta}$、$\theta\downarrow0$ 给 $\|M\widetilde W_a(z)\|$ 一致有界，故第一式中实指数 $-2a\sin^2\theta$ 对范数平方只造成 $O_a(\theta^2)$ 的误差。

按[内部作用量 (2)](../action.md#内部量)，若 $EG_a\ne G_a$，则 $L_X(a)=+\infty$，与 (10) 一致。若相等，负端已有指数矩，故 $L_X(a)$ 是允许正无穷的 $\langle G_a,DG_a\rangle$。对 $\|e^{-\theta D}G_a\|^2$ 用负端支配和正端单调收敛即得 (10)。

## 实 Gram 的平方和

令
$$
    F(w)=W_a\left(i\frac{1+w}{1-w}\right),\qquad |w|<1 .
$$
由 (9)，$F$ 是圆盘内的向量值 Hardy 二次函数。具体增长至多为 $C_a(1+|1-w|^{-\delta_+})$，而 $2\delta_+<1$，故所有内圆二次积分一致有界。Taylor 系数就是前述 $c_n$ 的一种实现，因实 $u,v$ 时由 (7) 得其 Gram。$F$ 在 $\omega=-i$ 连续，$c_*=F(\omega)=EG_a$。若 $\|c_*\|^2=N(a)$，则所有 $G_r$ 也在标准部分，因 $E$ 与 $H$ 强对易且 $e^{-a m^2}$ 处处非零。因此边值平方 $p(\zeta)=\|F(\zeta)\|^2$ 等于 $N(a/b^2)$，其中 $b=i(1+\zeta)/(1-\zeta)$。这用 (8) 的两边界关系。

令 $d\lambda$ 为单位圆概率弧长。因 $i(1+h\omega)/(1-h\omega)$ 在上半单位圆且其辐角与 $1-h$ 等价到首项，由 (10) 得
$$
 \begin{aligned}
   L_X(a)
     &=\lim_{h\uparrow1}\frac{N(a)-\|F(h\omega)\|^2}{1-h^2}\\
     &=\lim_{h\uparrow1}\left\{
          \int\frac{N(a)-p(\zeta)}{|\zeta-h\omega|^2}d\lambda
            +\int\frac{\|F(\zeta)-F(h\omega)\|^2}
                              {|\zeta-h\omega|^2}d\lambda\right\}.
 \end{aligned}                                                       \tag{11}
$$
第二步是 Poisson 均值。第一项在 $\omega$ 附近按角度正负合并，因 $N$ 在正轴光滑，一次项相消，其余可支配。换到 $b$ 轴正好得 $J_a$，用
$|\zeta-\omega|^2=2(b-1)^2/(1+b^2)$ 及 $d\lambda=db/(\pi(1+b^2))$。两种对称主值相同，因换元在此点为光滑局部微分同胚。

第二项的极限为
$$
               \int \left\|\frac{F(\zeta)-F(\omega)}{\zeta-\omega}
                          \right\|^2d\lambda .
$$
下界由 Fatou。上界在此积分有限时，由 $F(h\omega)$ 是加权平方误差的最优常数，改用 $F(\omega)$ 后再以
$|\zeta-h\omega|^2\ge h|\zeta-\omega|^2$ 支配。若边界商平方可积，写其 Fourier 系数为 $q_n$。乘回 $\zeta-\omega$ 后，负阶满足 $q_{n-1}=\omega q_n$，故平方可和迫使全部负阶为零。非负阶给
$$
             q_n=\omega^{-n-1}
                        \left(c_*-\sum_{j=0}^n\omega^j c_j\right).
$$
反之若这份序列平方可和，所定义的二次波乘 $\zeta-\omega$ 后恰是 $F(\zeta)-F(\omega)$，也就等于所需商。由 Parseval 得 (2)，包括发散情形。

## 纯幂

若 $N(a/b^2)=|b|^{2\delta}N(a)$，则 $z^{-\delta}W_a(z)$ 在上半平面有界。事实上在 (5) 中可用单一的质量上盖 $CR^{2\delta}$，故 (9) 可改成 $C_a |z|^\delta$。由实边界、最大值原理和 (8) 有
$$
       \|z^{-\delta} W_a(z)\|\le \sqrt{N(a)} .
$$
内点 $i$ 达等号时，取该点向量方向的标量配对用最大值原理，向量函数必恒定。故 (10) 给 $L_X(a)=0$。反向，对每个 $z$ 用该点向量方向作配对。由标量 Schwarz 引理的上半平面形式，
$$
   \frac{\|z^{-\delta}W_a(z)\|}{\sqrt{N(a)}}
       \le \frac{r+\big|(z-i)/(z+i)\big|}
                     {1+r\big|(z-i)/(z+i)\big|},\qquad
               r=\|W_a(i)\|/\sqrt{N(a)} .
$$
取 $z=e^{i\theta}$，有 $|(z-i)/(z+i)|=1-\theta+O(\theta^2)$。代入 (10) 即得
$$
          L_X(a)\ge N(a)\frac{1-r}{1+r},\qquad
                     r=\sqrt{K_a(1,1)/N(a)} .
$$
因此 $L_X(a)=0$ 迫使 $r=1$，得到 (3)。

**界限与版本。** (1) 的两份纯实权允许不同，未由单一对角 $K_a(p,p)$ 恢复一般的平方和。高斯压力、临界热核、磁质量与长度的 Git blob 依次为 ae0c40444aaf、f0522747e216、5064b92927dc。2026-12-12 08:35 UTC 所读反相位与二次代价的 SHA256 前缀依次为 968266346081、b991439fab4c。未复核自原格到全部候选输入的推导。
