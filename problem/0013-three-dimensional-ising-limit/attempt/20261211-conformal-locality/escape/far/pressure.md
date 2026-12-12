# 七维变换同时读取磁压力和远尾

在[七维正性](seven.md)和[逐参数解析性](analytic.md)的候选上游外，采用[一阶调和矩](../length/average.md)、[单条线段 (1)](../../light/single.md)、08 [磁预解波压力](../../../20261211-ising-c4-08-even-spectrum/cluster/magnet.md)及 02 [全范数恒等式 (1)](../../../20261211-ising-c4-02-entropy/front/variance.md)。短距极限另用[点迹预算及调和矩 (4)–(8)](../length/short.md)、[真面伸缩 (4)](../trace/score.md)的各项候选输入。

记径向函数
$$
    L_X(r)=I_{1,X}(r)/r^2=2\int_0^1 P_X(r,w)dw,\qquad
    H_X(r)=-r K_X(r)c(X_{[r]}).
$$
普通 Fourier 取[七维稿](seven.md)的规范。用 $R_z(m)=(m^2+z)^{-1}$，$U_p=J R_{p^2}$，$N_X(z)=\int R_z^3\,d\rho_X$，$\partial=z\partial_z$，写
$$
 \begin{aligned}
      \delta_X(z)&=3+\partial\log N_X(z),\\
         e_X(z)&=\delta_X(z)/3-\|\Lambda J R_z\|^2/(4N_X(z)),\\
         E_X(z)&=e_X(z)+\partial(\delta_X(z)-2e_X(z)).
 \end{aligned}
$$
$8N_X e_X$ 是 08 的预解压力，$N_X E_X$ 为 02 的零向迹扣除后全重数平方范数。在任意实际切线上，按 $p$ 表示七维频率的模，有
$$
 \boxed{\begin{array}{rl}
       \mathcal F_7 K_X &= 256\pi^4\,N_X(p^2),\\
       \mathcal F_7 L_X &= 256\pi^4\,N_X(p^2)e_X(p^2),\\
       \mathcal F_7 H_X &= 128\pi^4\,h_X(p).
 \end{array}}                                                       \tag{1}
$$

## 快速短距支

固定 $X$ 短距归一趋于尺度固定点 $Q$，设 $w(u)=O_X(u^a)$，$a>1$，见[应力速率稿](../shear/rate.md)。$Q$ 的磁维数为 $\Delta$，$B=\pi\mathcal B_X/6$，$\mathcal B_X=\int_0^\infty u^4 b_X(u)du$。存在 $\epsilon>0$，使
$$
 \boxed{\begin{aligned}
         L_X(r)&=2 B H_X(r)+ O_X\big(r^{1+\epsilon}K_X(r)\big)
                                                        &&(r\downarrow0),\\
     N_X(p^2)e_X(p^2)&=B h_X(p)+O_X\big(p^{-8-\epsilon}K_X(1/p)\big)
                                                        &&(p\to\infty).
 \end{aligned}}                                                     \tag{2}
$$
第二行的余项可在同一 $\epsilon$ 下取任意固定阶的 Euler 导数 $p\partial_p$。特别在 $B>0$ 时有
$$
 \boxed{\begin{aligned}
       \lim_{p\to\infty} p\,e_X(p^2)
         &=\frac{B h_Q(1)}{N_Q(1)}>0,\\
       \lim_{p\to\infty} p\,E_X(p^2)
         &=\frac{2B h_Q(1)}{N_Q(1)} .
 \end{aligned}}                                                     \tag{3}
$$
$h_Q(1)>0$ 由尺度律及[非退化 (2)](analytic.md#非退化与单位变化)即可。这里的 (3) 是普通逐参数极限，无须平均。

## 核验变换

第三式为定义。第一式可用 Gaussian 表示
$$
        \frac{e^{-mr}}r=\frac1{2\sqrt\pi}
              \int_0^\infty t^{-3/2} e^{-r^2/(4t)-m^2t}dt .
$$
在 $K_X(r)=2\pi\int e^{-mr}d\rho_X(m)/r$ 中代入，七维变换给 $(4\pi t)^{7/2}$ 乘 $e^{-p^2t}$，再积 $t^2$ 即得。第二式用[一阶矩稿的变换](../length/average.md#正型的平均)
$$
 L_X(r)=\frac{\sqrt\pi}2\int_{u,v>0}
       \frac{e^{-r^2/(4(u+v))}}{(u+v)^{7/2}}\,
                \mathfrak d_X(f_u,f_v)\,du\,dv ,
        \qquad f_u(m)=e^{-u m^2},
$$
$\mathfrak d_X(f,g)=\int\bar f'g' d\rho_X-\langle\Lambda Jf,\Lambda Jg\rangle$。
七维变换后得 $64\pi^4\mathfrak d_X(R_{p^2},R_{p^2})$，恰为 (1)。以上均在整个温和分布上成立。具体地，用磁滑动幂和磁热波的长度图上盖，
$$
      |\mathfrak d_X(f_u,f_v)|\le
            C\sum_{\delta_i,\delta_j}
                    u^{(1-\delta_i)/2} v^{(1-\delta_j)/2},
$$
$\delta_i,\delta_j$ 在 $\alpha-1/2,\beta-1/2$ 中选，$0<\alpha-1/2\le\beta-1/2<1/4$。写 $t=u+v$，两端先对 Schwartz 测试取绝对值后的支配在 $t<1$ 至多 $C\sum t^{2-(\delta_i+\delta_j)/2}$，在 $t\ge1$ 多乘 $t^{-7/2}$，因此换序合法。第一式由同样的谱上盖或正性处理。

## 在真实空间取得幂余量

取 $1<\nu<\min(a,2\alpha)$，令双镜首项的余量幂为 $\gamma>0$。在[短距一阶矩 (5)](../length/short.md#调和矩的两份投影)取 $C_0,C_2$。该稿 (6) 及远处的偶混合给 $C_0(r)=O_X(r^\nu)$，由各二幂层的 $w(u/8)(r/u)^{2\alpha}$ 和近磁点的可积上盖。因而同[真面稿 (4)](../trace/score.md#有限磁点的导数)
$$
       K_X(r)=A^2 r^{-2\Delta}(1+O_X(r^\nu)),
                                      \qquad 0<r\le1.                \tag{4}
$$
这里 $A$ 是同一短距幅度，不必另作趋零速度假设。

对 $C_2(r)/r^3$，在距原点 $u>C r$ 的每一二幂带用[七维稿所引双镜首项](seven.md#结论)，保留实际的 $c(X_{[r]})$，误差由
$$
                    C \frac{w(c_0 u)}u (r/u)^\gamma
$$
控制，$c_0>0$ 固定充分小。即[短距一阶矩 (8)](../length/short.md#扣除自旋二首项后积分)去掉其中 $\varepsilon(r)$ 的版本。此处可用至无穷端。近磁点段按该稿 (6) 贡献 $O_X(r^{\nu-1})$，被补回的应力与迹主项在 $u<C r$ 也至多同阶，用点代表两端的 $C u^{-6}w(c_0u)$ 上盖。故任意 $0<\epsilon<\min(\gamma,\nu-1)$ 下，
$$
       C_2(r)/r^3
          =c(X_{[r]})\int_{\mathbb R^3}
                      x_1x_2\langle T_{12}(0)\Theta(x)\rangle_X dx
                    +O_X(r^\epsilon)
          =-2 B c(X_{[r]})+O_X(r^\epsilon) .
$$
末步按[一阶矩 (4)](../length/short.md#点迹预算与守恒)的守恒积分。由 $L_X/K_X=-C_0/4+C_2/r^2$ 得 (2) 首式。保留实际系数避开了单独估计 $c(X_{[r]})-c(Q)$ 的速率。

## 从弱到强

令 $P\to\infty$。按 (1) 对 (2) 首式的误差作缩放，得到
$$
  \frac{P^8}{K_X(1/P)}\big[
        N_X(P^2p^2)e_X(P^2p^2)-B h_X(Pp)\big]
                    =O_X(P^{-\epsilon})
$$
先在正频率的任意内紧段按有限阶分布测试。确实原空间对应用 $P(L_X(r/P)-2BH_X(r/P))/K_X(1/P)$，在 $r\le P$ 用第一式与滑动幂，$r>P$ 由 (1) 证明中同样的积分上盖及 $c$ 有界，乘快降测试足够。$h_X(Pp)$ 的归一化项在正内紧段的共同复邻域内有界，由[逐频率 (1)–(2)](analytic.md#逐频率结论)及单位换元。另一项中，$\mathfrak d_X(R_{P^2p^2},R_{P^2p^2})$ 用热积分在 $\Re p^2>0$ 复化，左槽取共轭参数。在相同的小复邻域有至多 $P$ 的固定多项式上盖，由 (1) 证明的磁热波长度界即可。因此[七维稿的平均消去](analytic.md#用幂误差消去参数平均)适用，先用有消矩的窄窗，再用半圆两常数估计和 Cauchy 公式。略减 $\epsilon$ 即得 (2) 第二式及全部固定阶 Euler 导数。

对 (4) 也可直接作七维变换。对任意 $1<\nu'<\nu$，(4) 的差在原点有 $O_X(r^{-2\Delta+\nu'})$ 的上盖，任意固定阶 Euler 导数仍成立。确实在放大后的固定环带用分离磁核各阶共同上盖和零阶差作高阶插值即可。因此
$$
       N_X(P^2)=A^2 P^{2\Delta-7}
                                 [N_Q(1)+O_X(P^{-\nu'})].
$$
为核实变换误差，把原空间按半径 $s$ 分二幂环，在 $s<1$ 的每层用 $C_{X,m}s^{7-2\Delta+\nu'}(1+Ps)^{-m}$，无穷端用任意高阶分部和磁核共同幂界。$P\partial_P$ 可先转到原变量作用，结果同阶。由 $\delta_X=3+\partial\log N_X$ 即有 $\delta_X(P^2)=\Delta-1/2+O_X(P^{-\nu'})$，导数亦然。另一方面 $P^8 h_X(Pp)/K_X(1/P)=h_{X_{[1/P]}}(p)$ 在正内紧段连同导数趋于 $h_Q(p)=p^{2\Delta-8}h_Q(1)$。代入 (2) 及 $E_X$ 的定义即得 (3)。此项与正压力相容，未得选择所需的反向符号。
