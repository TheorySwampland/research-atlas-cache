# 剪切质量留隙给出的径向正则性

固定[零质量截断](ims.md)的物理切线 $X$，全程假设[自由变分 (1)](reduce.md)在一枚 $t$ 取等。以下采用[形状独立 (2)](shape.md)、10 [有界径向能量 (6)][volume]、t16w [剪切 Stieltjes 公式 (1)][endpoint]、[两份预解式 (5) 及其分段][symmetric]、[两零矩稿 (6)–(7)][cancel]和各自候选输入。用同一增广网。避免重号，下文 $M$ 为内部质量算子，$N$ 是磁槽的质量变量，$P$ 是剪切槽的质量变量，在 t16w 所引稿中后者写作 $M$。

## 结论

令 $d\nu(S)=w(S)dS$ 为全重数初值 $C$ 的长度谱，$S>0$ 是长度。则 $w$ 在开轴有局部绝对连续、处处严格正的版本。设
$$
            w_l(s)=l^2 K_X(l) w(ls),
        \qquad \tau_l(s)=\tfrac12\partial_s\log w_l(s),\qquad l>0 .
$$
任取 $0<a<b<\infty$ 与 $0<\eta<1-\beta$，有与 $l$ 无关的常数，使
$$
 \boxed{\begin{aligned}
          c\le w_l(s)&\le C                    &&(a\le s\le b),\\
          \|\tau_l\|_{L^2(a,b)}&\le C ,\\
          \|\tau_l(\cdot+h)-\tau_l\|_{L^2(a,b)}
                                &\le C_\eta |h|^\eta
                                         &&(0<|h|\le a/2).
       \end{aligned}}                                               \tag{1}
$$
常数可依赖初始 $X$ 的形状压缩。只需同一伸缩轨道上一致，不对不同轨道作形状选择。未要求历史幂损为零，也未要求 $w$ 预先有导数。下一步见[一维出射波](outgoing.md)。

## 从剪切槽多取一次导数

本节还不用取等。设
$$
       R_\lambda(N)=(N^2+\lambda)^{-1},\qquad
       A_q=I^*\mu(e^{iqx})I
$$
为 t16w 的磁压缩。若 $\psi,c\in C_c^\infty(0,\infty)$ 且
$$
                    \int q^{2j}c(q)dq=0\qquad(0\le j\le3),
$$
则向量
$$
        F=\int c(q) A_q\,dq\int\psi(\lambda) R_\lambda\,d\lambda
$$
在任一实际切线上有一致估计
$$
 \boxed{\qquad
      \|\mathbf1_{\{L\le N\le 2L\}}F\|_{L^2(d\rho_X)}
                         \le C_{c,\psi}L^{\beta-3}
                                    \qquad(L\ge1).
       \qquad}                                                       \tag{2}
$$
特别 $IF\in\operatorname{Dom}M^{2+\eta}$。这里不去掉 $\lambda$ 的涂抹。

说明两端的求和。由[剪切公式 (1)][endpoint]，恒等项因 $\int c=0$ 消失，余下是 $-\mathscr H(P,N,\lambda)/(2\pi)$ 对 $\psi(\lambda)$ 和下列剪切质量窗的积分，
$$
           B(P)=\int c(q)\frac{q^2}{P^2+q^2}\,dq,\qquad
                 |B(P)|\le C_c(1+P)^{-8} .
$$
最后的幂由另三个零矩给出。验证 (2) 可在 $N\asymp L$ 中先取任一光滑单位磁波作测试。取 $P\in[D,2D]$，$D$ 走二幂。以下都允许在该剪切带乘任意模不超过一的 Borel 函数。

* 若 $D\ge L/32$，在[两份预解式 (5)][symmetric]把 $c(L)$ 换成单位磁波的范数一。那里只在外槽对 $R_\tau$ 取这份二次范数，单位段差的 Cauchy 同样适用。两行系数至多常数，故每带费用为 $C_\psi D^{1/2}(1+D)^{2+\beta}$。乘 $B$ 再求和得 $O(L^{\beta-11/2})$。
* 若 $D<L/32$，取 $L$ 足够大。在[留隙估计 (6)–(7)][cancel]保留剪切质量幂，得到
$$
          \left\|\mathbf1_{[L,2L]}(N)\int_{[D,2D]}\!\int
                 \psi(\lambda)\mathscr H(P,N,\lambda)d\lambda
            \right\|_{L^2(d\rho_X)}
                  \le C_\psi D^{5/2} L^{\beta-3}.                    \tag{3}
$$
式中和 t16w 一样，$\mathscr H$ 自带两端测度，范数指相对 $d\rho_X$ 的代表的范数。乘 $B$ 后 $D$ 上可和。有限的 $L$ 由 $A_q$ 收缩直接处理。

细核 (3) 的统一性。用[同稿 (7)][cancel]的磁输入静止标架 $h_0=N/L,\ j=P/L$，取纵比一，$k=\sqrt\lambda$，以 $z$ 表剪切输出能量除以 $L$。有
$$
      z=\frac{h_0^2+j^2+k^2/L^2}{2h_0},
      \qquad Q^2=\frac{((P-N)^2+\lambda)((P+N)^2+\lambda)}{4P^2}.
$$
$1\le h_0\le2,\ 0<j\le1/16$，故 $z,h_0-z,z-j$ 留统一正量。该稿 (7) 中 $G=Q^2\mathscr H$ 的界 $C L^{\beta-1}$ 对这一整段一致。所用[整面探测器][detector]只需能量差和输出角窗上的纵动量下界，输出按两份单位二倍角系数配回，在选中的角窗上无需 $j$ 的固定正下界。也可逐正紧 $j$ 带作静止取值，最后估计只留上述统一的三个余量和系数向量的范数一。$d\lambda=2h_0 L^2 dz$，$Q^{-2}=O(D^2/L^4)$，后二式所余的有界系数在 $h_0,P/D,z$ 和紧 $\lambda$ 变量有统一固定阶导数。将
$$
          \sigma=z+\sqrt{z^2-j^2},\quad
          \upsilon=z-\sqrt{z^2-j^2},\qquad
          \lambda=L^2(\sigma-h_0)(h_0-\upsilon)
$$
代入窄窗。$h_0-\upsilon$ 离零，故按该稿 (7) 后的实 Fourier 分离，在 $L^2(\sigma-h_0)$ 上只用固定紧段。该变量的一份相位分成只属于剪切输出的 $e^{i\xi L^2\sigma}$ 和只属于磁输入的 $e^{-i\xi L^2 h_0}$，不花振荡频率。其余光滑因子同样可分离。因 $z$ 在固定紧段，剪切槽的二次范数费用至多 $C\sqrt D$，由剪切谱线性累计上界。故乘回 $L^{\beta-1} L^2 D^2 L^{-4}\sqrt D$ 恰为 (3)。上述估计给出二次连续性，故从最初的分布等式延至整带的二次测试，证 (2)。

## 初段的统一上盖

现在用取等。[径向约化 (2)](reduce.md)给 $Wg=g(\Lambda)C$ 满射到磁空间，质量平方的型是 $\int |g'|^2w\,dS$。在 $Y=X_{[l]}$ 的单位，长度变为 $\Lambda/l$、质量变为 $lM$。令 $b_l=lK_X(l)$。由磁二点 Laplace 公式，$d\rho_Y$ 是 $d\rho_X$ 在 $N\mapsto lN$ 下的推前除以 $b_l$，故新磁嵌入为 $I_Y f=I[f(l\,\cdot)]/\sqrt{b_l}$，此处按物理换单位识别两内部空间。初值取 $C_Y=\sqrt{b_l} C$，磁配对常数 $\kappa$ 不变。于是径向密度为 $w_l$，质量型与取等条件均在新单位成立。[形状压缩 (2)](shape.md)的概率 $p$ 也不变，因位置和长度按同一单位变换。

以下在各新单位中省略下标 $l$。由 10 [有界径向能量 (6)][volume]及滑动幂，任一固定 $b>0$ 有
$$
              \int_0^b(w+w^{-1})\,dS\le C_{b,\kappa}.
$$
该稿取磁标定一，对应初值为 $C_Y/\kappa$。所有这些估计均用于沿单一轨道的换单位。

记 $u_\lambda=W^*I R_\lambda$。当 $\lambda=t^2$ 时由[正密度 (4)](density.md)有
$$
     u_\lambda=\frac{n_Y(t)}{\kappa t^2}g_t,\qquad
     (w u_\lambda')'=\lambda w u_\lambda .
$$
在指定 $[0,b]$ 上取足够小的固定 $t>0$，在它的某个固定紧邻域内皆有 $g_t\ge1/2$。确实
$1-g_t(b)\le D_w(t)\int_0^b w^{-1}\le C_b t^2/n_Y(t)$
由滑动上幂一致趋于零。取支在相应的 $\lambda$ 开段内非零非负 $\psi$，记
$$
          u=\int\psi u_\lambda\,d\lambda,\qquad
          v=\int\lambda\psi u_\lambda\,d\lambda .
$$
则 $c\le u\le C,\ |v|\le C,\ |wu'|\le C,\ (wu')'=w v$ 在该段成立。导数初值 $-wu_\lambda'(0)=\kappa$ 给通量上盖。

## 从一份非恒定乘子恢复密度导数

用[形状独立](shape.md)的单位置概率 $p$，均值零、方差一。在长度坐标中 $A_q$ 恰为 $\widehat p(qS)$ 的乘法。给定任一 $S_0>0$，可选满足 (2) 的消矩条件的实 $c$，使
$$
            \chi(S)=\int c(q)\widehat p(qS)dq,\qquad
                         \chi'(S_0)\ne0 .
$$
否则 $q\widehat p'(qS_0)$ 是 $1,q^2,q^4,q^6$ 的实线性组合。由零端连续趋零和 $\widehat p'$ 有界，此组合只能恒零，违背方差一。$\chi$ 在正半轴光滑，按 $qS$ 换元将所有导数落到测试即可。每个长度内紧段可用固定有限份这样的 $\chi$ 覆盖，使在各自稍大的小区间上 $|\chi'|\ge c>0$。

取前节的 $b$ 超过所需的长度范围。令 $\mathcal L=W^*M^2W$ 取约化后的含自然端点的自伴实现。由 (2)，$f=\chi u$ 满足
$$
              \|\mathcal L f\|_w+\|\mathcal L^{\eta/2}
                              \mathcal L f\|_w\le C_\eta,
                      \qquad 0<\eta<1-\beta .                        \tag{4}
$$
在 $|\chi'|\ge c$ 的小区间上，$(wf')'=-w\mathcal L f$。两边及 $(wu')'$ 局部一次可积，故 $w\chi'u=wf'-\chi wu'$ 绝对连续，$w$ 亦然。于是
$$
         \frac{w'}w=-\frac{\mathcal L f+\chi v+\chi''u+2\chi'u'}
                                      {\chi'u}
                                                   \quad\text{几乎处处}. \tag{5}
$$
由上节的体积和倒数积分、$|wu'|\le C$ 得 $\int |w'|^2/w\le C$。所以 $\int |w'|/w\le C$。在 $\log(w+\epsilon)$ 上先用这一估计，由体积与倒数积分给出基准点，令 $\epsilon\downarrow0$ 可知在内紧段上 $c\le w\le C$。从而 $w,w^{-1},u,u',v$ 在这里有一致 $H^1$ 上盖，最后三者用两条通量方程及其 $\lambda$ 积分。

最后对 $G=\mathcal L f$ 按 $\sqrt{\mathcal L}=1/|h|$ 分低、高两段。高段由 (4) 在局部普通二次范数为 $O(|h|^\eta)$。低段的普通一阶导数在稍大内紧段至多 $C |h|^{\eta-1}$，因质量型就是加权一阶导数平方。两者都给 $O(|h|^\eta)$ 的平移差。式 (5) 中乘 $G$ 的系数有一致 Lipschitz 界，其余项在 $H^1$ 中有界。以有限覆盖得 (1) 对所有充分小的 $h$ 成立，余下用二次上盖。全过程仅在正长度内紧段取导数。

[volume]: ../../20261211-ising-c4-10-replica-coupling/orbit/tracebound.md
[endpoint]: ../../20261211-conformal-locality/midpoint/endpoint.md
[symmetric]: ../../20261211-conformal-locality/midpoint/symmetric.md
[cancel]: ../../20261211-conformal-locality/midpoint/cancel.md
[detector]: ../../20261211-ising-c4-07-radial-comparison/metric/detector.md
