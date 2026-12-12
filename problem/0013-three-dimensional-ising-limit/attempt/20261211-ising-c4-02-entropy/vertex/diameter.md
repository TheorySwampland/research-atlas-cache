# 盘直径处的严格下界

Lacia，ising-max-02。题定三维最近邻、单位耦合、精确临界、零场无限自由态。使用本端[两个投影 (1)–(5)](hankel.md)（Git blob faa74834f406）、[反向零旋转 (1)–(5)](tilt.md)、[每段非零 (1)–(4)](shell.md)（c9f1ea2c）及所列候选输入。空间与质量归一、$A,B,\eta,T_\epsilon$ 均按两个投影稿。只在一枚指定的切线上作物理运算，极限允许切线变化。

## 结论

有一个有界非负下半连续函数 $\mathcal D$，在实际切线 $Y$ 上满足
$$
       \mathcal D(Y)=0\quad\Longleftrightarrow\quad
                          Y\text{ 的磁场全律伸缩协变}.
$$
令 $c_i\downarrow0$，$X_i$ 为任意实际切线，
$R_i=1/c_i,\ (X_i)_{R_i}=\sigma_{\log R_i}X_i\to Y$。对每个符号分别有
$$
 \boxed{\qquad
     \liminf_i \frac{T_{\epsilon,X_i}(c_i)}{c_i K_{X_i}(R_i)}
                              \ge 4\mathcal D(Y).
 \qquad}                                                           \tag{1}
$$
与[平方根距离 (2)](curvature.md)相比，这里读盘的**整个直径** $R$。由滑动上幂 $\beta<3/4$，
$$
       c K_X(1/c)\ \gtrsim\ c^{1+2\beta},\qquad
       \frac{c K_X(1/c)}{c^2 K_X(1/\sqrt c)}\gtrsim c^{\beta-1}.
$$
例如对盘内或盘外任取一侧，只须沿任意一条公共 $c_i\downarrow0$ 列取得一致上界 $T_{\epsilon,X}(c_i)=O(c_i^{5/2})$，即可推出完整 C。确实对每个 $Y$ 取 $X_i=Y_{c_i}$ 使 $(X_i)_{R_i}=Y$，逐条固定后接[排除慢漂移和 C 的量词](../glancing/family.md#全格距混合矩及正归一化)。本稿未取得上述上界。

## 检测量

以下在 $Y$ 上写公式。沿用[每段稿](shell.md)的 $y=k/a$，$n$ 为其酉 Fourier 变量。反向标架有
$$
              B=(n^2/a+a\Lambda_-^2)/\sqrt2 .
$$
单磁空间的投影 $\Pi$ 保持 $a,n$，不要求它保持 $B$。置
$$
 \begin{gathered}
     \eta_0=e^{-a}\Phi_Y,\qquad
     H_x(p)=\int_0^p J_0(2\sqrt{xt})dt,\qquad
     V_{Y,x}=e^{-a}\Pi H_x(A)\eta_0,\\
     \mathcal D(Y)=\int_0^1 dx
          \int_{\{|n|>1,\ n^2>\sqrt2 ax\}}
                   |\widehat V_{Y,x}(a,n,m)|^2\,da\,dn\,d\rho_Y(m).
 \end{gathered}                                                     \tag{2}
$$
只在非零频率上读取 $\widehat V$。算子 $A$ 保持 $b$，$\eta_0$ 在每个有限 $b$ 段上是普通波。所有实际切线的上盖相同。

令 $I_L=\{L^2\le b<4L^2\}$，$g_Y(r)=\sqrt{K_Y(r)}$。有
$$
   \|\mathbf1_{I_L}V_{Y,x}\|+
        L\,\|\mathbf1_{I_L} N V_{Y,x}\|\le C g_Y(1/L),
                 \qquad 0\le x\le1.                                \tag{3}
$$
第二项先取局部弱导数。这里 $N$ 产生 $y$ 的平移，在磁槽 $iN=a\partial_k+k\partial_b$。具体地，在 $b,k$ 标架写
$A=b(-\partial_k^2+\Lambda^2)/\sqrt2$。$|H_x(p)|\le p$ 及
$|p H_x'(p)|\le p$。在固定 $b$ 求 $\partial_k$ 时可与 $A$ 交换，对 $b$ 作对数导数时只在输入上微分并多一个 $A H_x'(A)$。应用到 $e^{-a}\Phi_Y$，这些输入只是横 Gaussian 乘固定次 $k/\sqrt b$ 多项式及内部热波 $J_Y[(m^2/b)^j\exp(-m^2/(2b))]$，一次 $\partial_k$ 另得 $L^{-1}$。由反向零旋转稿 (3) 的长度分片，每份输入经 $A$ 后仍有 $C g_Y(1/L)$ 的范数界。输出的 $a$ 和 $k/L$ 因子由 $e^{-a}$ 支付，$N$ 与 $e^{-a}$ 对易。这也证明在 (3) 左侧对 $x$ 的逐片强连续性。

光滑切在 $b\le1$ 的份额以普通范数求和，$b\ge1$ 以 $N$ 导数求和。切窗导数有同阶估计。因 $g_Y(1/L)\lesssim L^\alpha$ 于小端、$\lesssim L^\beta$ 于大端且 $0<\alpha\le\beta<1$，和均绝对收敛，后者在 $|n|>1$ 可除以 $in$。得 (2) 一致有界，且该频带上有 $x\downarrow0$ 的强连续性。$x=0$ 时 $\sqrt2 V_{Y,0}$ 正是每段稿的无截止 $F_Y$。因此 $\mathcal D(Y)=0$ 迫使 $|n|>1$ 上的 $\widehat F_Y$ 为零，应用该稿 (1) 即得固定。反向也可直接用[固定点两荷 (4) 的证明](ray.md#固定时的精确读数)。在每一有限 $b$ 段上，$e^{-l A}\eta_0$ 对 $l>0$ 等于标量乘 $e^{-a/(1+\sqrt2 l)}\Phi_Y$。该段上按 $A$ 谱演算作热指数的线性逼近，或在配对上用 Laplace 唯一性，得到 $H_x(A)\eta_0$ 在非零反向频率上为零。下面给不需在无界 $b$ 直接作该逼近的核对。

取磁测试 $v$ 在 $a,m>0,\ n\ne0$ 有光滑紧支，读数为 $\langle v,e^{-a}\Pi\,\cdot\,\rangle$。其 $b$ 大端普通范数有任意幂快降，$b$ 下端有正距。按二幂片，该测试与 $\eta_0$ 的 $A$ 交叉谱测度的全变差、带一次 $A$ 的全变差都可和。固定时，所有上述 $e^{-lA}$ 配对均零，故交叉测度为零，$H_x(A)$ 配对亦零。由此得 $\mathcal D(Y)=0$。

## 取到整个直径

在 $X=X_i$ 上选取两个投影稿 (1) 的第二式。令 $c=c_i,\ R=1/c,\ Y_i=X_R$。作以下单位和纵向推进换元，带撇为 $Y_i$ 上的变量，
$$
    b=c^2 b',\qquad k=c k',\qquad m=c m',\qquad
    a=a',\qquad y=c y',\qquad n=n'/c .
$$
整个内部质量同样缩放，长度在旧单位为新长度的 $1/c$ 倍。记将 $Y_i$ 波搬至 $X_i$ 的酉为 $W_i$。按反向零旋转稿 (4) 的换元，
$$
 \begin{aligned}
      W_i^* A_X W_i=A_{Y_i},\qquad
      W_i^* c^2 B_X W_i=B_{Y_i},\qquad
      W_i^*\eta_X=g_X(R)e^{-a'-c^2 b'}\Phi_{Y_i}.
 \end{aligned}                                                      \tag{4}
$$
第二式可在反向标架作，纵推进在相应标架没有额外自旋。最后一式的 $g_X(R)$ 来自 $dk$ 与磁质量测度的积，已包括 Fourier 变量的单位换元。

取有限和张量测试 $v(x,a,n,m)$，光滑紧支于
$$
        0<x<1,\quad a,m>0,\quad |n|>1,\quad n^2>\sqrt2 ax .
$$
在 $Y_i$ 上用实际磁嵌入读取，置 $w_i(x)=e^{-a}\Pi v(x)$，略去撇。由 $B$ 的标量下盖，$\mathbf1_{x<B} w_i=w_i$。在 $\mathcal L_X$ 取
$$
              h_i(s)=\sqrt c\, W_i w_i(cs).
$$
这是 $E_B$ 波，$\|h_i\|^2\to\|e^{-a}v\|_Y^2\le\|v\|_Y^2$。将投影稿的 $E_B\mathcal B u_\epsilon$ 与 $h_i$ 配对，由该稿 (2) 前的换元可得
$$
 \begin{aligned}
 \frac{\langle\mathcal B h_i,u_\epsilon\rangle}{\sqrt{2c}\,g_X(R)}
   &=\int_0^1\left\langle w_i(x),H_{x,c}^{\epsilon}(A_{Y_i})
                            e^{-a-c^2 b}\Phi_{Y_i}\right\rangle dx\\
   &\longrightarrow \int_0^1
                   \langle v(x),\widehat V_{Y,x}\rangle_Y\,dx .
 \end{aligned}                                                      \tag{5}
$$
上式第一行的测度是 $dx$，第二行的内积用 $da\,dn\,d\rho_Y$。核对极限时，$b$ 大端测试快降，右槽的各片范数仍受 $C g_{Y_i}(1/L)$ 控制。事实上 $|H_{x,c}^{\epsilon}(A)|\le A e^{c A}$，在 $I_L$ 换单位使 $b$ 在 $[1,4]$。$e^{-a}$ 的磁波在该带有 $A$ 的一致正指数图，由有 $e^{-b}$ 的单侧指数上盖即可，因 $A$ 保持 $b$。有限 $b$ 紧带可先将 $A$ 在大端光滑截断，指数尾一致。按[每段稿末节](shell.md#变化切线)所用的热波强副本和长度谱连续性，有限长度的光滑乘子作用在这些热波上强传递。外变量 $i\partial_k$ 与内部长度强对易，故外变量谱再截断及连续函数张量逼近即可传递 $H_{x,c}^{\epsilon}(A)$。与磁测试配对只需热波强传递及质量窗弱收敛。由此得到 (5)，同理 (2) 为连续测试规范化后取上确界，故下半连续。

最后再用 $A,B$ 互换的测试，由空间反射 $x_{\rm space}\mapsto-x_{\rm space}$ 的酉 $J_{\rm sp}$ 搬运，$J_{\rm sp}\eta=\eta$，$J_{\rm sp} B J_{\rm sp}^*=A$。投影稿 (1) 第三行测 $-\epsilon J_{\rm sp} h_i$ 给相同的 (5)。这两枚 $\mathcal L_X$ 测试 $\mathcal B h_i,-\epsilon J_{\rm sp}h_i$ 的内积趋零。确实 $h_i$ 是有限和 $\sqrt c\,f(cs)w_{i,f}$，各 $w_{i,f}$ 有界。而 $\mathcal B(\sqrt c\, f(c\,\cdot\,))(s)=c^{-1/2}(\mathcal B f)(s/c)$。后者在 $s\asymp1/c$ 的范数趋零。故将两个测试相加，用 Cauchy 得
$$
     \liminf_i\frac{\|u_\epsilon\|^2}{c_i K_{X_i}(R_i)}
       \ \ge\ 4
           \frac{|\int_0^1\langle v(x),\widehat V_{Y,x}\rangle_Y dx|^2}
                {\|v\|_Y^2} .
$$
取这些测试的上确界得 (1)，误差 $c^3/(cK_X(1/c))$ 一致趋零。没有使用盘的谱隙，也没有把磁空间当成荷的约化子空间。

## 正磁权

任取[正磁权 (1)](../weight.md)的概率 $\pi$，指数 $d$。取 $X=Y_c$，以 $Y$ 为积分变量，(1) 与正磁权换元给出
$$
  \boxed{\qquad
      \liminf_{c\downarrow0} c^{-1-2d}
                  \int T_{\epsilon,X}(c)\,d\pi(X)
                \ge4 \int\mathcal D(Y)\,d\pi(Y).
     \qquad}                                                       \tag{6}
$$
事实上 $K_X(R)d\pi(X)$ 按 $X\mapsto X_R$ 的推前就是 $R^{-2d}d\pi(Y)$。在 $T_\epsilon$ 上先加一致 $C c^3$，即可应用 Fatou。若右侧零，则由下半连续性该权支撑全部固定。它未说明支撑外的同一结论。
